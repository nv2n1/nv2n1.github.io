---
title: "tcpbug(1)"
name: "tcpbug"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpbug/"
description: "tcpbug – TCP/IP connection bugging device"
---

<p>tcpbug – TCP/IP connection bugging device</p> <h2>SYNOPSIS</h2>
<pre><code>tcpbug [-cx] [-btT] local-port remote-host remote-port</code></pre><h2>DESCRIPTION</h2>
<p><b>tcpbug</b> forwards a TCP/IP connection to port <i>local-port</i> on the local machine to the port <i>remote-port</i> on <i>remote-host</i> while spying on the connection and writing all data passing through to standard output. All data coming from the client is printed with a greater than sign (<b>&gt;</b>) first on each line, and all data coming from the server is printed with a less than sign (<b>&lt;</b>) first on each line. Any byte offsets and time-stamps are printed before the greater than or less than sign, and are separated from each other by a colon (<b>:</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Print the offset of the first byte in the stream for each line.</dd> 
<dt><b>-c</b></dt> 
<dd>Display bytes as individual characters. Printable characters are displayed directly, some control characters appear as C-language escapes (<b>\n</b>, <b>\r</b>, <b>\t</b> et.c), while others appear as 3-digit octal numbers. This should be similar to the -c switch of <b><a href="/docs/linux/man/1-od/">od</a></b>(1).</dd> 
<dt><b>-t</b></dt> 
<dd>Print the time at which the data was received for each line. The time is the number of seconds and microseconds, separated by a decimal point (<b>.</b>), since 00:00 UTC, January 1, 1970, as reported by gettimeofday().</dd> 
<dt><b>-T</b></dt> 
<dd>Print the time at which the data was received for each line. The time is the number of seconds and microseconds, separated by a decimal point (<b>.</b>), since the connections were established.</dd> 
<dt><b>-x</b></dt> 
<dd>Display each byte as a two digit hexadecimal number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tcpconnect</b>(1), <b>tcplisten</b>(1), <b><a href="/docs/linux/man/1-od/">od</a></b>(1).</p> <h2>BUGS</h2>
<p>The names of the options are not yet finalized, and may change at a future release.</p>
