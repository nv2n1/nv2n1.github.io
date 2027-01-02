---
title: "bittwiste(1)"
name: "bittwiste"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bittwiste/"
description: "bittwiste – pcap capture file editor"
---

<p><b>bittwiste</b> -- pcap capture file editor</p> <h2>SYNOPSIS</h2>
<pre><code>bittwiste [ -I input ] [ -O output ] [ -L layer ] [ -X payload ] [ -C ] [ -M linktype ] [ -D offset ] [ -R range ] [ -S timeframe ] [ -N repeat ] [ -G gaprange ] [ -P seed ] [ -T header ] [ header-specific-options ] [ -h ]</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the <i>bittwiste</i> program, the <i><a href="/docs/linux/man/3-pcap/">pcap</a></i>(3) capture file editor. <i>Bittwiste</i> is designed to work only with Ethernet frame, e.g. link type DLT_EN10MB in <i><a href="/docs/linux/man/3-pcap/">pcap</a></i>(3), with a maximum frame size of 1514 bytes which is equivalent to an MTU of 1500 bytes, 14 bytes for Ethernet header.</p>
<p><i>Bittwiste</i> can currently edit Ethernet, VLAN, ARP, IPv4, IPv6, ICMPv4, ICMPv6, TCP, and UDP headers. IPv6 packets with extension headers or next header field not matching ICMPv6, TCP, or UDP are not supported; <i>bittwiste</i> will simply write such packets as is to output trace file as it encounters them in the input trace file.</p>
<p>If run with the <b>-X</b> flag, you can append your own payload after any of the supported headers; specified using the <b>-L</b> and <b>-T</b> flag. <i>Bittwiste</i> will, if not run with the <b>-C</b> flag, recalculate the checksums for IPv4, ICMPv4, ICMPv6, TCP, and UDP headers, except for the last fragment of a fragmented IPv4 datagram; <i>bittwiste</i> does not currently support checksum correction for the last fragment of a fragmented IPv4 datagram.</p>
<p>While parsing the packets in an input trace file, <i>bittwiste</i> will skip, i.e. write to output trace file as is, any truncated packet, for example, an ICMPv4 packet with a captured length of 25 bytes (we need at least 28 bytes; 14 bytes for Ethernet header, minimum 20 bytes for IP header, and 4 bytes for ICMPv4 header) does not give enough information on its ICMPv4 header for <i>bittwiste</i> to read and modify it. In this case, you can utilize the <b>-L</b> and <b>-T</b> flag to copy the original packet up to its IP header and append your customized ICMPv4 header and data to the packet using the <b>-X</b> flag. When specifying payload that covers the ICMPv4, ICMPv6, TCP, or UDP header and its data, you can use zeros, e.g. 0000 for 2 bytes of zeros, for the header checksum which is then corrected automatically by <i>bittwiste</i>.</p>
<p>In order to simplify the way options are specified, you can only edit packets of a specific type supplied to the <b>-T</b> flag per execution of <i>bittwiste</i> on an input trace file. In addition, the <b>-T</b> flag must appear last among the general options which are the <b>-I</b>, <b>-O</b>, <b>-L</b>, <b>-X</b>, <b>-C</b>, <b>-M</b>, <b>-D</b>, <b>-R</b>, <b>-S</b>, <b>-N</b>, <b>-G</b>, and <b>-P</b> flag.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I <i>input</i></b></dt> 
<dd>Input pcap based trace file. Typically, <i>input</i> should be a file path to a pcap based trace file. However, for convenience, the following template names are also accepted to load trace file from one of the built-in templates:</dd>
<dd><b>eth</b> : Ethernet header <br/> <b>vlan</b> : VLAN header <br/> <b>arp</b> : ARP header <br/> <b>ip</b> : IPv4 header <br/> <b>ip6</b> : IPv6 header <br/> <b>icmp</b> : ICMPv4 header <br/> <b>icmp6</b> : ICMPv6 header <br/> <b>tcp</b> : IPv4 TCP header <br/> <b>ip6tcp</b> : IPv6 TCP header <br/> <b>udp</b> : IPv4 UDP header <br/> <b>ip6udp</b> : IPv6 UDP header</dd> 
 
<dd>Example: <b>-I</b> icmp</dd></dl>
<dl> 
<dt><b>-O <i>output</i></b></dt> 
<dd>Output trace file.</dd> 
<dt><b>-L <i>layer</i></b></dt> 
<dd>Copy up to the specified <i>layer</i> and discard the remaining data. Value for <i>layer</i> must be either 2, 3, or 4 where 2 for Ethernet and VLAN, 3 for ARP, IPv4, or IPv6, and 4 for ICMPv4, ICMPv6, TCP, or UDP.</dd> 
<dt><b>-X <i>payload</i> or <i>range</i> or <i>range:payload</i></b></dt> 
<dd>Append <i>payload</i> in hex digits to the end of each packet. If <i>range</i> is specified, e.g. 0-1000, a random payload with a size between 0 and 1000 bytes (inclusive) will be generated for each packet. If <i>range:payload</i> is specified, e.g. 0-1000:0302aad1, a payload of random size between 0 to 1000 bytes will be generated, containing a repeated sequence of the specified bytes (0x0302aad1). The maximum payload size is 65535 bytes.</dd>
<dd>Examples: <br/> <b>-X</b> 0302aad1 <br/> <b>-X</b> 0-1000 <br/> <b>-X</b> 20-20 <br/> <b>-X</b> 0-1000:00 <br/> <b>-X</b> 0-1000:ff <br/> <b>-X</b> 0-1000:0302aad1</dd> 
 
<dd><b>-X</b> flag is ignored if <b>-L</b> and <b>-T</b> flag are not specified.</dd></dl>
<dl> 
<dt><b>-C</b></dt> 
<dd>Specify this flag to disable checksum correction. Checksum correction is applicable for non-fragmented supported packets only.</dd> 
<dt><b>-M <i>linktype</i></b></dt> 
<dd>Replace the <i>linktype</i> stored in the pcap file header. Typically, value for <i>linktype</i> is 1 for Ethernet. <br/> Example: <b>-M</b> 12 (for raw IP), <b>-M</b> 51 (for PPPoE)</dd>
<dd>For the complete list, see: <br/> <i>https://www.tcpdump.org/linktypes.html</i></dd></dl>
<dl> 
<dt><b>-D <i>offset</i></b></dt> 
<dd>Delete the specified byte <i>offset</i> from each packet. <br/> First byte (starting from link layer header) starts from 1. <br/> <b>-L</b>, <b>-X</b>, <b>-C</b> and <b>-T</b> flag are ignored if <b>-D</b> flag is specified. <br/> Example: <b>-D</b> 15-40, <b>-D</b> 10, or <b>-D</b> 18-9999</dd> 
<dt><b>-R <i>range</i></b></dt> 
<dd>Save only the specified <i>range</i> of packets. <br/> Example: <b>-R</b> 5-21 or <b>-R</b> 9</dd> 
<dt><b>-S <i>timeframe</i></b></dt> 
<dd>Save only the packets within the specified <i>timeframe</i> with up to one-second resolution using DD/MM/YYYY,HH:MM:SS as the format for start and end time in <i>timeframe</i>. <br/> Example: <b>-S</b> 22/10/2006,21:47:35-24/10/2006,13:16:05 <br/> <b>-S</b> flag is evaluated after <b>-R</b> flag.</dd> 
<dt><b>-N <i>repeat</i></b></dt> 
<dd>Duplicate packets from the <i>input</i> trace file <i>repeat</i> times. Use this flag to create a stream of packets, each with, for example, a random tcp sequence number, from a 1-packet trace file. <br/> Example: <b>-N</b> 100000 <br/> <b>-N</b> flag is evaluated after <b>-R</b> and <b>-S</b> flag.</dd> 
<dt><b>-G <i>gaprange</i></b></dt> 
<dd>Apply inter-packet gap between packets in microseconds from 0 to (2^31 - 1). Values in <i>gaprange</i> are inclusive and selected randomly. A single value implies a fixed gap. <br/> Example: <b>-G</b> 1000-10000 or <b>-G</b> 1000 <br/> <b>-G</b> flag is evaluated after <b>-R</b>, <b>-S</b>, and <b>-N</b> flag.</dd> 
<dt><b>-P <i>seed</i></b></dt> 
<dd>Positive integer (0 to 2^32 - 1) to seed the random number generator (RNG) used, for example, to generate random port number. If unset, current timestamp will be used as the RNG seed.</dd>
<dd>bittwiste uses Mersenne Twister for high-speed uniformly distributed random number generation.</dd></dl>
<dl> 
<dt><b>-T <i>header</i></b></dt> 
<dd>Edit only the specified <i>header</i>. Possible keywords for <i>header</i> are, <b>eth</b>, <b>vlan</b>, <b>arp</b>, <b>ip</b>, <b>ip6</b>, <b>icmp</b>, <b>icmp6</b>, <b>tcp</b>, or <b>udp</b>. <b>-T</b> flag must appear last among the general options.</dd> 
<dt><b>-h</b></dt> 
<dd>Print version information and usage.</dd> 
<dt><i>header-specific-options</i></dt> 
<dd>Each packet that matches the type supplied to the <b>-T</b> flag is modified based on the options described below:</dd>
<dd>Options for <b>eth</b> (RFC 894):</dd></dl> <dl> 
<dt><b>-d <i>dmac</i> or <i>omac</i>,<i>nmac</i></b></dt> 
<dd>Destination MAC address. If <i>omac</i> and <i>nmac</i> are specified, any instances of <i>omac</i> in the destination MAC address field will be replaced with <i>nmac</i>. You can also use the string 'rand' for a random MAC address.</dd>
<dd>Examples: <br/> <b>-d</b> 00:08:55:64:65:6a <br/> <b>-d</b> rand <br/> <b>-d</b> 00:08:55:64:65:6a,rand</dd></dl>
<dl> 
<dt><b>-s <i>smac</i> or <i>omac</i>,<i>nmac</i></b></dt> 
<dd>Source MAC address. If <i>omac</i> and <i>nmac</i> are specified, any instances of <i>omac</i> in the source MAC address field will be replaced with <i>nmac</i>. You can also use the string 'rand' for a random MAC address.</dd>
<dd>Examples: <br/> <b>-s</b> 00:13:20:3e:ab:cf <br/> <b>-s</b> rand <br/> <b>-s</b> 00:13:20:3e:ab:cf,rand</dd></dl>
<dl> 
<dt><b>-t <i>type</i> or <i>ot</i>,<i>nt</i></b></dt> 
<dd>EtherType in integer value between 0 to 65535 or hexadecimal value between 0x0000 to 0xffff (16-bit). If <i>ot</i> and <i>nt</i> are specified, any instances of <i>ot</i> in the EtherType field will be replaced with <i>nt</i>. You can use the string 'rand' for a random EtherType. Following keywords are also accepted:</dd>
<dd><b>vlan</b> : 0x8100 (802.1Q VLAN) <br/> <b>ctag</b> : 0x8100 (802.1ad VLAN C-TAG for Q-in-Q) <br/> <b>stag</b> : 0x88a8 (802.1ad VLAN S-TAG for Q-in-Q) <br/> <b>ip</b> : 0x0800 <br/> <b>ip6</b> : 0x86dd <br/> <b>arp</b> : 0x0806</dd> 
 
<dd>Examples: <br/> <b>-t</b> ip <br/> <b>-t</b> 0x0800 <br/> <b>-t</b> rand <br/> <b>-t</b> 0x0800,rand</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/ieee-802-numbers</i></dd></dl>
<dl> 
<dt>Options for <b>vlan</b> (IEEE 802.1Q, 802.1ad):</dt> 
 
<dt><b>-i <i>id</i> or <i>oi</i>,<i>ni</i></b></dt> 
<dd>VLAN ID in integer value between 0 to 4095. If <i>oi</i> and <i>ni</i> are specified, any instances of <i>oi</i> in the VLAN ID field will be replaced with <i>ni</i>. You can use the string 'rand' for a random VLAN ID. This option can be repeated up to 4 times to edit stacked VLAN headers, i.e. Q-in-Q.</dd>
<dd>Examples: <br/> <b>-i</b> 2000 <br/> <b>-i</b> rand <br/> <b>-i</b> 1000,rand <br/> <b>-i</b> 100 <b>-i</b> 200 (outer S-TAG = 100, inner C-TAG = 200)</dd></dl>
<dl> 
<dt><b>-d <i>dei</i> or <i>od</i>,<i>nd</i></b></dt> 
<dd>VLAN DEI (drop eligible indicator; also known as CFI for canonical format indicator). Value must be 0 or 1. If <i>od</i> and <i>nd</i> are specified, any instances of <i>od</i> in the VLAN DEI field will be replaced with <i>nd</i>. You can use the string 'rand' for a random VLAN DEI. This option can be repeated up to 4 times to edit stacked VLAN headers, i.e. Q-in-Q.</dd>
<dd>Examples: <br/> <b>-d</b> 0 <br/> <b>-d</b> rand <br/> <b>-d</b> 1,rand <br/> <b>-d</b> 0 <b>-d</b> 1</dd></dl>
<dl> 
<dt><b>-p <i>pcp</i> or <i>op</i>,<i>np</i></b></dt> 
<dd>VLAN PCP (priority code point) in integer value between 0 to 7. If <i>op</i> and <i>np</i> are specified, any instances of <i>op</i> in the VLAN PCP field will be replaced with <i>np</i>. You can use the string 'rand' for a random VLAN PCP. This option can be repeated up to 4 times to edit stacked VLAN headers, i.e. Q-in-Q.</dd>
<dd>Mapping of <i>pcp</i> value from IEEE P802.1p:</dd> 
 
<dd><b>0</b> : Best effort <br/> <b>1</b> : Background <br/> <b>2</b> : Excellent effort <br/> <b>3</b> : Critical applications <br/> <b>4</b> : Video, &lt; 100 ms latency and jitter <br/> <b>5</b> : Voice, &lt; 10 ms latency and jitter <br/> <b>6</b> : Internetwork control <br/> <b>7</b> : Network control</dd> 
 
<dd>Examples: <br/> <b>-p</b> 2 <br/> <b>-p</b> rand <br/> <b>-p</b> 3,rand <br/> <b>-p</b> 7 <b>-p</b> 0</dd></dl>
<dl> 
<dt><b>-t <i>type</i> or <i>ot</i>,<i>nt</i></b></dt> 
<dd>Encapsulated EtherType in integer value between 0 to 65535 or hexadecimal value between 0x0000 to 0xffff (16-bit). If <i>ot</i> and <i>nt</i> are specified, any instances of <i>ot</i> in the encapsulated EtherType field will be replaced with <i>nt</i>. You can use the string 'rand' for a random encapsulated EtherType. Following keywords are also accepted:</dd>
<dd><b>vlan</b> : 0x8100 (802.1Q VLAN) <br/> <b>ctag</b> : 0x8100 (802.1ad VLAN C-TAG for Q-in-Q) <br/> <b>stag</b> : 0x88a8 (802.1ad VLAN S-TAG for Q-in-Q) <br/> <b>ip</b> : 0x0800 <br/> <b>ip6</b> : 0x86dd <br/> <b>arp</b> : 0x0806</dd> 
 
<dd>This option can be repeated up to 4 times to edit stacked VLAN headers, i.e. Q-in-Q.</dd> 
 
<dd>Examples: <br/> <b>-t</b> ip <br/> <b>-t</b> 0x0800 <br/> <b>-t</b> rand <br/> <b>-t</b> 0x0800,rand <br/> <b>-t</b> ctag <b>-t</b> ip</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/ieee-802-numbers</i></dd></dl>
<dl> 
<dt>Options for <b>arp</b> (RFC 826):</dt> 
 
<dt><b>-o <i>opcode</i></b></dt> 
<dd>Operation code in integer value between 0 to 65535. For example, you can set <i>opcode</i> to 1 for ARP request, 2 for ARP reply.</dd> 
<dt><b>-s <i>smac</i> or <i>omac</i>,<i>nmac</i></b></dt> 
<dd>Sender MAC address. If <i>omac</i> and <i>nmac</i> are specified, any instances of <i>omac</i> in the sender MAC address field will be replaced with <i>nmac</i>. You can also use the string 'rand' for a random MAC address.</dd>
<dd>Examples: <br/> <b>-s</b> 00:13:20:3e:ab:cf <br/> <b>-s</b> rand <br/> <b>-s</b> 00:13:20:3e:ab:cf,rand</dd></dl>
<dl> 
<dt><b>-p <i>sip</i> or <i>oip</i>,<i>nip</i></b></dt> 
<dd>Sender IP address. Example: <b>-p</b> 192.168.0.1 <br/> If <i>oip</i> and <i>nip</i> are specified, any instances of <i>oip</i> in the sender IP address field will be replaced with <i>nip</i>.</dd> 
<dt><b>-t <i>tmac</i> or <i>omac</i>,<i>nmac</i></b></dt> 
<dd>Target MAC address. If <i>omac</i> and <i>nmac</i> are specified, any instances of <i>omac</i> in the target MAC address field will be replaced with <i>nmac</i>. You can also use the string 'rand' for a random MAC address.</dd>
<dd>Examples: <br/> <b>-t</b> 00:08:55:64:65:6a <br/> <b>-t</b> rand <br/> <b>-t</b> 00:08:55:64:65:6a,rand</dd></dl>
<dl> 
<dt><b>-q <i>tip</i> or <i>oip</i>,<i>nip</i></b></dt> 
<dd>Target IP address. Example: <b>-q</b> 192.168.0.2 <br/> If <i>oip</i> and <i>nip</i> are specified, any instances of <i>oip</i> in the target IP address field will be replaced with <i>nip</i>.</dd> 
<dt>Options for <b>ip</b> (RFC 791):</dt> 
 
<dt><b>-c <i>ds_field</i></b></dt> 
<dd>6-bit DS field (first 6-bit of 8-bit type of service field).</dd>
<dd>Some of the service class name mapping to <i>ds_field</i> value from RFC 4594:</dd> 
 
<dd><b>0</b> : Standard (CS0) <br/> <b>8</b> : Low-priority data (CS1) <br/> <b>16</b> : OAM (CS2) <br/> <b>24</b> : Broadcast video (CS3) <br/> <b>32</b> : Real-time interactive (CS4)</dd> 
 
<dd>Example: <b>-c</b> 16 or <b>-c</b> 0x10 (to classify packet for operation and management of the network)</dd> 
 
<dd>For more information on DS field, see RFC 2474 and RFC 4594.</dd></dl>
<dl> 
<dt><b>-e <i>ecn_field</i></b></dt> 
<dd>2-bit ECN field (last 2-bit of 8-bit type of service field).</dd>
<dd><i>ecn_field</i> can be set to one of the 4 values below:</dd> 
 
<dd><b>0</b> : Not-ECT <br/> <b>1</b> : ECT(1) <br/> <b>2</b> : ECT(0) <br/> <b>3</b> : CE</dd> 
 
<dd>Example: <b>-e</b> 3 or <b>-e</b> 0x03 (to indicate congestion to the end hosts)</dd> 
 
<dd>For more information on ECN field, see RFC 3168.</dd></dl>
<dl> 
<dt><b>-i <i>id</i> or <i>oi</i>,<i>ni</i></b></dt> 
<dd>Identification in integer value between 0 to 65535. If <i>oi</i> and <i>ni</i> are specified, any instances of <i>oi</i> in the identification field will be replaced with <i>ni</i>. You can also use the string 'rand' for a random identification.</dd>
<dd>Example: <b>-i</b> 2000, <b>-i</b> rand, or <b>-i</b> 1000,rand</dd></dl>
<dl> 
<dt><b>-f <i>flags</i></b></dt> 
<dd>Control flags. Possible characters for <i>flags</i> are:</dd>
<dd><b>-</b> : remove all flags <br/> <b>r</b> : set the reserved flag <br/> <b>d</b> : set the don't fragment flag <br/> <b>m</b> : set the more fragment flag</dd> 
 
<dd>Example: <b>-f</b> d <br/> If any of the flags is specified, all original flags are removed automatically.</dd></dl>
<dl> 
<dt><b>-o <i>offset</i></b></dt> 
<dd>Fragment offset in integer value between 0 to 7770. Value for <i>offset</i> represents the number of 64-bit segments contained in earlier fragments which must not exceed 7770 (62160 bytes).</dd> 
<dt><b>-t <i>ttl</i> or <i>ot</i>,<i>nt</i></b></dt> 
<dd>Time to live in integer value between 0 to 255 (milliseconds). If <i>ot</i> and <i>nt</i> are specified, any instances of <i>ot</i> in the time to live field will be replaced with <i>nt</i>. You can also use the string 'rand' for a random time to live.</dd>
<dd>Example: <b>-t</b> 64, <b>-i</b> rand, or <b>-i</b> 64,rand</dd></dl>
<dl> 
<dt><b>-p <i>proto</i> or <i>op</i>,<i>np</i></b></dt> 
<dd>Protocol number in integer value between 0 to 255. If <i>op</i> and <i>np</i> are specified, any instances of <i>op</i> in the protocol number field will be replaced with <i>np</i>. You can also use the string 'rand' for a random protocol number. Some common protocol numbers are:</dd>
<dd><b>1</b> : Internet Control Message (ICMP) <br/> <b>6</b> : Transmission Control (TCP) <br/> <b>17</b> : User Datagram (UDP)</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/protocol-numbers</i></dd></dl>
<dl> 
<dt><b>-s <i>sip</i> or <i>oip</i>,<i>nip</i></b></dt> 
<dd>Source IP address. If <i>oip</i> and <i>nip</i> are specified, any instances of <i>oip</i> in the source IP address field will be replaced with <i>nip</i>. If CIDR notation (RFC 4632) is specified, e.g. 192.168.0.0/16, an IP address will be selected at random from the range.</dd>
<dd>Examples: <br/> <b>-s</b> 192.168.0.1 <br/> <b>-s</b> 127.0.0.1,192.168.0.0/16 <br/> <b>-s</b> 0.0.0.0/0 (random IPv4 throughout the entire range)</dd></dl>
<dl> 
<dt><b>-d <i>dip</i> or <i>oip</i>,<i>nip</i></b></dt> 
<dd>Destination IP address. If <i>oip</i> and <i>nip</i> are specified, any instances of <i>oip</i> in the destination IP address field will be replaced with <i>nip</i>. If CIDR notation (RFC 4632) is specified, e.g. 192.168.0.0/16, an IP address will be selected at random from the range.</dd>
<dd>Examples: <br/> <b>-d</b> 192.168.0.2 <br/> <b>-d</b> 127.0.0.2,192.168.0.0/16 <br/> <b>-d</b> 0.0.0.0/0 (random IPv4 throughout the entire range)</dd></dl>
<dl> 
<dt>Options for <b>ip6</b> (RFC 8200):</dt> 
 
<dt><b>-c <i>ds_field</i></b></dt> 
<dd>6-bit DS field (first 6-bit of 8-bit traffic class field).</dd>
<dd>Some of the service class name mapping to <i>ds_field</i> value from RFC 4594:</dd> 
 
<dd><b>0</b> : Standard (CS0) <br/> <b>8</b> : Low-priority data (CS1) <br/> <b>16</b> : OAM (CS2) <br/> <b>24</b> : Broadcast video (CS3) <br/> <b>32</b> : Real-time interactive (CS4)</dd> 
 
<dd>Example: <b>-c</b> 16 or <b>-c</b> 0x10 (to classify packet for operation and management of the network)</dd> 
 
<dd>For more information on DS field, see RFC 2474 and RFC 4594.</dd></dl>
<dl> 
<dt><b>-e <i>ecn_field</i></b></dt> 
<dd>2-bit ECN field (last 2-bit of 8-bit traffic class field).</dd>
<dd><i>ecn_field</i> can be set to one of the 4 values below:</dd> 
 
<dd><b>0</b> : Not-ECT <br/> <b>1</b> : ECT(1) <br/> <b>2</b> : ECT(0) <br/> <b>3</b> : CE</dd> 
 
<dd>Example: <b>-e</b> 3 or <b>-e</b> 0x03 (to indicate congestion to the end hosts)</dd> 
 
<dd>For more information on ECN field, see RFC 3168.</dd></dl>
<dl> 
<dt><b>-f <i>flow_label</i></b></dt> 
<dd>Flow label in integer value between 0 to 1048575 or hexadecimal value between 0x00000 to 0xfffff (20-bit). <br/> Example: <b>-f</b> 0</dd>
<dd>Value of 0 is to indicate that the packet does not belong to any flow. For more information, see RFC 6437.</dd></dl>
<dl> 
<dt><b>-n <i>next_header</i> or <i>on</i>,<i>nn</i></b></dt> 
<dd>Next header number in integer value between 0 to 255. If <i>on</i> and <i>nn</i> are specified, any instances of <i>on</i> in the next header field will be replaced with <i>nn</i>. You can also use the string 'rand' for a random next header number. Example of next header numbers:</dd>
<dd><b>0</b> : IPv6 Hop-by-Hop Option (HOPOPT) <br/> <b>6</b> : Transmission Control (TCP) <br/> <b>17</b> : User Datagram (UDP) <br/> <b>50</b> : Encap Security Payload (ESP) <br/> <b>51</b> : Authentication Header (AH) <br/> <b>58</b> : ICMP for IPv6 (IPv6-ICMP)</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/protocol-numbers</i></dd></dl>
<dl> 
<dt><b>-h <i>hop_limit</i> or <i>oh</i>,<i>nh</i></b></dt> 
<dd>Hop limit in integer value between 0 to 255. If <i>oh</i> and <i>nh</i> are specified, any instances of <i>oh</i> in the hop limit field will be replaced with <i>nh</i>. You can also use the string 'rand' for a random hop limit. Destination host should not discard a packet with hop limit equal to 0.</dd> 
<dt><b>-s <i>sip</i> or <i>oip</i>,<i>nip</i></b></dt> 
<dd>Source IP address. If <i>oip</i> and <i>nip</i> are specified, any instances of <i>oip</i> in the source IP address field will be replaced with <i>nip</i>. If CIDR notation (RFC 4291) is specified, e.g. 2001:db8::/64, an IP address will be selected at random from the range.</dd>
<dd>Examples: <br/> <b>-s</b> fd00::1 <br/> <b>-s</b> ::1,2001:db8::/64 <br/> <b>-s</b> ::/0 (random IPv6 throughout the entire range)</dd></dl>
<dl> 
<dt><b>-d <i>dip</i> or <i>oip</i>,<i>nip</i></b></dt> 
<dd>Destination IP address. If <i>oip</i> and <i>nip</i> are specified, any instances of <i>oip</i> in the destination IP address field will be replaced with <i>nip</i>. If CIDR notation (RFC 4291) is specified, e.g. 2001:db8::/64, an IP address will be selected at random from the range.</dd>
<dd>Examples: <br/> <b>-d</b> fd00::2 <br/> <b>-d</b> ::2,2001:db8::/64 <br/> <b>-d</b> ::/0 (random IPv6 throughout the entire range)</dd></dl>
<dl> 
<dt>Options for <b>icmp</b> (RFC 792):</dt> 
 
<dt><b>-t <i>type</i></b></dt> 
<dd>Type of message in integer value between 0 to 255. Some common messages are:</dd>
<dd><b>0</b> : Echo reply <br/> <b>3</b> : Destination unreachable <br/> <b>8</b> : Echo <br/> <b>11</b> : Time exceeded</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/icmp-parameters</i></dd></dl>
<dl> 
<dt><b>-c <i>code</i></b></dt> 
<dd>Error code for this ICMPv4 message in integer value between 0 to 255. For example, <i>code</i> for <b>time exceeded</b> message may have one of the following values:</dd>
<dd><b>0</b> : transit TTL exceeded <br/> <b>1</b> : reassembly TTL exceeded</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/icmp-parameters</i></dd></dl>
<dl> 
<dt>Options for <b>icmp6</b> (RFC 4443):</dt> 
 
<dt><b>-t <i>type</i></b></dt> 
<dd>Type of message in integer value between 0 to 255. Some common messages are:</dd>
<dd><b>3</b> : Time Exceeded <br/> <b>128</b> : Echo Request <br/> <b>129</b> : Echo Reply</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/icmpv6-parameters</i></dd></dl>
<dl> 
<dt><b>-c <i>code</i></b></dt> 
<dd>Code for this ICMPv6 message in integer value between 0 to 255. For example, <i>code</i> for <b>Time Exceeded</b> message may have one of the following values:</dd>
<dd><b>0</b> : hop limit exceeded in transit <br/> <b>1</b> : fragment reassembly time exceeded</dd> 
 
<dd>For the complete list, see: <br/> <i>https://www.iana.org/assignments/icmpv6-parameters</i></dd></dl>
<dl> 
<dt>Options for <b>tcp</b> (RFC 9293):</dt> 
 
<dt><b>-s <i>sport</i> or <i>op</i>,<i>np</i></b></dt> 
<dd>Source port number in integer value between 0 to 65535. If <i>op</i> and <i>np</i> are specified, any instances of <i>op</i> in the source port field will be replaced with <i>np</i>. You can also use the string 'rand' for a random port number.</dd>
<dd>Example: <b>-s</b> 2000, <b>-s</b> rand, or <b>-s</b> 1000,rand</dd></dl>
<dl> 
<dt><b>-d <i>dport</i> or <i>op</i>,<i>np</i></b></dt> 
<dd>Destination port number in integer value between 0 to 65535. If <i>op</i> and <i>np</i> are specified, any instances of <i>op</i> in the destination port field will be replaced with <i>np</i>. You can also use the string 'rand' for a random port number.</dd>
<dd>Example: <b>-d</b> 2000, <b>-d</b> rand, or <b>-d</b> 1000,rand</dd></dl>
<dl> 
<dt><b>-q <i>seq</i> or <i>os</i>,<i>ns</i></b></dt> 
<dd>Sequence number in integer value between 0 to 4294967295. If SYN control bit is set, e.g. character <b>s</b> is supplied to the <b>-f</b> flag, <i>seq</i> represents the initial sequence number (ISN) and the first data byte is ISN + 1. If <i>os</i> and <i>ns</i> are specified, any instances of <i>os</i> in the sequence number field will be replaced with <i>ns</i>. You can also use the string 'rand' for a random sequence number.</dd>
<dd>Example: <b>-q</b> 100000, <b>-q</b> rand, or <b>-q</b> 100000,rand</dd></dl>
<dl> 
<dt><b>-a <i>ack</i> or <i>oa</i>,<i>na</i></b></dt> 
<dd>Acknowledgment number in integer value between 0 to 4294967295. If ACK control bit is set, e.g. character <b>a</b> is supplied to the <b>-f</b> flag, <i>ack</i> represents the value of the next sequence number that the receiver is expecting to receive. If <i>oa</i> and <i>na</i> are specified, any instances of <i>oa</i> in the acknowledgment number field will be replaced with <i>na</i>. You can also use the string 'rand' for a random acknowledgment number.</dd>
<dd>Example: <b>-a</b> 100000, <b>-a</b> rand, or <b>-a</b> 100000,rand</dd></dl>
<dl> 
<dt><b>-f <i>flags</i></b></dt> 
<dd>Control flags. Possible characters for <i>flags</i> are:</dd>
<dd><b>-</b> : remove all flags <br/> <b>c</b> : congestion window reduced <br/> <b>e</b> : explicit congestion notification echo <br/> <b>u</b> : urgent pointer field is significant <br/> <b>a</b> : acknowledgment field is significant <br/> <b>p</b> : push function <br/> <b>r</b> : resets the connection <br/> <b>s</b> : synchronizes the sequence numbers <br/> <b>f</b> : no more data from sender</dd> 
 
<dd>Example: <b>-f</b> s <br/> If any of the flags is specified, all original flags are removed automatically.</dd></dl>
<dl> 
<dt><b>-w <i>win</i></b></dt> 
<dd>Window size in integer value between 0 to 65535. If ACK control bit is set, e.g. character <b>a</b> is supplied to the <b>-f</b> flag, <i>win</i> represents the number of data bytes, beginning with the one indicated in the acknowledgment number field that the receiver is willing to accept.</dd> 
<dt><b>-u <i>urg</i></b></dt> 
<dd>Urgent pointer in integer value between 0 to 65535. If URG control bit is set, e.g. character <b>u</b> is supplied to the <b>-f</b> flag, <i>urg</i> represents a pointer that points to the first data byte following the urgent data.</dd> 
<dt>Options for <b>udp</b> (RFC 768):</dt> 
 
<dt><b>-s <i>sport</i> or <i>op</i>,<i>np</i></b></dt> 
<dd>Source port number in integer value between 0 to 65535. If <i>op</i> and <i>np</i> are specified, any instances of <i>op</i> in the source port field will be replaced with <i>np</i>. You can also use the string 'rand' for a random port number.</dd>
<dd>Example: <b>-s</b> 2000, <b>-s</b> rand, or <b>-s</b> 1000,rand</dd></dl>
<dl> 
<dt><b>-d <i>dport</i> or <i>op</i>,<i>np</i></b></dt> 
<dd>Destination port number in integer value between 0 to 65535. If <i>op</i> and <i>np</i> are specified, any instances of <i>op</i> in the destination port field will be replaced with <i>np</i>. You can also use the string 'rand' for a random port number.</dd>
<dd>Example: <b>-d</b> 2000, <b>-d</b> rand, or <b>-d</b> 1000,rand</dd></dl> <h2>SEE ALSO</h2>
<p>bittwist(1), <a href="/docs/linux/man/3-pcap/">pcap</a>(3), tcpdump(1)</p> <h2>BUGS</h2>
<p>File your bug report and send to:</p>
<dl> 
 
<dd>Addy Yeow &lt;ayeowch@gmail.com&gt;</dd>
</dl>
<p>Make sure you are using the latest stable version before submitting your bug report.</p>
<p>When running <i>bittwiste</i> with both the <b>-N</b> and <b>-G</b> flags, large inter-packet gap may result in the packet timestamp beyond Unix epoch 2147483647 (2038-01-19 03:14:07 UTC) to overflow. This is due to the use of signed 32-bit integer to store timestamp in <i><a href="/docs/linux/man/3-pcap/">pcap</a></i>(3) header. Simply changing the data type, e.g. using unsigned 64-bit integer, would break the compatibility of the output trace file with existing systems.</p>
<p>The workaround built into <i>bittwiste</i> is to use Unix epoch 946684800 (2020-01-01 00:00:00 UTC) as the starting reference timestamp when <b>-G</b> flag is specified. This translates to a maximum timespan of 38 years or 559165 packets in the output trace file when using the maximum inter-packet gap, i.e. <b>-G</b> 2147483647.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 - 2024 Addy Yeow &lt;ayeowch@gmail.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p> <h2>AUTHORS</h2>
<p>Original author and current maintainer:</p>
<dl> 
 
<dd>Addy Yeow</dd>
</dl>
<p>The current version is available from https://bittwist.sourceforge.io</p>
