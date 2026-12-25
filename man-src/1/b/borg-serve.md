---
title: "borg-serve(1)"
name: "borg-serve"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-serve/"
description: "borg-serve – Start in server mode. This command is usually not used manually."
---

<p>borg-serve - Start in server mode. This command is usually not used manually.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] serve [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts a repository server process. This command is usually not used manually.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--restrict-to-path</b><i> PATH</i></dt> 
<dd>restrict repository access to PATH. Can be specified multiple times to allow the client access to several directories. Access to all sub-directories is granted implicitly; PATH doesn't need to directly point to a repository.</dd> 
<dt><b>--restrict-to-repository</b><i> PATH</i></dt> 
<dd>restrict repository access. Only the repository located at PATH (no sub-directories are considered) is accessible. Can be specified multiple times to allow the client access to several repositories. Unlike <b>--restrict-to-path</b> sub-directories are not accessible; PATH needs to directly point at a repository location. PATH may be an empty directory or the last element of PATH may not exist, in which case the client may initialize a repository there.</dd> 
<dt><b>--append-only</b></dt> 
<dd>only allow appending to repository segment files. Note that this only affects the low level structure of the repository, and running <i>delete</i> or <i>prune</i> or reading from the repository will still be allowed. See <i>append_only_mode</i> in Additional Notes for more details.</dd> 
<dt><b>--storage-quota</b><i> QUOTA</i></dt> 
<dd>Set storage quota of the repository (has priority over the repository's own quota setting) (e.g. 5G, 1.5T). When a new repository is initialized, sets the storage quota on the new repository as well. Default: no quota.</dd>
</dl><h2>EXAMPLES</h2>
<p><b>borg serve</b> has special support for SSH forced commands (see <b>authorized_keys</b> example below): if the environment variable SSH_ORIGINAL_COMMAND is set it will ignore some options given on the command line and use the values from the variable instead. This only applies to a carefully controlled allowlist of safe options. This list currently contains:</p> <ul> <li>Options that control the log level and debug topics printed such as <b>--verbose</b>, <b>--info</b>, <b>--debug</b>, <b>--debug-topic</b>, etc.</li> <li><b>--lock-wait</b> to allow the client to control how long to wait before giving up and aborting the operation when another process is holding a lock.</li>
</ul><p>Environment variables (such as BORG_XXX) contained in the original command sent by the client are <i>not</i> interpreted; they are ignored. If BORG_XXX environment variables need to be set on the <b>borg serve</b> side, then these must be set in system-specific locations like <b>/etc/environment</b> or in the forced command itself (example below).</p> 
<pre># Allow an SSH key pair to only run borg, and only have access to /path/to/repo.
# Use key options to disable unneeded and potentially dangerous SSH functionality.
# This helps secure an automated remote backup system.
$ cat ~/.ssh/authorized_keys
command=&quot;borg serve --restrict-to-path /path/to/repo&quot;,restrict ssh-rsa AAAAB3[...]
# Set a BORG_XXX environment variable on the ``borg serve`` side.
$ cat ~/.ssh/authorized_keys
command=&quot;BORG_XXX=value borg serve [...]&quot;,restrict ssh-rsa [...]
</pre>
<p><b>Note:</b></p> <p>The examples above use the <b>restrict</b> directive and assume a POSIX-compliant shell set as the user's login shell. This automatically blocks potentially dangerous SSH features, even when they are added in a future update. Thus, this option should be preferred.</p><p>If you're using OpenSSH server &lt; 7.2, however, you have to explicitly specify the SSH features to restrict and cannot simply use the <b>restrict</b> option as it was introduced in v7.2. We recommend using <b>no-port-forwarding,no-X11-forwarding,no-pty,no-agent-forwarding,no-user-rc</b> in this case.</p>
<p>Details about sshd usage: <a href="/docs/linux/man/8-sshd/">sshd</a>(8) &lt;https://www.openbsd.org/cgi-bin/man.cgi/OpenBSD-current/man8/sshd.8&gt;</p> <h3>SSH Configuration</h3>
<p><b>borg serve</b>'s pipes (<b>stdin</b>/<b>stdout</b>/<b>stderr</b>) are connected to the <b>sshd</b> process on the server side. In the event that the SSH connection between <b>borg serve</b> and the client is disconnected or stuck abnormally (for example, due to a network outage), it can take a long time for <b>sshd</b> to notice the client is disconnected. In the meantime, <b>sshd</b> continues running, and as a result so does the <b>borg serve</b> process holding the lock on the repository. This can cause subsequent <b>borg</b> operations on the remote repository to fail with the error: <b>Failed to create/acquire the lock</b>.</p>
<p>In order to avoid this, it is recommended to perform the following additional SSH configuration:</p>
<p>Either in the client side's <b>~/.ssh/config</b> file, or in the client's <b>/etc/ssh/ssh_config</b> file:</p> 
<pre>Host backupserver
        ServerAliveInterval 10
        ServerAliveCountMax 30
</pre>
<p>Replace <b>backupserver</b> with the hostname, FQDN, or IP address of the Borg server.</p>
<p>This will cause the client to send a keepalive to the server every 10 seconds. If 30 consecutive keepalives are sent without a response (a time of 300 seconds), the SSH client process will be terminated, causing the Borg process to terminate gracefully.</p>
<p>On the server side's <b>sshd</b> configuration file (typically <b>/etc/ssh/sshd_config</b>):</p> 
<pre>ClientAliveInterval 10
ClientAliveCountMax 30
</pre>
<p>This will cause the server to send a keepalive to the client every 10 seconds. If 30 consecutive keepalives are sent without a response (a time of 300 seconds), the server's sshd process will be terminated, causing the <b>borg serve</b> process to terminate gracefully and release the lock on the repository.</p>
<p>If you then run Borg commands with <b>--lock-wait 600</b>, this gives sufficient time for the <b>borg serve</b> processes to terminate after the SSH connection is torn down following the 300-second wait for the keepalives to fail.</p>
<p>You may, of course, modify the timeout values demonstrated above to values that suit your environment and use case.</p>
<p>When the client is untrusted, it is a good idea to set the backup user's shell to a simple implementation (<b>/bin/sh</b> is only an example and may or may not be such a simple implementation):</p> 
<pre>chsh -s /bin/sh BORGUSER
</pre>
<p>Because the configured shell is used by openssh &lt;https://www.openssh.com/&gt; to execute the command configured through the <b>authorized_keys</b> file using <b>&quot;$SHELL&quot; -c &quot;$COMMAND&quot;</b>, setting a minimal shell implementation reduces the attack surface compared to when a feature-rich and complex shell implementation is used.</p> <h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
