---
title: "gs-sftp(1)"
name: "gs-sftp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gs-sftp/"
description: "gs-sftp – Secure File Transfer Protocol via Global Socket."
---

<p><code>gs-sftp</code> – Secure File Transfer Protocol via Global Socket.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gs-sftp</code></td> <td>[<code>-lTR</code>] [<code>-s</code> <var>secret</var>] [<code>-k</code> <var>keyfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>gs-sftp</code> utility is a wrapper script for gs-netcat. It allows two users to establish a secure SFTP connetion via the Global Socket Relay Network (GSRN). This is useful in a scenario where both users are behind NAT/Firewall and unable to connect to each other directly.</p> <h2>OPTIONS</h2>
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
<dd>Use TOR. The <code>gs-sftp</code> tool will connect via TOR to the GSRN. This requires TOR to be installed and running. The IP and PORT of the TOR server can be set using environment variables.</dd>
</dl>
<p>See gs-netcat(1) for more options.</p> <h2>EXAMPLES</h2>
<p><code>Example 1</code> - SFTP Server listening for clients using password 'MySecret':</p>
<p><code>$ gs-sftp -s MySecret -l</code></p>
<p>Connect sftp-client using the same password:</p>
<p><code>$ gs-sftp -s MySecret</code></p> <h2>ENVIRONMENT</h2>
<p>See gs-netcat(1) for a list of supported environment variables.</p> <h2>SEE ALSO</h2>
<p>gsocket(1), gs-netcat(1), <a href="/docs/linux/man/1-sftp/">sftp</a>(1)</p> <h2>BUGS</h2>
<p>Efforts have been made to have <code>gs-sftp</code> &quot;do the right thing&quot; in all its various modes. If you believe that it is doing the wrong thing under whatever circumstances, please notify me (skyper@thc.org) and tell me how you think it should behave.</p>
