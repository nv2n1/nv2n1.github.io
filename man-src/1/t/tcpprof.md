---
title: "tcpprof(1)"
name: "tcpprof"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpprof/"
description: "tcpprof – report profile of network traffic"
---

<p><code>tcpprof</code> – report profile of network traffic</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tcpprof</code></td> <td>[<code>-?hdnpR</code>] [<code>-f</code> <var>filter expr</var>] [<code>-i</code> <var>interface</var>] [<code>-P</code> <var>port</var>] [<code>-r</code> <var>filename</var>] [<code>-s</code> <var>seconds</var>] [<code>-S</code> <var>letters</var>] [<code>-t</code> <var>lines</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tcpprof</code> reports a profile of network traffic by ranking it by link type, ip protocol, TCP/UDP port, ip address, or network address.</p>
<p>Network information is collected either by reading data from <var>filename</var>, or by directly monitoring the network interface <var>interface</var>. The default action for <code>tcpprof</code> is to automatically search for an appropriate interface, and to generate a profile before it exits.</p>
<p>When reading data from <var>filename</var>, <code>tcpprof</code> will display the profile and exit immediately after the entire file has been processed. When collecting data from <var>interface</var>, <code>tcpprof</code> will keep running unless the <code>-s</code> option had been specified.</p> <h2>OPTIONS</h2>
<p>The options are as follows:</p>
<dl> 
<dt><code>-f</code> <var>filter expr</var></dt> 
<dd>Filter the packets according the rules given by <var>filter expr</var>. For the syntax of these rules, see tcpdump(1). The argument must be quoted if it contains spaces in order to separate it from other options.</dd> 
<dt><code>-h</code>, <code>-</code>?</dt> 
<dd>Display version and a brief help message.</dd> 
<dt><code>-d</code></dt> 
<dd><code>tcpprof</code> will track the source and destination information separately, where applicable, and identify source data with a &quot;&gt;&quot; and destination data with &quot;&lt;&quot;. For example, a &quot;http &lt;&quot; statistic signifies all traffic with destination port 80 (http). This option only applies to port, host and network statistics.</dd> 
<dt><code>-i</code> <var>interface</var></dt> 
<dd>Do a live capture (rather than read from a file) on the interface <var>interface</var> given on the command line. If <var>interface</var> is &quot;auto&quot; then <code>tcpprof</code> tries to find an appropriate one by itself.</dd> 
<dt><code>-P</code> <var>port</var></dt> 
<dd>This tells <code>tcpprof</code> to ignore TCP and UDP ports greater than or equal to <var>port</var> when displaying port statistics. This is not the same as filtering these port numbers out of the data set. This way, packets with i.e. the source port above <var>port</var> and the destination port below <var>port</var> will be able to still count the lower port number as a statistic. In addition, this doesn't affect the other statistic types (link, protocol, etc.)</dd> 
<dt><code>-p</code></dt> 
<dd>Set the interface into non-promiscuous mode (promiscuous is the default) when doing live captures.</dd> 
<dt><code>-r</code> <var>filename</var></dt> 
<dd>Read all data from <var>filename</var>, which may be a regular file, a named pipe or &quot;-&quot; to read it's data from standard input. Acceptable file formats include pcap (tcpdump(1) files) and &quot;snoop&quot; format files. <var>filename</var> is usually a file created by the tcpdump(1) command using the &quot;-w&quot; option.</dd> 
<dt><code>-S</code> <var>letters</var></dt> 
<dd>Tells <code>tcpprof</code> which statistics to display. <var>letters</var> must be a string of one or more of the following letters: <dl> 
<dt>l</dt> 
<dd>show stats about the link layer</dd> 
<dt>i</dt> 
<dd>show stats about all ip protocols</dd> 
<dt>p</dt> 
<dd>show stats about TCP/UDP ports</dd> 
<dt>h</dt> 
<dd>show stats about hosts/ip addresses</dd> 
<dt>n</dt> 
<dd>show stats about network addresses</dd> 
<dt>a</dt> 
<dd>a synonym for &quot;liphn&quot;</dd> </dl> </dd> 
<dt><code>-s</code> <var>seconds</var></dt> 
<dd>When monitoring an interface, <code>tcpprof</code> runs for only <var>seconds</var> seconds, and then quits. Has no effect when reading data from a file.</dd> 
<dt><code>-t</code> <var>lines</var></dt> 
<dd>When printing a profile of the data, <code>tcpprof</code> will display a maximum of <var>lines</var> lines for each statistic.</dd>
</dl> <h2>SIGNALS</h2>
<p>Upon receiving a SIGINT, <code>tcpprof</code> will print any remaining statistics, and then exit.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/bpf<b>n</b></dt> 
<dd>the packet filter device</dd>
</dl> <h2>EXAMPLES</h2>
<p><code>tcpprof -i fxp0 -S a</code></p>
<p>Displays a complete profile of network data passing through the fxp0 network interface, after the user enters ^C (control C).</p>

<p><code>tcpprof -r file.dump -S a</code></p>
<p>Displays a complete profile of network data from the tcpdump(1) generated file &quot;file.dump&quot;.</p> <h2>SEE ALSO</h2>
<p>tcpdump(1), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), <a href="/docs/linux/man/4-bpf/">bpf</a>(4)</p> <h2>HISTORY</h2>
<p><code>tcpprof</code> was first written along side tcpstat in Winter 1998 using FreeBSD 3.0, and then finally retrofitted for Linux in Spring 2000. It became installed along with tcpstat since version 1.5.</p> <h2>AUTHORS</h2>
<p>Paul Herman ⟨pherman@frenchfries.net⟩ <br/> Cologne, Germany.</p>
<p>Please send all bug reports to this address.</p> <h2>BUGS</h2>
<p>Not tested with link types other than Ethernet, PPP, and &quot;None&quot; types.</p>
<p>There may be problems reading non-IPv4 packets across platforms when reading null type link layers. This is due to a lack of a standardized packet type descriptor in libpcap for this link type.</p>
<p>Snoop file formats cannot be read from stdin or named pipes.</p>
