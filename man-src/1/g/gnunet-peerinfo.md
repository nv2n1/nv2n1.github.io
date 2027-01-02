---
title: "gnunet-peerinfo(1)"
name: "gnunet-peerinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-peerinfo/"
description: "gnunet-peerinfo – display information about other peers"
---

<p><code>gnunet-peerinfo</code> – display information about other peers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-peerinfo</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-g</code> | <code>--get-hello</code>] [<code>-h</code> | <code>--help</code>] [<code>-i</code> | <code>--info</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code> <code>-ns</code> <var>LOGFILE</var>] [<code>-n</code> | <code>--numeric</code>] [<code>-p</code> <var>HELLO</var> | <code>--put-hello=</code><var>HELLO</var>] [<code>-q</code> | <code>--quiet</code>] [<code>-s</code> | <code>--self</code>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-peerinfo</code> displays the known addresses and trust of known peers.</p>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Load config file, default FILENAME of the config is ~/.config/gnunet.conf.</dd> 
<dt><code>-g</code> | <code>--get-hello</code></dt> 
<dd>Output HELLO uri(s)</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-i</code> | <code>--info</code></dt> 
<dd>List all known peers (and their addresses).</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Set the loglevel</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code> <code>-ns</code> <var>LOGFILE</var></dt> 
<dd>Log messages to LOGFILE</dd> 
<dt><code>-n</code> | <code>--numeric</code></dt> 
<dd>Disable resolution of IPs to hostnames</dd> 
<dt><code>-p</code> <var>HELLO</var> | <code>--put-hello=</code><var>HELLO</var></dt> 
<dd>Add given HELLO uri to the database</dd> 
<dt><code>-q</code> | <code>--quiet</code></dt> 
<dd>Do not print anything but the peer identities</dd> 
<dt><code>-s</code> | <code>--self</code></dt> 
<dd>Print only our own identity. Together with <code>-q</code>, this is the exact line that other peers would have to put in to their friends file in order to consider this peer one of their friends in F2F mode.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number</dd>
</dl> <h2>SEE ALSO</h2>
<p>gnunet.conf(5)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
