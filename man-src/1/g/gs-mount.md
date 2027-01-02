---
title: "gs-mount(1)"
name: "gs-mount"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gs-mount/"
description: "gs-mount – Secure filesystem client through via Global Socket."
---

<p><code>gs-mount</code> – Secure filesystem client through via Global Socket.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gs-mount</code></td> <td>[<code>-lTR</code>] [<code>-s</code> <var>secret</var>] [<code>-k</code> <var>keyfile</var>] [<var>mountpoint</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>gs-mount</code> utility is a wrapper script for gs-netcat. It allows a user to mount and access a filesystem from another user via the Global Socket Relay Network (GSRN). This is useful in a scenario where both users are behind NAT/Firewall and unable to connect to each other directly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code> <var>secret</var></dt> 
<dd>A password chosen by the user. Both users need to use the same password to connect.</dd> 
<dt><code>-k</code> <var>FILE</var></dt> 
<dd>A file containing the password.</dd> 
<dt><code>-l</code></dt> 
<dd>Server mode. The default mode is client.</dd> 
<dt><code>-R</code></dt> 
<dd>Places server (-l) into a read-only mode. Attempts to open files for writing, as well as other operations that change the state of the filesystem, will be denied.</dd> 
<dt><code>-T</code></dt> 
<dd>Use TOR. The <code>gs-mount</code> tool will connect via TOR to the GSRN. This requires TOR to be installed and running. The IP and PORT of the TOR server can be set using environment variables.</dd>
</dl>
<p>See gs-netcat(1) for more options.</p> <h2>EXAMPLES</h2>
<p><code>Example 1</code> - Alice sharing her current directory:</p>
<p><code>$ gs-mount -s MySecret -l</code></p>
<p>Bob mounting Alice's directory to ~/gs-alice:</p>
<p><code>$ gs-mount -s MySecret ~/gs-alice</code></p> <h2>ENVIRONMENT</h2>
<p>See gs-netcat(1) for a list of supported environment variables.</p> <h2>SEE ALSO</h2>
<p>gsocket(1), gs-netcat(1), gs-sftp(1), blitz(1), <a href="/docs/linux/man/1-sshfs/">sshfs</a>(1)</p> <h2>BUGS</h2>
<p>Efforts have been made to have <code>gs-mount</code> &quot;do the right thing&quot; in all its various modes. If you believe that it is doing the wrong thing under whatever circumstances, please notify me (skyper@thc.org) and tell me how you think it should behave.</p>
