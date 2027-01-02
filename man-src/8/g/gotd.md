---
title: "gotd(8)"
name: "gotd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gotd/"
description: "gotd – Game of Trees Daemon"
---

<p><code>gotd</code> – Game of Trees Daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gotd</code></td> <td>[<code>-dnv</code>] [<code>-f</code> <var>config-file</var>] [<code>-s</code> <var>secrets</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gotd</code> is a Git repository server which listens on a <a href="/docs/linux/man/4-unix/">unix</a>(4) socket and relies on its companion tool gotsh(1) to handle Git-protocol communication over the network, via <a href="/docs/linux/man/1-ssh/">ssh</a>(1).</p>
<p>The Git repository format is described in git-repository(5).</p>
<p><code>gotd</code> requires a configuration file in order to run. The configuration file format is described in gotd.conf(5).</p>
<p>It is recommended to restrict <a href="/docs/linux/man/1-ssh/">ssh</a>(1) features available to users of <code>gotd</code>. See gotsh(1) for details.</p>
<p>The options for <code>gotd</code> are as follows:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Do not daemonize. Send log output to stderr.</dd> 
<dt><code>-f</code> <var>config-file</var></dt> 
<dd>Set the path to the configuration file. If not specified, the file /etc/gotd.conf will be used.</dd> 
<dt><code>-n</code></dt> 
<dd>Configtest mode. Only check the configuration file for validity.</dd> 
<dt><code>-s</code> <var>secrets</var></dt> 
<dd>Set the path to the secrets file. If not specified, the file /etc/gotd-secrets.conf will be used if it exists.</dd> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Verbosity increases if this option is used multiple times.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/gotd.conf</dt> 
<dd>Default location of the configuration file.</dd> 
<dt>/var/run/gotd.sock</dt> 
<dd>Default location of the unix socket which <code>gotd</code> is listening on. This path can be configured in gotd.conf(5).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create an empty repository to be served by <code>gotd</code>, ensuring that it can only be accessed by the _gotd user:</p>

<p><code># mkdir -p /git/myrepo.git</code></p>
<p><code># chmod 700 /git/myrepo.git</code></p>
<p><code># chown _gotd /git/myrepo.git</code></p>
<p><code># su -m _gotd -c 'gotadmin init /git/myrepo.git'</code></p>
<p>Add the new repository to gotd.conf(5) granting read-write access to the flan_hacker user account, and restart <code>gotd</code>:</p>

<p><code># cat &gt;&gt; /etc/gotd.conf &lt;&lt;EOF</code></p>
<p><code>repository 'myrepo' {</code></p>
<p><code>path '/git/myrepo.git'</code></p>
<p><code>permit rw flan_hacker</code></p>
<p><code>}</code></p>
<p><code>EOF</code></p>
<p><code># rcctl restart gotd</code></p>
<p>The flan_hacker user can now populate the empty repository with <code>got send</code>.</p> <h2>SEE ALSO</h2>
<p>got(1), gotsh(1), git-repository(5), gotd.conf(5) gotd-secrets.conf(5), gotctl(8)</p> <h2>AUTHORS</h2>
<p>Stefan Sperling &lt;<a href="mailto:stsp@openbsd.org">stsp@openbsd.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>At present, <code>gotd</code> cannot serve repositories that use the sha256 object ID hashing algorithm because <code>gotd</code> does not yet support the object-format capability of the Git network protocol.</p>
<p><code>gotd</code> cannot honour the SIGHUP signal because the /etc/gotd-secrets.conf file is only readable by root, and <code>gotd</code> runs entirely without root privileges after initial startup. The configuration of a running <code>gotd</code> instance can be reloaded by running <code>gotctl reload</code> as root.</p>
