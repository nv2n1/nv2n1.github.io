---
title: "icmp6(4)"
name: "icmp6"
section: "4"
letter: "i"
url: "/docs/linux/man/4-icmp6/"
description: "icmp6 – Internet Control Message Protocol for IPv6"
---

<p><code>icmp6</code> – Internet Control Message Protocol for IPv6</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/icmp6.h&gt;
int
socket(AF_INET6, SOCK_RAW, IPPROTO_ICMPV6);</code></pre><h2>DESCRIPTION</h2>
<p>ICMPv6 is the error and control message protocol used by IPv6 and the IPv6 protocol family (see ip6(4) and inet6(4)). It may be accessed through a “raw socket” for network monitoring and diagnostic functions.</p>
<p>The <var>proto</var> parameter to the <a href="/docs/linux/man/2-socket/">socket</a>(2) call to create an ICMPv6 socket may be obtained from <a href="/docs/linux/man/3-getprotobyname/">getprotobyname</a>(3). ICMPv6 sockets are connectionless, and are normally used with the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) and <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) calls, though the <a href="/docs/linux/man/2-connect/">connect</a>(2) call may also be used to fix the destination for future packets (in which case <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-recv/">recv</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) or <a href="/docs/linux/man/2-send/">send</a>(2) system calls may be used).</p>
<p>Outgoing packets automatically have an IPv6 header prepended to them (based on the destination address). Incoming packets on the socket are received with the IPv6 header and any extension headers removed.</p> <h3>Types</h3>
<p>ICMPv6 messages are classified according to the type and code fields present in the ICMPv6 header. The abbreviations for the types and codes may be used in rules in pf.conf(5). The following types are defined:</p>
<table> <tr> <td><b>Num</b></td> <td><b>Abbrev.</b></td> <td><b>Description</b></td> </tr> <tr> <td>1</td> <td>unreach</td> <td>Destination unreachable</td> </tr> <tr> <td>2</td> <td>toobig</td> <td>Packet too big</td> </tr> <tr> <td>3</td> <td>timex</td> <td>Time exceeded</td> </tr> <tr> <td>4</td> <td>paramprob</td> <td>Invalid IPv6 header</td> </tr> <tr> <td>128</td> <td>echoreq</td> <td>Echo service request</td> </tr> <tr> <td>129</td> <td>echorep</td> <td>Echo service reply</td> </tr> <tr> <td>130</td> <td>groupqry</td> <td>Group membership query</td> </tr> <tr> <td>130</td> <td>listqry</td> <td>Multicast listener query</td> </tr> <tr> <td>131</td> <td>grouprep</td> <td>Group membership report</td> </tr> <tr> <td>131</td> <td>listenrep</td> <td>Multicast listener report</td> </tr> <tr> <td>132</td> <td>groupterm</td> <td>Group membership termination</td> </tr> <tr> <td>132</td> <td>listendone</td> <td>Multicast listener done</td> </tr> <tr> <td>133</td> <td>routersol</td> <td>Router solicitation</td> </tr> <tr> <td>134</td> <td>routeradv</td> <td>Router advertisement</td> </tr> <tr> <td>135</td> <td>neighbrsol</td> <td>Neighbor solicitation</td> </tr> <tr> <td>136</td> <td>neighbradv</td> <td>Neighbor advertisement</td> </tr> <tr> <td>137</td> <td>redir</td> <td>Shorter route exists</td> </tr> <tr> <td>138</td> <td>routrrenum</td> <td>Route renumbering</td> </tr> <tr> <td>139</td> <td>fqdnreq</td> <td>FQDN query</td> </tr> <tr> <td>139</td> <td>niqry</td> <td>Node information query</td> </tr> <tr> <td>139</td> <td>wrureq</td> <td>Who-are-you request</td> </tr> <tr> <td>140</td> <td>fqdnrep</td> <td>FQDN reply</td> </tr> <tr> <td>140</td> <td>nirep</td> <td>Node information reply</td> </tr> <tr> <td>140</td> <td>wrurep</td> <td>Who-are-you reply</td> </tr> <tr> <td>200</td> <td>mtraceresp</td> <td>mtrace response</td> </tr> <tr> <td>201</td> <td>mtrace</td> <td>mtrace messages</td> </tr>
</table>
<p>The following codes are defined:</p>
<table> <tr> <td><b>Num</b></td> <td><b>Abbrev.</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>0</td> <td>noroute-unr</td> <td>unreach</td> <td>No route to destination</td> </tr> <tr> <td>1</td> <td>admin-unr</td> <td>unreach</td> <td>Administratively prohibited</td> </tr> <tr> <td>2</td> <td>beyond-unr</td> <td>unreach</td> <td>Beyond scope of source address</td> </tr> <tr> <td>2</td> <td>notnbr-unr</td> <td>unreach</td> <td>Not a neighbor (obsolete)</td> </tr> <tr> <td>3</td> <td>addr-unr</td> <td>unreach</td> <td>Address unreachable</td> </tr> <tr> <td>4</td> <td>port-unr</td> <td>unreach</td> <td>Port unreachable</td> </tr> <tr> <td>0</td> <td>transit</td> <td>timex</td> <td>Time exceeded in transit</td> </tr> <tr> <td>1</td> <td>reassemb</td> <td>timex</td> <td>Time exceeded in reassembly</td> </tr> <tr> <td>0</td> <td>badhead</td> <td>paramprob</td> <td>Erroneous header field</td> </tr> <tr> <td>1</td> <td>nxthdr</td> <td>paramprob</td> <td>Unrecognized next header</td> </tr> <tr> <td>2</td> <td></td> <td>redir</td> <td>Unrecognized option</td> </tr> <tr> <td>0</td> <td>redironlink</td> <td>redir</td> <td>Redirection to on-link node</td> </tr> <tr> <td>1</td> <td>redirrouter</td> <td>redir</td> <td>Redirection to better router</td> </tr>
</table> <h3>Headers</h3>
<p>All ICMPv6 messages are prefixed with an ICMPv6 header. This header corresponds to the <var>icmp6_hdr</var> structure and has the following definition:</p> <pre>struct icmp6_hdr {
	uint8_t  icmp6_type;	/* type field */
	uint8_t  icmp6_code;	/* code field */
	uint16_t icmp6_cksum;	/* checksum field */
	union {
		uint32_t icmp6_un_data32[1]; /* type-specific */
		uint16_t icmp6_un_data16[2]; /* type-specific */
		uint8_t  icmp6_un_data8[4];  /* type-specific */
	} icmp6_dataun;
} __packed;

#define icmp6_data32	icmp6_dataun.icmp6_un_data32
#define icmp6_data16	icmp6_dataun.icmp6_un_data16
#define icmp6_data8	icmp6_dataun.icmp6_un_data8
#define icmp6_pptr	icmp6_data32[0]	/* parameter prob */
#define icmp6_mtu	icmp6_data32[0]	/* packet too big */
#define icmp6_id	icmp6_data16[0]	/* echo request/reply */
#define icmp6_seq	icmp6_data16[1]	/* echo request/reply */
#define icmp6_maxdelay	icmp6_data16[0]	/* mcast group membership*/</pre> <p><var>icmp6_type</var> describes the type of the message. Suitable values are defined in ⟨netinet/icmp6.h⟩. <var>icmp6_code</var> describes the sub-type of the message and depends on <var>icmp6_type</var>. <var>icmp6_cksum</var> contains the checksum for the message and is filled in by the kernel on outgoing messages. The other fields are used for type-specific purposes.</p> <h3>Filters</h3>
<p>Because of the extra functionality of ICMPv6 in comparison to ICMPv4, a larger number of messages may be potentially received on an ICMPv6 socket. Input filters may therefore be used to restrict input to a subset of the incoming ICMPv6 messages so only interesting messages are returned by the <a href="/docs/linux/man/2-recv/">recv</a>(2) family of calls to an application.</p>
<p>The <var>icmp6_filter</var> structure may be used to refine the input message set according to the ICMPv6 type. By default, all messages types are allowed on newly created raw ICMPv6 sockets. The following macros may be used to refine the input set:</p>
<dl> 
<dt><var>void</var> <code>ICMP6_FILTER_SETPASSALL</code>(<var>struct icmp6_filter *filterp</var>)</dt> 
<dd>Allow all incoming messages. <var>filterp</var> is modified to allow all message types.</dd> 
<dt><var>void</var> <code>ICMP6_FILTER_SETBLOCKALL</code>(<var>struct icmp6_filter *filterp</var>)</dt> 
<dd>Ignore all incoming messages. <var>filterp</var> is modified to ignore all message types.</dd> 
<dt><var>void</var> <code>ICMP6_FILTER_SETPASS</code>(<var>int type</var>, <var>struct icmp6_filter *filterp</var>)</dt> 
<dd>Allow ICMPv6 messages with the given <var>type</var>. <var>filterp</var> is modified to allow such messages.</dd> 
<dt><var>void</var> <code>ICMP6_FILTER_SETBLOCK&quot;</code>(<var>int type</var>, <var>struct icmp6_filter *filterp</var>)</dt> 
<dd>Ignore ICMPv6 messages with the given <var>type</var>. <var>filterp</var> is modified to ignore such messages.</dd> 
<dt><var>int</var> <code>ICMP6_FILTER_WILLPASS&quot;</code>(<var>int type</var>, <var>const struct icmp6_filter *filterp</var>)</dt> 
<dd>Determine if the given filter will allow an ICMPv6 message of the given type.</dd> 
<dt><var>int</var> <code>ICMP6_FILTER_WILLBLOCK&quot;</code>(<var>int type</var>, <var>const struct icmp6_filter *filterp</var>)</dt> 
<dd>Determine if the given filter will ignore an ICMPv6 message of the given type.</dd>
</dl>
<p>The <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) and <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) calls may be used to obtain and install the filter on ICMPv6 sockets at option level <code>IPPROTO_ICMPV6</code> and name <code>ICMP6_FILTER</code> with a pointer to the <var>icmp6_filter</var> structure as the option value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/3-getprotobyname/">getprotobyname</a>(3), inet6(4), ip6(4), netintro(4)</p>
<p><cite>W. Stevens and M. Thomas, Advanced Sockets API for IPv6, RFC 2292, February 1998.</cite></p>
<p><cite>A. Conta and S. Deering, Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification, RFC 2463, December 1998.</cite></p>
