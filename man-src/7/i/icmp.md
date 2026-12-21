---
title: "icmp(7)"
name: "icmp"
section: "7"
letter: "i"
url: "/docs/linux/man/7-icmp/"
description: "icmp – Linux IPv4 ICMP kernel module."
---

<p>icmp – Linux IPv4 ICMP kernel module.</p> <h2>DESCRIPTION</h2>
<p>This kernel protocol module implements the Internet Control Message Protocol defined in RFC 792. It is used to signal error conditions and for diagnosis. The user doesn't interact directly with this module; instead it communicates with the other protocols in the kernel and these pass the ICMP errors to the application layers. The kernel ICMP module also answers ICMP requests.</p>
<p>A user protocol may receive ICMP packets for all local sockets by opening a raw socket with the protocol <b>IPPROTO_ICMP</b>. See <b><a href="/docs/linux/man/7-raw/">raw</a></b>(7) for more information. The types of ICMP packets passed to the socket can be filtered using the <b>ICMP_FILTER</b> socket option. ICMP packets are always processed by the kernel too, even when passed to a user socket.</p>
<p>Linux limits the rate of ICMP error packets to each destination. <b>ICMP_REDIRECT</b> and <b>ICMP_DEST_UNREACH</b> are also limited by the destination route of the incoming packets.</p> <h3>/proc interfaces</h3>
<p>ICMP supports a set of <i>/proc</i> interfaces to configure some global IP parameters. The parameters can be accessed by reading or writing files in the directory <i>/proc/sys/net/ipv4/</i>. Most of these parameters are rate limitations for specific ICMP types. Linux 2.2 uses a token bucket filter to limit ICMPs. The value is the timeout in jiffies until the token bucket filter is cleared after a burst. A jiffy is a system dependent unit, usually 10ms on i386 and about 1ms on alpha and ia64.</p>
<dl> 
<dt><i>icmp_destunreach_rate</i> (Linux 2.2 to Linux 2.4.9)</dt> 
<dd>Maximum rate to send ICMP Destination Unreachable packets. This limits the rate at which packets are sent to any individual route or destination. The limit does not affect sending of <b>ICMP_FRAG_NEEDED</b> packets needed for path MTU discovery.</dd> 
<dt><i>icmp_echo_ignore_all</i> (since Linux 2.2)</dt> 
<dd>If this value is nonzero, Linux will ignore all <b>ICMP_ECHO</b> requests.</dd> 
<dt><i>icmp_echo_ignore_broadcasts</i> (since Linux 2.2)</dt> 
<dd>If this value is nonzero, Linux will ignore all <b>ICMP_ECHO</b> packets sent to broadcast addresses.</dd> 
<dt><i>icmp_echoreply_rate</i> (Linux 2.2 to Linux 2.4.9)</dt> 
<dd>Maximum rate for sending <b>ICMP_ECHOREPLY</b> packets in response to <b>ICMP_ECHOREQUEST</b> packets.</dd> 
<dt><i>icmp_errors_use_inbound_ifaddr</i> (Boolean; default: disabled; since Linux 2.6.12)</dt> 
<dd>If disabled, ICMP error messages are sent with the primary address of the exiting interface.</dd>
<dd>If enabled, the message will be sent with the primary address of the interface that received the packet that caused the ICMP error. This is the behavior that many network administrators will expect from a router. And it can make debugging complicated network layouts much easier.</dd> 
 
<dd>Note that if no primary address exists for the interface selected, then the primary address of the first non-loopback interface that has one will be used regardless of this setting.</dd></dl>
<dl> 
<dt><i>icmp_ignore_bogus_error_responses</i> (Boolean; default: disabled; since Linux 2.2)</dt> 
<dd>Some routers violate RFC1122 by sending bogus responses to broadcast frames. Such violations are normally logged via a kernel warning. If this parameter is enabled, the kernel will not give such warnings, which will avoid log file clutter.</dd> 
<dt><i>icmp_paramprob_rate</i> (Linux 2.2 to Linux 2.4.9)</dt> 
<dd>Maximum rate for sending <b>ICMP_PARAMETERPROB</b> packets. These packets are sent when a packet arrives with an invalid IP header.</dd> 
<dt><i>icmp_ratelimit</i> (integer; default: 1000; since Linux 2.4.10)</dt> 
<dd>Limit the maximum rates for sending ICMP packets whose type matches <i>icmp_ratemask</i> (see below) to specific targets. 0 to disable any limiting, otherwise the minimum space between responses in milliseconds.</dd> 
<dt><i>icmp_ratemask</i> (integer; default: see below; since Linux 2.4.10)</dt> 
<dd>Mask made of ICMP types for which rates are being limited.</dd>
<dd>Significant bits: IHGFEDCBA9876543210 <br/> Default mask: 0000001100000011000 (0x1818)</dd> 
 
<dd>Bit definitions (see the Linux kernel source file <i>include/linux/icmp.h</i>):</dd></dl> <table> <tr> <td>0 Echo Reply</td> </tr> <tr> <td>3 Destination Unreachable *</td> </tr> <tr> <td>4 Source Quench *</td> </tr> <tr> <td>5 Redirect</td> </tr> <tr> <td>8 Echo Request</td> </tr> <tr> <td>B Time Exceeded *</td> </tr> <tr> <td>C Parameter Problem *</td> </tr> <tr> <td>D Timestamp Request</td> </tr> <tr> <td>E Timestamp Reply</td> </tr> <tr> <td>F Info Request</td> </tr> <tr> <td>G Info Reply</td> </tr> <tr> <td>H Address Mask Request</td> </tr> <tr> <td>I Address Mask Reply</td> </tr>
</table> <p>The bits marked with an asterisk are rate limited by default (see the default mask above).</p>
<dl> 
<dt><i>icmp_timeexceed_rate</i> (Linux 2.2 to Linux 2.4.9)</dt> 
<dd>Maximum rate for sending <b>ICMP_TIME_EXCEEDED</b> packets. These packets are sent to prevent loops when a packet has crossed too many hops.</dd> 
<dt><i>ping_group_range</i> (two integers; default: see below; since Linux 2.6.39)</dt> 
<dd>Range of the group IDs (minimum and maximum group IDs, inclusive) that are allowed to create ICMP Echo sockets. The default is &quot;1 0&quot;, which means no group is allowed to create ICMP Echo sockets.</dd>
</dl> <h2>VERSIONS</h2>
<p>Support for the <b>ICMP_ADDRESS</b> request was removed in Linux 2.2.</p>
<p>Support for <b>ICMP_SOURCE_QUENCH</b> was removed in Linux 2.2.</p> <h2>NOTES</h2>
<p>As many other implementations don't support <b>IPPROTO_ICMP</b> raw sockets, this feature should not be relied on in portable programs.</p>
<p><b>ICMP_REDIRECT</b> packets are not sent when Linux is not acting as a router. They are also accepted only from the old gateway defined in the routing table and the redirect routes are expired after some time.</p>
<p>The 64-bit timestamp returned by <b>ICMP_TIMESTAMP</b> is in milliseconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC).</p>
<p>Linux ICMP internally uses a raw socket to send ICMPs. This raw socket may appear in <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8) output with a zero inode.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/8-rdisc/">rdisc</a></b>(8)</p>
<p>RFC 792 for a description of the ICMP protocol.</p>
