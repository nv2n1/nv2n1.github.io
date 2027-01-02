---
title: "tcpstat(1)"
name: "tcpstat"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpstat/"
description: "tcpstat – report network interface statistics"
---

<p><code>tcpstat</code> – report network interface statistics</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tcpstat</code></td> <td>[<code>-?haeFlp</code>] [<code>-B</code> <var>bps</var>] [<code>-b</code> <var>bps</var>] [<code>-f</code> <var>filter expr</var>] [<code>-i</code> <var>interface</var>] [<code>-o</code> <var>output</var>] [<code>-R</code> <var>seconds</var>] [<code>-r</code> <var>filename</var>] [<code>-s</code> <var>seconds</var>] [<var>interval</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tcpstat</code> reports certain network interface statistics much like <a href="/docs/linux/man/8-vmstat/">vmstat</a>(8) does for system statistics. Statistics include bandwidth being used, number of packets, average packet size, and much more.</p>
<p>Network information is collected either by reading data from <var>filename</var>, or by directly monitoring the network interface <var>interface</var>. The default action for <code>tcpstat</code> is to automatically search for an appropriate interface, and to show current statistics on it.</p>
<p><var>interval</var> is the sample interval, in seconds, in which the statistics are based upon and when in default mode, how often the display is updated. If -1 is given, then the interval is taken to be the entire length of the sample. Default is 5 seconds.</p>
<p>When reading data from <var>filename</var>, <code>tcpstat</code> will exit immediately after the entire file has been processed. When collecting data from <var>interface</var>, <code>tcpstat</code> will keep running unless the <code>-s</code> option had been specified.</p> <h2>OPTIONS</h2>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Accounting mode. Displays the estimated number of bytes per second, minute, hour, day, and month.</dd> 
<dt><code>-b</code> <var>bps</var></dt> 
<dd>Bandwidth mode. Displays the total number of seconds the data-throughput exceeded <var>bps</var>, and the percentage of total time this was, as if the interface were limited to <var>bps</var> bits per second. See the NOTES section below to see how the <var>interval</var> affects bandwidth calculation.</dd> 
<dt><code>-B</code> <var>bps</var></dt> 
<dd>&quot;Dumb&quot; bandwidth mode. Displays the total number of seconds the data-throughput exceeded <var>bps</var>, and the percentage of total time this was. See the NOTES section below to see difference between &quot;dumb&quot; and normal bandwidth modes.</dd> 
<dt><code>-e</code></dt> 
<dd>Suppresses the display of empty intervals.</dd> 
<dt><code>-F</code></dt> 
<dd>Flush all output streams after printing each interval. Sometimes useful when redirecting output into a file, or piping tcpstat into another program like <a href="/docs/linux/man/1-grep/">grep</a>(1).</dd> 
<dt><code>-f</code> <var>filter expr</var></dt> 
<dd>Filter the packets according the rules given by <var>filter expr</var>. For the syntax of these rules, see tcpdump(1). The argument must be quoted if it contains spaces in order to separate it from other options.</dd> 
<dt><code>-h</code>, <code>-</code>?</dt> 
<dd>Display version and a brief help message.</dd> 
<dt><code>-i</code> <var>interface</var></dt> 
<dd>Do a live capture (rather than read from a file) on the interface <var>interface</var> given on the command line. If <var>interface</var> is &quot;auto&quot; then <code>tcpstat</code> tries to find an appropriate one by itself.</dd> 
<dt><code>-l</code></dt> 
<dd>Include the size of the link-layer header when calculating statistics. (Ethernet only, right now. Usually 14 bytes per packet.)</dd> 
<dt><code>-p</code></dt> 
<dd>Set the interface into non-promiscuous mode (promiscuous is the default) when doing live captures.</dd> 
<dt><code>-o</code> <var>format</var></dt> 
<dd>Set the output format when displaying statistics. See the OUTPUT FORMAT section below for a description of the syntax.</dd> 
<dt><code>-R</code> <var>seconds</var></dt> 
<dd>Show the timestamp relative to <var>seconds</var>. Avoid this option, because it will most likely go away in future versions.</dd> 
<dt><code>-r</code> <var>filename</var></dt> 
<dd>Read all data from <var>filename</var>, which may be a regular file, a named pipe or &quot;-&quot; to read it's data from standard input. Acceptable file formats include pcap (tcpdump(1) files) and &quot;snoop&quot; format files. <var>filename</var> is usually a file created by the tcpdump(1) command using the &quot;-w&quot; option.</dd> 
<dt><code>-s</code> <var>seconds</var></dt> 
<dd>When monitoring an interface, <code>tcpstat</code> runs for only <var>seconds</var> seconds, and then quits. When reading from a data file, <code>tcpstat</code> prints statistics for <var>seconds</var> seconds relative to the first packet seen.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>The <var>output</var> string is any quoted string, and <code>tcpstat</code> will write this string to the stdout. In addition, <code>tcpstat</code> will substitute certain values for substrings which begin with a &quot;%&quot;, as well as most standard <a href="/docs/linux/man/3-printf/">printf</a>(3) &quot;\&quot; escape characters. Here is a list of all substitution strings:</p>
<dl> 
<dt>%A</dt> 
<dd>the number of ARP packets</dd> 
<dt>%a</dt> 
<dd>the average packet size in bytes</dd> 
<dt>%B</dt> 
<dd>the number of bytes per second</dd> 
<dt>%b</dt> 
<dd>the number of bits per second</dd> 
<dt>%C</dt> 
<dd>the number of ICMP and ICMPv6 packets</dd> 
<dt>%d</dt> 
<dd>the standard deviation of the size of each packet in bytes</dd> 
<dt>%I</dt> 
<dd>the number of IPv4 packets</dd> 
<dt>%l</dt> 
<dd>the network &quot;load&quot; over the last minute, similar to <a href="/docs/linux/man/1-uptime/">uptime</a>(1)</dd> 
<dt>%M</dt> 
<dd>the maximum packet size in bytes</dd> 
<dt>%m</dt> 
<dd>the minimum packet size in bytes</dd> 
<dt>%N</dt> 
<dd>the number of bytes</dd> 
<dt>%n</dt> 
<dd>the number of packets</dd> 
<dt>%p</dt> 
<dd>the number of packets per second</dd> 
<dt>%R</dt> 
<dd>same as %S, but relative to the first packet seen</dd> 
<dt>%r</dt> 
<dd>same as %s, but relative to the first packet seen</dd> 
<dt>%S</dt> 
<dd>the timestamp for the interval in seconds after the &quot;UNIX epoch&quot;</dd> 
<dt>%s</dt> 
<dd>the timestamp for the interval in seconds.microseconds after the &quot;UNIX epoch&quot;</dd> 
<dt>%T</dt> 
<dd>the number of TCP packets</dd> 
<dt>%U</dt> 
<dd>the number of UDP packets</dd> 
<dt>%V</dt> 
<dd>the number of IPv6 packets</dd> 
<dt>%<var>number</var></dt> 
<dd>switch the output to the file descriptor <var>number</var> at this point in the string. All output for each interval before this parameter is by default the standard output (file descriptor 1). Useful when redirecting the output into more than one file (or fifo) for separate statistics. Be sure you know where they are going. Writing to &quot;dangling&quot; file descriptors (without directing them to a specific destination) may produce unexpected results.</dd> 
<dt>%%</dt> 
<dd>the &quot;%&quot; character</dd>
</dl>
<p>The default <var>format</var> string for <code>tcpstat</code> is:</p>
<p>&quot;Time:%S\tn=%n\tavg=%a\tstddev=%d\tbps=%b\n&quot;</p>
<p>which will produce an output which would look similar to:</p> <pre>Time:940948785	n=107	avg=251.81	stddev=422.45	bps=43110.40
Time:940948790	n=99	avg=400.21	stddev=539.39	bps=63393.60
Time:940948795	n=43	avg=257.16	stddev=352.83	bps=17692.80</pre> <p>It is worth noting for example, that many of the protocol filters (%T, %U, etc.) may be seen as being redundant because protocols can be filtered using <code>-f</code> (see OPTIONS above)</p> <h2>SIGNALS</h2>
<p>Upon receiving a SIGINT, <code>tcpstat</code> will print any remaining statistics, and then exit. Upon receiving a SIGUSR1 when printing intervals, <code>tcpstat</code> will print the current statistics immediately. This can be useful when using an interval length of &quot;-1&quot; to print statistics on demand.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/bpf<b>n</b></dt> 
<dd>the packet filter device</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>tcpstat -i fxp0</code></p>
<p>Displays the default statistics every 5 seconds of all traffic currently passing through the fxp0 network interface.</p>

<p><code>tcpstat -r file.dump</code></p>
<p>Displays the default statistics every 5 seconds from the tcpdump(1) generated file &quot;file.dump&quot;.</p>

<p><code>tcpstat -f 'port (smtp or http)' -o '%S %b\n' -r file.dump 2.3</code></p>
<p>Displays every 2.3 seconds the timestamp together with smtp and http traffic throughput of the data from &quot;file.dump&quot;, in a format which would be suitable for <a href="/docs/linux/man/1-gnuplot/">gnuplot</a>(1).</p>

<p><code>tcpstat -b 28800 -r file.dump 0.5</code></p>
<p>Displays what percentage of the traffic in file.dump exceeded the speed of my modem (28800 bits per second.)</p> <h2>SEE ALSO</h2>
<p>tcpdump(1), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), <a href="/docs/linux/man/4-bpf/">bpf</a>(4), <a href="/docs/linux/man/3-printf/">printf</a>(3)</p> <h2>NOTES</h2> <h3>Interval size affects bandwidth</h3>
<p>Due to the nature of how bandwidth is actually measured (from discrete samples of data), the bandwidth numbers displayed will vary according to the <var>interval</var> variable. Generally speaking, if you often have rapid bursts of packet data, the bandwidth reported will not reflect this when <var>interval</var> is sufficiently large. This results in an &quot;averaging&quot; effect, which may or may not be desired. On the other hand, if <var>interval</var> is too small (say &lt; 0.01), this results in unrealistically large bandwidths for very short amounts of time.</p>
<p>The reason for the latter is that most network interfaces do not hand over packets bit by bit, but rather packet by packet. Thus, each packet is reported as being transferred &quot;instantaneously&quot;, resulting in &quot;infinite&quot; (or rather indeterminable) bandwidth. Thus, when counting single bits on the wire, there really is no such thing as &quot;bandwidth&quot; because they aren't really moving from the network stack's point of view (cf. Zeno's Paradox.)</p>
<p>A possible solution is to internally spline the packet sizes together and report the bandwidth as the scalar integral over the given interval, but this has yet to be implemented, and to be honest, would be the proverbial cruise missile to destroy an ant hill.</p>
<p>That being said (whew!), a &quot;good value&quot; for <var>interval</var> is usually somewhere between 0.5 and 2.</p> <h3>Difference between normal and 'dumb' bandwidth modes.</h3>
<p>In normal bandwidth mode, when an interval exceeds the given bandwidth, the extra bytes are &quot;moved&quot; into the next interval. This has the effect of trying to imagine how overloaded an interface would be if the interface had a smaller bandwidth, yet same amount of data tried to get through.</p>
<p>In &quot;dumb&quot; bandwidth mode, each interval which exceeds the given bandwidth is simply counted. Nothin' else.</p> <h2>HISTORY</h2>
<p><code>tcpstat</code> was first written in Winter 1998 using FreeBSD 3.0, and then finally retrofitted for Linux in Spring 2000.</p> <h2>AUTHORS</h2>
<p>Paul Herman ⟨pherman@frenchfries.net⟩ <br/> Cologne, Germany.</p>
<p>Please send all bug reports to this address.</p> <h2>BUGS</h2>
<p>Not tested with link types other than Ethernet, PPP, and &quot;None&quot; types.</p>
<p>There may be problems reading non-IPv4 packets across platforms when reading null type link layers. This is due to a lack of a standardized packet type descriptor in libpcap for this link type.</p>
<p>Snoop file formats cannot be read from stdin or named pipes.</p>
