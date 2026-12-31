---
title: "shorewall6-tcpri(5)"
name: "shorewall6-tcpri"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-tcpri/"
description: "tcpri – Shorewall file"
---

<p>tcpri – Shorewall file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/tcpri</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to specify the priority of traffic for simple traffic shaping (TC_ENABLED=Simple in <b>shorewall.conf</b>[1](5)). Beginning with Shorewall 5.2.7, the file allows ?FORMAT 2 which inserts a SPORT column immediately to the right of the DPORT column.</p>
<p>The priority band of each packet is determined by the <b>last</b> entry that the packet matches. If a packet doesn't match any entry in this file, then its priority will be determined by its TOS field. The default mapping is as follows but can be changed by setting the TC_PRIOMAP option in <b>shorewall.conf</b>[1](5).</p>
 <pre>TOS     Bits  Means                    Linux Priority    BAND
------------------------------------------------------------
0x0     0     Normal Service           0 Best Effort     2
0x2     1     Minimize Monetary Cost   1 Filler          3
0x4     2     Maximize Reliability     0 Best Effort     2
0x6     3     mmc+mr                   0 Best Effort     2
0x8     4     Maximize Throughput      2 Bulk            3
0xa     5     mmc+mt                   2 Bulk            3
0xc     6     mr+mt                    2 Bulk            3
0xe     7     mmc+mr+mt                2 Bulk            3
0x10    8     Minimize Delay           6 Interactive     1
0x12    9     mmc+md                   6 Interactive     1
0x14    10    mr+md                    6 Interactive     1
0x16    11    mmc+mr+md                6 Interactive     1
0x18    12    mt+md                    4 Int. Bulk       2
0x1a    13    mmc+mt+md                4 Int. Bulk       2
0x1c    14    mr+mt+md                 4 Int. Bulk       2
0x1e    15    mmc+mr+mt+md             4 Int. Bulk       2</pre> <p>The columns in the file are as follows.</p>
<p><b>BAND</b> - {<b>1</b>|<b>2</b>|<b>3</b>}</p>
<p>Classifies matching traffic as High Priority (1), Medium Priority (2) or Low Priority (3). For those interfaces listed in <b>shorewall-tcinterfaces</b>[2](5), Priority 2 traffic will be deferred so long and there is Priority 1 traffic queued and Priority 3 traffic will be deferred so long as there is Priority 1 or Priority 2 traffic to send.</p>
<p><b>PROTO</b> - <i>protocol</i>[,...]</p>
<p>Optional. The name or number of an IPv4 <i>protocol</i>.</p><p>Beginning with Shorewall 4.5.12, this column can accept a comma-separated list of protocols.</p> <p>DPORT - <i>port</i> [,...]</p>
<p>This column was named PORT prior to Shorewall 5.2.7. Both 'port' and 'dport' may be used in the <b>alternate input format</b>[3].</p><p>Optional. May only be given if the the PROTO is TCP (6), UDP (17), DCCP (33), SCTP (132) or UDPLITE (136). A list of one or more port numbers or service names from /etc/services. Port ranges of the form <i>lowport</i>:<i>highport</i> may also be included. In format 1, packets whose source or destination port matches the specified <i>port</i>(s) are assigned to the band given in the BAND column.</p> <p>SPORT - <i>port</i> [,...]</p>
<p>Only present in file format 2. Optional. May only be given if the the PROTO is TCP (6), UDP (17), DCCP (33), SCTP (132) or UDPLITE (136). A list of one or more port numbers or service names from /etc/services. Port ranges of the form <i>lowport</i>:<i>highport</i> may also be included.</p>
<p>ADDRESS - [<i>address</i>]</p>
<p>Optional. The IP or MAC address that the traffic originated from. MAC addresses must be given in Shorewall format. If this column contains an address, then the PROTO, PORT(S) and INTERFACE column must be empty (&quot;-&quot;).</p>
<p>INTERFACE - [<i>interface</i>]</p>
<p>Optional. The logical name of an <i>interface</i> that traffic arrives from. If given, the PROTO, PORT(S) and ADDRESS columns must be empty (&quot;-&quot;).</p>
<p><br/>
<b>Note</b>
<br/>
INTERFACE classification of packets occurs before classification by PROTO/PORT(S)/ADDRESS. So it is highly recommended to place entries that specify INTERFACE at the top of the file so that the rule about <i>last entry matches</i> is preserved.</p> <p><b>HELPER</b> - [<i>helper</i>]</p>
<p>Optional. Names a Netfilter protocol helper module such as ftp, sip, amanda, etc. A packet will match if it was accepted by the named helper module. You can also append &quot;-&quot; and a port number to the helper module name (e.g., ftp-21) to specify the port number that the original connection was made on.</p> <h2>FILES</h2>
<p>/etc/shorewall/tcpri</p>
<p>/etc/shorewall6/tcpri</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[3]</p>
<p>prio(8), <a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-tcinterfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-tcinterfaces.html</p>
<dl> 
<dt> 3.</dt> 
<dd>alternate input format</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
