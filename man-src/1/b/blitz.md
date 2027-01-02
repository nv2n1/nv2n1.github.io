---
title: "blitz(1)"
name: "blitz"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blitz/"
description: "blitz – Securely transfer files between two workstations through NAT/Firewall."
---

<p><code>blitz</code> – Securely transfer files between two workstations through NAT/Firewall.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>blitz</code></td> <td>[<code>-lT</code>] [<code>-s</code> <var>secret</var>] [<code>-k</code> <var>keyfile</var>] [<code>-f</code> <var>list</var>] [<code>-o</code> <var>RSOPT=</var>] [<var>files ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>blitz</code> utility is a wrapper script for gs-netcat and rsync. It allows one to send files from one workstation to another workstation via the Global Socket Relay Network (GSRN).</p>
<p>A typical use-case is where both workstations are separated by a Firewall or NAT and not able to establish a direct connection between each other.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-l</code></dt> 
<dd>Server mode. The default mode is client.</dd> 
<dt><code>-s</code> <var>secret</var></dt> 
<dd>A password chosen by the user. Both users need to use the same password to connect.</dd> 
<dt><code>-k</code> <var>FILE</var></dt> 
<dd>A file containing the password.</dd> 
<dt><code>-f</code> <var>FILE</var></dt> 
<dd>Read list of file names from FILE. If FILE is -, the list will be read from standard input.</dd> 
<dt><code>-o</code> <var>RSOPT=</var></dt> 
<dd>Options passed to rsync. See <a href="/docs/linux/man/1-rsync/">rsync</a>(1) for available options.</dd> 
<dt><code>-T</code></dt> 
<dd>Use TOR. The <code>blitz</code> tool will connect via TOR to the GSRN. This requires TOR to be installed and running. The IP and PORT of the TOR server can be set using environment variables.</dd>
</dl>
<p>See gs-netcat(1) for more options.</p> <h2>EXAMPLES</h2>
<p>Listen for clients with password 'MySecret':</p>
<p><code>$ mkdir /tmp/foo &amp;&amp; cd /tmp/foo</code></p>
<p><code>$ blitz -s MySecret -l</code></p>
<p>Copy 'file.dat' to /tmp/foo/file.dat on the server:</p>
<p><code>$ blitz -s MySecret file.dat</code></p>
<p>Copy '/etc/ssh/ssh*config' to /tmp/foo/etc/ssh/ on the server:</p>
<p><code>$ blitz -s MySecret /etc/ssh/ssh*config</code></p>
<p>It is also possible to limit the amount of path information that is sent as implied directories for each path you specify. You can insert a dot and a slash into the source path, like this:</p>

<p><code>$ blitz -s MySecret /etc/./ssh/ssh*config</code></p><p>The received files will be stored to /tmp/foo/ssh/ instead of /tmp/foo/etc/ssh.</p><p>Copy recursively and limit bandwidth to 10kB/sec:</p>
<p><code>$ blitz -s MySecret -o 'RSOPT=--bwlimit=10' /usr/./share</code></p>
<p>Copy the entire root file-system:</p>
<p><code>$ blitz -s MySecret -o 'RSOPT=-x' /</code></p>
<p>Copy specific files read from standard input:</p>
<p><code>$ find . -name '*.conf' | blitz -s MySecret -f -</code></p>
<p>Run a permanent server (daemon) through TOR:</p>
<p><code>$ blitz -s MySecret -l -D -T</code></p> <h2>ENVIRONMENT</h2>
<p>See gs-netcat(1) for a list of supported environment variables.</p> <h2>SEE ALSO</h2>
<p>gsocket(1), gs-netcat(1), gs-sftp(1), gs-mount(1), <a href="/docs/linux/man/1-rsync/">rsync</a>(1)</p> <h2>BUGS</h2>
<p>Efforts have been made to have <code>blitz</code> &quot;do the right thing&quot; in all its various modes. If you believe that it is doing the wrong thing under whatever circumstances, please notify me (skyper@thc.org) and tell me how you think it should behave.</p>
