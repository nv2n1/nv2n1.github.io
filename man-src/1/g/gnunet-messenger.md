---
title: "gnunet-messenger(1)"
name: "gnunet-messenger"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-messenger/"
description: "gnunet-messenger – Open and connect to rooms using the MESSENGER service to chat."
---

<p><code>gnunet-messenger</code> – Open and connect to rooms using the MESSENGER service to chat.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-messenger</code></td> <td>[<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-d</code> <var>PEERIDENTITY</var> | <code>--door=</code><var>PEERIDENTITY</var>] [<code>-e</code> <var>IDENTITY</var> | <code>--ego=</code><var>IDENTITY</var>] [<code>-h</code> | <code>--help</code>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var>] [<code>-p</code> | <code>--private</code>] [<code>-r</code> <var>ROOMKEY</var> | <code>--room=</code><var>ROOMKEY</var>] [<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>gnunet-messenger</code> is a command line tool to connect to rooms using the MESSENGER service to chat.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use the specified configuration file <var>FILENAME</var>.</dd> 
<dt><code>-d</code> <var>PEERIDENTITY</var> | <code>--did=</code><var>PEERIDENTITY</var></dt> 
<dd>peer identity to entry into the room.</dd> 
<dt><code>-e</code> <var>IDENTITY</var> | <code>--ego=</code><var>IDENTITY</var></dt> 
<dd>identity to use for messaging</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print short help on options.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Use LOGLEVEL for logging. Valid values are DEBUG, INFO, WARNING and ERROR.</dd> 
<dt><code>-l</code> <var>LOGFILE</var> | <code>--logfile=</code><var>LOGFILE</var></dt> 
<dd>Configure logging to write logs to <var>LOGFILE</var>.</dd> 
<dt><code>-p</code> | <code>--private</code></dt> 
<dd>flag to enable private mode.</dd> 
<dt><code>-r</code> <var>ROOMKEY</var> | <code>--room=</code><var>ROOMKEY</var></dt> 
<dd>key of the room to connect to.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print GNUnet version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook.</p>
 <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
