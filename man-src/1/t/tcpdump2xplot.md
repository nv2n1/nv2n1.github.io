---
title: "tcpdump2xplot(1)"
name: "tcpdump2xplot"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpdump2xplot/"
description: "tcpdump2xplot – converts tcpdump output to xplot input for analysis"
---

<p><code>tcpdump2xplot</code> – converts tcpdump output to xplot input for analysis</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tcpdump2xplot</code></td> <td>[<var>-?</var>] [<var>-c</var>] [<var>-help</var>] [<var>-list[filename]</var>] [<var>-plot[filename]</var>] [<var>-q</var>] [<var>-r</var>] [<var>-s</var>] [<var>-t</var>] [<var>-w</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tcpdump2xplot</code> takes the output of</p>
<p><code>tcpdump -tt -S ...</code></p><p>and plots it in terms of sequence-number versus time, with other info displayed (e.g., the TCP window, acks, etc.).</p><h2>OPTIONS</h2>
<p><var>-?,</var> <var>-help</var> prints a help message. <var>-c,</var> ``cumulative'', adds all the data coming from a server. <var>-list[filename]</var> prints the list of generated plot files to filename. <var>-plot[filename]</var> plots the packets from <var>filename.</var> The filename may be built out of a hostname and port number, e.g.: abc.def.com:1234. The default is</p>
<p><code>fromhost:fromport-tohost:toport.xplot</code></p><p>where <var>fromhost,</var> <var>fromport,</var> <var>thost,</var> <var>toport</var> are extracted as conversations from the <code>tcpdump</code> data. <var>-q</var> means &quot;quiet&quot; --- no visible output. <var>-r</var> means use relative sequence numbers. <var>-s</var> means break up conversations on TCP syns. <var>-t</var> convert time to decimal number of seconds. <var>-w</var> plots the TCP window.</p> <h2>SEE ALSO</h2>
<p>tcpdump(1), xplot.org(1)</p> <h2>BUGS</h2>
<p><code>tcpdump2xplot</code> may not deal properly with output from tcpdump that is not TCP. Either filter to only tcp or be careful.</p> <h2>HISTORY</h2>
<p>The <code>tcpdump2xplot</code> has been contributed by <code>xplot.org</code> users. Thanks to Garret Wollman for contributing the original tcpdump2xplot.pl script and thanks to Eric Prud'hommeaux (@ w3.org) for making &lt;http://www.w3.org/pub/WWW/config/tcpdump2xplot.pl&gt; available, a much improved version. The one included here is a slightly improved version of Eric's.</p>
