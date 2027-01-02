---
title: "borg2-serve(1)"
name: "borg2-serve"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-serve/"
description: "borg-serve – Starts in server mode. This command is usually not used manually."
---

<p>borg-serve - Starts in server mode. This command is usually not used manually.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] serve [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command starts a repository server process. It is usually started automatically via SSH by a borg client and runs until that SSH connection is terminated.</p>
<p>It operates in one of two modes:</p> <ul> <li>default (no option): serve a <b>legacy</b> (borg 1.x / v1) repository using the legacy RPC protocol. A borg client using an <b>ssh://</b> repository together with <b>--from-borg1</b> (e.g. <b>borg transfer --from-borg1</b>) starts this automatically via SSH. It is command-line compatible with borg 1.x <b>borg serve</b>.</li> <li><b>--rest</b>: serve a <b>current</b> (non-legacy) repository as the server-side component of an <b>ssh://</b> repository, talking HTTP over stdio. The repository to serve is given via <b>--backend FILE:&lt;path&gt;</b>. A borg client using an <b>ssh://</b> repository starts this automatically via SSH.</li>
</ul><p>Please note that, in legacy mode, <i>borg serve</i> does not support providing a specific repository via the <i>--repo</i> option or the <i>BORG_REPO</i> environment variable - it is the borg client that specifies the repository to use.</p>
<p>The --permissions option enforces repository permissions. It only applies to <b>--rest</b> mode; in legacy mode it is ignored, because legacy (borg 1.x) repositories have no permission system:</p> <ul> <li><i>all</i>: All permissions are granted. (Default; the permissions system is not used.)</li> <li><i>no-delete</i>: Allow reading and writing; disallow deleting and overwriting data. New archives can be created; existing archives cannot be deleted. New chunks can be added; existing chunks cannot be deleted or overwritten.</li> <li><i>write-only</i>: Allow writing; disallow reading data. New archives can be created; existing archives cannot be read. New chunks can be added; existing chunks cannot be read, deleted, or overwritten.</li> <li><i>read-only</i>: Allow reading; disallow writing or deleting data. Existing archives can be read, but no archives can be created or deleted.</li>
</ul><h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--rest</b></dt> 
<dd>serve a current (non-legacy) repository as an &lt;ssh://&gt; server (HTTP over stdio). Requires --backend. Without this option, a legacy (borg 1.x) repository is served.</dd> 
<dt><b>--backend</b><i> BACKEND_URL</i></dt> 
<dd>(with --rest) backend URL of the repository to serve, e.g. &lt;FILE:/path/to/repo&gt;.</dd> 
<dt><b>--restrict-to-path</b><i> PATH</i></dt> 
<dd>Restrict repository access to PATH. Can be specified multiple times to allow the client access to several directories. Access to all subdirectories is granted implicitly; PATH does not need to point directly to a repository.</dd> 
<dt><b>--restrict-to-repository</b><i> PATH</i></dt> 
<dd>Restrict repository access. Only the repository located at PATH (no subdirectories are considered) is accessible. Can be specified multiple times to allow the client access to several repositories. Unlike <b>--restrict-to-path</b>, subdirectories are not accessible; PATH must point directly to a repository location. PATH may be an empty directory or the last element of PATH may not exist, in which case the client may initialize a repository there.</dd> 
<dt><b>--permissions</b></dt> 
<dd>(with --rest) set repository permission mode. Overrides BORG_REPO_PERMISSIONS environment variable.</dd>
</dl><h2>EXAMPLES</h2>
<p><b>borg serve</b> has special support for ssh forced commands (see <b>authorized_keys</b> example below): if the environment variable SSH_ORIGINAL_COMMAND is set it will ignore some options given on the command line and use the values from the variable instead. This only applies to a carefully controlled allowlist of safe options. This list currently contains:</p> <ul> <li>Options that control the log level and debug topics printed such as <b>--verbose</b>, <b>--info</b>, <b>--debug</b>, <b>--debug-topic</b>, etc.</li> <li><b>--lock-wait</b> to allow the client to control how long to wait before giving up and aborting the operation when another process is holding a lock.</li> <li><b>--backend</b> to allow the client to choose <i>which</i> repository it wants to use (see <b>borg serve --rest</b>). The forced command keeps pinning the restrictions: the client-given backend is validated against <b>--restrict-to-path</b> / <b>--restrict-to-repository</b>.</li>
</ul><p>Notably, <b>--rest</b> is <i>not</i> in the allowlist, so the forced command pins the mode (current repositories vs. legacy Borg 1.x repositories), and neither are <b>--restrict-to-path</b>, <b>--restrict-to-repository</b>, <b>--umask</b> and <b>--permissions</b>.</p>
<p>Environment variables (such as BORG_XXX) contained in the original command sent by the client are <i>not</i> interpreted, but ignored. If BORG_XXX environment variables should be set on the <b>borg serve</b> side, then these must be set in system-specific locations like <b>/etc/environment</b> or in the forced command itself (example below).</p> 
<pre># Allow an SSH keypair to run only borg, and only have access to /path/to/repo.
# Use key options to disable unneeded and potentially dangerous SSH functionality.
# This will help to secure an automated remote backup system.
# --rest serves a current (ssh://) repository; without it, a legacy Borg 1.x
# repository would be served. The client supplies --backend FILE:&lt;path&gt;,
# which is validated against --restrict-to-path.
$ cat ~/.ssh/authorized_keys
command=&quot;borg serve --rest --restrict-to-path /path/to/repo&quot;,restrict ssh-rsa AAAAB3[...]
# Specify repository permissions for an SSH keypair.
$ cat ~/.ssh/authorized_keys
command=&quot;borg serve --rest --permissions=read-only&quot;,restrict ssh-rsa AAAAB3[...]
# Set a BORG_XXX environment variable on the &quot;borg serve&quot; side
$ cat ~/.ssh/authorized_keys
command=&quot;BORG_XXX=value borg serve [...]&quot;,restrict ssh-rsa [...]
</pre>
<p><b>Note:</b></p> <p>The examples above use the <b>restrict</b> directive and assume a POSIX compliant shell set as the user's login shell. This automatically blocks potentially dangerous SSH features, even when they are added in a future update. Thus, this option should be preferred.</p><p>Details about sshd usage: <a href="/docs/linux/man/8-sshd/">sshd</a>(8) &lt;https://www.openbsd.org/cgi-bin/man.cgi/OpenBSD-current/man8/sshd.8&gt;</p> <h3>SSH Configuration</h3>
<p><b>borg serve</b>'s pipes (<b>stdin</b>/<b>stdout</b>/<b>stderr</b>) are connected to the <b>sshd</b> process on the server side. In the event that the SSH connection between <b>borg serve</b> and the client is disconnected or stuck abnormally (for example, due to a network outage), it can take a long time for <b>sshd</b> to notice the client is disconnected. In the meantime, <b>sshd</b> continues running, and as a result so does the <b>borg serve</b> process holding the lock on the repository. This can cause subsequent <b>borg</b> operations on the remote repository to fail with the error: <b>Failed to create/acquire the lock</b>.</p>
<p>To avoid this, it is recommended to perform the following additional SSH configuration:</p>
<p>Either in the client-side <b>~/.ssh/config</b> file or in the client's <b>/etc/ssh/ssh_config</b> file:</p> 
<pre>Host backupserver
        ServerAliveInterval 10
        ServerAliveCountMax 30
</pre>
<p>Replacing <b>backupserver</b> with the hostname, FQDN or IP address of the borg server.</p>
<p>This will cause the client to send a keepalive to the server every 10 seconds. If 30 consecutive keepalives are sent without a response (a time of 300 seconds), the SSH client process will be terminated, causing the borg process to terminate gracefully.</p>
<p>In the server-side <b>sshd</b> configuration file (typically <b>/etc/ssh/sshd_config</b>):</p> 
<pre>ClientAliveInterval 10
ClientAliveCountMax 30
</pre>
<p>This will cause the server to send a keepalive to the client every 10 seconds. If 30 consecutive keepalives are sent without a response (a time of 300 seconds), the server's sshd process will be terminated, causing the <b>borg serve</b> process to terminate gracefully and release the lock on the repository.</p>
<p>If you then run borg commands with <b>--lock-wait 600</b>, this gives sufficient time for the borg serve processes to terminate after the SSH connection is torn down after the 300 second wait for the keepalives to fail.</p>
<p>You may, of course, modify the timeout values demonstrated above to values that suit your environment and use case.</p>
<p>When the client is untrusted, it is a good idea to set the backup user's shell to a simple implementation (<b>/bin/sh</b> is only an example and may or may not be such a simple implementation):</p> 
<pre>chsh -s /bin/sh BORGUSER
</pre>
<p>Because the configured shell is used by OpenSSH &lt;https://www.openssh.com/&gt; to execute the command configured through the <b>authorized_keys</b> file using <b>&quot;$SHELL&quot; -c &quot;$COMMAND&quot;</b>, setting a minimal shell implementation reduces the attack surface compared to when a feature-rich and complex shell implementation is used.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
