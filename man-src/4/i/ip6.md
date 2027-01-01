---
title: "ip6(4)"
name: "ip6"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ip6/"
description: "ip6 – Internet Protocol version 6 (IPv6) network layer"
---

<p><code>ip6</code> – Internet Protocol version 6 (IPv6) network layer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
int
socket(AF_INET6, SOCK_RAW, proto);</code></pre><h2>DESCRIPTION</h2>
<p>The IPv6 network layer is used by the IPv6 protocol family for transporting data. IPv6 packets contain an IPv6 header that is not provided as part of the payload contents when passed to an application. IPv6 header options affect the behavior of this protocol and may be used by high-level protocols (such as the tcp(4) and udp(4) protocols) as well as directly by “raw sockets”, which process IPv6 messages at a lower-level and may be useful for developing new protocols and special-purpose applications.</p> <h3>Header</h3>
<p>All IPv6 packets begin with an IPv6 header. When data received by the kernel are passed to the application, this header is not included in buffer, even when raw sockets are being used. Likewise, when data are sent to the kernel for transmit from the application, the buffer is not examined for an IPv6 header: the kernel always constructs the header. To directly access IPv6 headers from received packets and specify them as part of the buffer passed to the kernel, link-level access (bpf(4), for example) must instead be utilized.</p>
<p>The header has the following definition:</p> <pre>struct ip6_hdr {
     union {
          struct ip6_hdrctl {
               uint32_t ip6_un1_flow;	/* 20 bits of flow ID */
               uint16_t ip6_un1_plen;	/* payload length */
               uint8_t  ip6_un1_nxt;	/* next header */
               uint8_t  ip6_un1_hlim;	/* hop limit */
          } ip6_un1;
          uint8_t ip6_un2_vfc;	/* version and class */
     } ip6_ctlun;
     struct in6_addr ip6_src;	/* source address */
     struct in6_addr ip6_dst;	/* destination address */
} __packed;

#define ip6_vfc		ip6_ctlun.ip6_un2_vfc
#define ip6_flow	ip6_ctlun.ip6_un1.ip6_un1_flow
#define ip6_plen	ip6_ctlun.ip6_un1.ip6_un1_plen
#define ip6_nxt		ip6_ctlun.ip6_un1.ip6_un1_nxt
#define ip6_hlim	ip6_ctlun.ip6_un1.ip6_un1_hlim
#define ip6_hops	ip6_ctlun.ip6_un1.ip6_un1_hlim</pre> <p>All fields are in network-byte order. Any options specified (see Options below) must also be specified in network-byte order.</p>
<p><var>ip6_flow</var> specifies the flow ID. <var>ip6_plen</var> specifies the payload length. <var>ip6_nxt</var> specifies the type of the next header. <var>ip6_hlim</var> specifies the hop limit.</p>
<p>The top 4 bits of <var>ip6_vfc</var> specify the class and the bottom 4 bits specify the version.</p>
<p><var>ip6_src</var> and <var>ip6_dst</var> specify the source and destination addresses.</p>
<p>The IPv6 header may be followed by any number of extension headers that start with the following generic definition:</p> <pre>struct ip6_ext {
     uint8_t ip6e_nxt;
     uint8_t ip6e_len;
} __packed;</pre> <h3>Options</h3>
<p>IPv6 allows header options on packets to manipulate the behavior of the protocol. These options and other control requests are accessed with the <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) and <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) system calls at level <code>IPPROTO_IPV6</code> and by using ancillary data in <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) and <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2). They can be used to access most of the fields in the IPv6 header and extension headers.</p>
<p>The following socket options are supported:</p>
<dl> 
<dt><code>IPV6_UNICAST_HOPS</code> <var>int *</var></dt> 
<dd>Get or set the default hop limit header field for outgoing unicast datagrams sent on this socket.</dd> 
<dt><code>IPV6_MULTICAST_IF</code> <var>u_int *</var></dt> 
<dd>Get or set the interface from which multicast packets will be sent. For hosts with multiple interfaces, each multicast transmission is sent from the primary network interface. The interface is specified as its index as provided by <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3). A value of zero specifies the default interface.</dd> 
<dt><code>IPV6_MULTICAST_HOPS</code> <var>int *</var></dt> 
<dd>Get or set the default hop limit header field for outgoing multicast datagrams sent on this socket. This option controls the scope of multicast datagram transmissions. <p>Datagrams with a hop limit of 1 are not forwarded beyond the local network. Multicast datagrams with a hop limit of zero will not be transmitted on any network but may be delivered locally if the sending host belongs to the destination group and if multicast loopback (see below) has not been disabled on the sending socket. Multicast datagrams with a hop limit greater than 1 may be forwarded to the other networks if a multicast router (such as mrouted(8) (ports/net/mrouted)) is attached to the local network.</p> </dd> 
<dt><code>IPV6_MULTICAST_LOOP</code> <var>u_int *</var></dt> 
<dd>Get or set the status of whether multicast datagrams will be looped back for local delivery when a multicast datagram is sent to a group to which the sending host belongs. <p>This option improves performance for applications that may have no more than one instance on a single host (such as a router daemon) by eliminating the overhead of receiving their own transmissions. It should generally not be used by applications for which there may be more than one instance on a single host (such as a conferencing program) or for which the sender does not belong to the destination group (such as a time-querying program).</p> <p>A multicast datagram sent with an initial hop limit greater than 1 may be delivered to the sending host on a different interface from that on which it was sent if the host belongs to the destination group on that other interface. The multicast loopback control option has no effect on such delivery.</p> </dd> 
<dt><code>IPV6_JOIN_GROUP</code> <var>struct ipv6_mreq *</var></dt> 
<dd>Join a multicast group. A host must become a member of a multicast group before it can receive datagrams sent to the group. <pre>struct ipv6_mreq {
	struct in6_addr	ipv6mr_multiaddr;
	unsigned int	ipv6mr_interface;
};</pre> <p><var>ipv6mr_interface</var> may be set to zeroes to choose the default multicast interface or to the index of a particular multicast-capable interface if the host is multihomed. Membership is associated with a single interface; programs running on multihomed hosts may need to join the same group on more than one interface.</p> <p>If the multicast address is unspecified (i.e., all zeroes), messages from all multicast addresses will be accepted by this group. Note that setting to this value requires superuser privileges.</p> </dd> 
<dt><code>IPV6_LEAVE_GROUP</code> <var>struct ipv6_mreq *</var></dt> 
<dd>Drop membership from the associated multicast group. Memberships are automatically dropped when the socket is closed or when the process exits.</dd> 
<dt><code>IPV6_PORTRANGE</code> <var>int *</var></dt> 
<dd>Get or set the allocation policy of ephemeral ports for when the kernel automatically binds a local address to this socket. The following values are available:  <dl> 
<dt><code>IPV6_PORTRANGE_DEFAULT</code></dt> 
<dd>Use the regular range of non-reserved ports (varies, see ip(4)).</dd> 
<dt><code>IPV6_PORTRANGE_HIGH</code></dt> 
<dd>Use a high range (varies, see ip(4)).</dd> 
<dt><code>IPV6_PORTRANGE_LOW</code></dt> 
<dd>Use a low, reserved range (600-1023, see ip(4)).</dd> </dl> </dd> 
<dt><code>IPV6_PKTINFO</code> <var>int *</var></dt> 
<dd>Get or set whether additional information about subsequent packets will be provided as ancillary data along with the payload in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls. The information is stored in the following structure in the ancillary data returned: <pre>struct in6_pktinfo {
	struct in6_addr ipi6_addr;    /* src/dst IPv6 address */
	unsigned int    ipi6_ifindex; /* send/recv if index */
};</pre> </dd> 
<dt><code>IPV6_HOPLIMIT</code> <var>int *</var></dt> 
<dd>Get or set whether the hop limit header field from subsequent packets will be provided as ancillary data along with the payload in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls. The value is stored as an <var>int</var> in the ancillary data returned.</dd> 
<dt><code>IPV6_HOPOPTS</code> <var>int *</var></dt> 
<dd>Get or set whether the hop-by-hop options from subsequent packets will be provided as ancillary data along with the payload in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls. The option is stored in the following structure in the ancillary data returned: <pre>struct ip6_hbh {
	uint8_t ip6h_nxt;	/* next header */
	uint8_t ip6h_len;	/* length in units of 8 octets */
/* followed by options */
} __packed;</pre> <p>The <code>inet6_option_space</code>() routine and family of routines may be used to manipulate this data.</p> <p>This option requires superuser privileges.</p> </dd> 
<dt><code>IPV6_DSTOPTS</code> <var>int *</var></dt> 
<dd>Get or set whether the destination options from subsequent packets will be provided as ancillary data along with the payload in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls. The option is stored in the following structure in the ancillary data returned: <pre>struct ip6_dest {
	uint8_t ip6d_nxt;	/* next header */
	uint8_t ip6d_len;	/* length in units of 8 octets */
/* followed by options */
} __packed;</pre> <p>The <code>inet6_option_space</code>() routine and family of routines may be used to manipulate this data.</p> <p>This option requires superuser privileges.</p> </dd> 
<dt><code>IPV6_TCLASS</code> <var>int *</var></dt> 
<dd>Get or set the value of the traffic class field used for outgoing datagrams on this socket. The value must be between -1 and 255. A value of -1 resets to the default value.</dd> 
<dt><code>IPV6_RECVTCLASS</code> <var>int *</var></dt> 
<dd>Get or set the status of whether the traffic class header field will be provided as ancillary data along with the payload in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls. The header field is stored as a single value of type <var>int</var>.</dd> 
<dt><code>IPV6_RTHDR</code> <var>int *</var></dt> 
<dd>Get or set whether the routing header from subsequent packets will be provided as ancillary data along with the payload in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls. The header is stored in the following structure in the ancillary data returned: <pre>struct ip6_rthdr {
	uint8_t ip6r_nxt;	/* next header */
	uint8_t ip6r_len;	/* length in units of 8 octets */
	uint8_t ip6r_type;	/* routing type */
	uint8_t ip6r_segleft;	/* segments left */
/* followed by routing-type-specific data */
} __packed;</pre> <p>The <code>inet6_option_space</code>() routine and family of routines may be used to manipulate this data.</p> <p>This option requires superuser privileges.</p> </dd> 
<dt><code>IPV6_PKTOPTIONS</code> <var>struct cmsghdr *</var></dt> 
<dd>Get or set all header options and extension headers at one time on the last packet sent or received on the socket. All options must fit within the size of an mbuf (see mbuf(9)). Options are specified as a series of <var>cmsghdr</var> structures followed by corresponding values. <var>cmsg_level</var> is set to <code>IPPROTO_IPV6</code>, <var>cmsg_type</var> to one of the other values in this list, and trailing data to the option value. When setting options, if the length <var>optlen</var> to <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) is zero, all header options will be reset to their default values. Otherwise, the length should specify the size the series of control messages consumes. <p>Instead of using <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) to specify option values, the ancillary data used in these calls that correspond to the desired header options may be directly specified as the control message in the series of control messages provided as the argument to <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2).</p> </dd> 
<dt><code>IPV6_CHECKSUM</code> <var>int *</var></dt> 
<dd>Get or set the byte offset into a packet where the 16-bit checksum is located. When set, this byte offset is where incoming packets will be expected to have checksums of their data stored and where outgoing packets will have checksums of their data computed and stored by the kernel. A value of -1 specifies that no checksums will be checked on incoming packets and that no checksums will be computed or stored on outgoing packets. The offset of the checksum for ICMPv6 sockets cannot be relocated or turned off.</dd> 
<dt><code>IPV6_V6ONLY</code> <var>int *</var></dt> 
<dd>Get or set whether only IPv6 connections can be made to this socket. For wildcard sockets, this can restrict connections to IPv6 only.</dd> 
<dt><code>IPV6_USE_MIN_MTU</code> <var>int *</var></dt> 
<dd>Get or set whether the minimal IPv6 maximum transmission unit (MTU) size will be used to avoid fragmentation from occurring for subsequent outgoing datagrams.</dd> 
<dt><code>IPV6_AUTH_LEVEL</code> <var>int *</var></dt> 
<dd>Get or set the ipsec(4) authentication level.</dd> 
<dt><code>IPV6_ESP_TRANS_LEVEL</code> <var>int *</var></dt> 
<dd>Get or set the ESP transport level.</dd> 
<dt><code>IPV6_ESP_NETWORK_LEVEL</code> <var>int *</var></dt> 
<dd>Get or set the ESP encapsulation level.</dd> 
<dt><code>IPV6_IPCOMP_LEVEL</code> <var>int *</var></dt> 
<dd>Get or set the ipcomp(4) level.</dd>
</dl>
<p>The <code>IPV6_PKTINFO</code>, <code>IPV6_HOPLIMIT</code>, <code>IPV6_HOPOPTS</code>, <code>IPV6_DSTOPTS</code>, and <code>IPV6_RTHDR</code> options will return ancillary data along with payload contents in subsequent <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) calls with <var>cmsg_level</var> set to <code>IPPROTO_IPV6</code> and <var>cmsg_type</var> set to respective option name value (e.g., <code>IPV6_HOPTLIMIT</code>). These options may also be used directly as ancillary <var>cmsg_type</var> values in <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) to set options on the packet being transmitted by the call. The <var>cmsg_level</var> value must be <code>IPPROTO_IPV6</code>. For these options, the ancillary data object value format is the same as the value returned as explained for each when received with <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2).</p>
<p>Note that using <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2) to specify options on particular packets works only on UDP and raw sockets. To manipulate header options for packets on TCP sockets, only the socket options may be used.</p>
<p>In some cases, there are multiple APIs defined for manipulating an IPv6 header field. A good example is the outgoing interface for multicast datagrams, which can be set by the <code>IPV6_MULTICAST_IF</code> socket option, through the <code>IPV6_PKTINFO</code> option, and through the <var>sin6_scope_id</var> field of the socket address passed to the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) system call.</p>
<p>Resolving these conflicts is implementation dependent. This implementation determines the value in the following way: options specified by using ancillary data (i.e., <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2)) are considered first, options specified by using <code>IPV6_PKTOPTIONS</code> to set “sticky” options are considered second, options specified by using the individual, basic, and direct socket options (e.g., <code>IPV6_UNICAST_HOPS</code>) are considered third, and options specified in the socket address supplied to <a href="/docs/linux/man/2-sendto/">sendto</a>(2) are the last choice.</p> <h3>Multicasting</h3>
<p>IPv6 multicasting is supported only on <code>AF_INET6</code> sockets of type <code>SOCK_DGRAM</code> and <code>SOCK_RAW</code>, and only on networks where the interface driver supports multicasting. Socket options (see above) that manipulate membership of multicast groups and other multicast options include <code>IPV6_MULTICAST_IF</code>, <code>IPV6_MULTICAST_HOPS</code>, <code>IPV6_MULTICAST_LOOP</code>, <code>IPV6_LEAVE_GROUP</code>, and <code>IPV6_JOIN_GROUP</code>.</p> <h3>Raw Sockets</h3>
<p>Raw IPv6 sockets are connectionless and are normally used with the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) and <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) calls, although the <a href="/docs/linux/man/2-connect/">connect</a>(2) call may be used to fix the destination address for future outgoing packets so that <a href="/docs/linux/man/2-send/">send</a>(2) may instead be used and the <a href="/docs/linux/man/2-bind/">bind</a>(2) call may be used to fix the source address for future outgoing packets instead of having the kernel choose a source address.</p>
<p>By using <a href="/docs/linux/man/2-connect/">connect</a>(2) or <a href="/docs/linux/man/2-bind/">bind</a>(2), raw socket input is constrained to only packets with their source address matching the socket destination address if <a href="/docs/linux/man/2-connect/">connect</a>(2) was used and to packets with their destination address matching the socket source address if <a href="/docs/linux/man/2-bind/">bind</a>(2) was used.</p>
<p>If the <var>proto</var> argument to <a href="/docs/linux/man/2-socket/">socket</a>(2) is zero, the default protocol (<code>IPPROTO_RAW</code>) is used for outgoing packets. For incoming packets, protocols recognized by kernel are <b>not</b> passed to the application socket (e.g., tcp(4) and udp(4)) except for some ICMPv6 messages. The ICMPv6 messages not passed to raw sockets include echo, timestamp, and address mask requests. If <var>proto</var> is non-zero, only packets with this protocol will be passed to the socket.</p>
<p>IPv6 fragments are also not passed to application sockets until they have been reassembled. If reception of all packets is desired, link-level access (such as bpf(4)) must be used instead.</p>
<p>Outgoing packets automatically have an IPv6 header prepended to them (based on the destination address and the protocol number the socket was created with). Incoming packets are received by an application without the IPv6 header or any extension headers.</p>
<p>Outgoing packets will be fragmented automatically by the kernel if they are too large. Incoming packets will be reassembled before being sent to the raw socket, so packet fragments or fragment headers will never be seen on a raw socket.</p> <h2>EXAMPLES</h2>
<p>The following determines the hop limit on the next packet received:</p> <pre>struct iovec iov[2];
u_char buf[BUFSIZ];
struct cmsghdr *cm;
struct msghdr m;
int optval;
bool found;
u_char data[2048];

/* Create socket. */

(void)memset(&amp;m, 0, sizeof(m));
(void)memset(&amp;iov, 0, sizeof(iov));

iov[0].iov_base = data;		/* buffer for packet payload */
iov[0].iov_len = sizeof(data);	/* expected packet length */

m.msg_name = &amp;from;		/* sockaddr_in6 of peer */
m.msg_namelen = sizeof(from);
m.msg_iov = iov;
m.msg_iovlen = 1;
m.msg_control = (caddr_t)buf;	/* buffer for control messages */
m.msg_controllen = sizeof(buf);

/*
 * Enable the hop limit value from received packets to be
 * returned along with the payload.
 */
optval = 1;
if (setsockopt(s, IPPROTO_IPV6, IPV6_HOPLIMIT, &amp;optval,
    sizeof(optval)) == -1)
	err(1, &quot;setsockopt&quot;);

found = false;
do {
	if (recvmsg(s, &amp;m, 0) == -1)
		err(1, &quot;recvmsg&quot;);
	for (cm = CMSG_FIRSTHDR(&amp;m); cm != NULL;
	     cm = CMSG_NXTHDR(&amp;m, cm)) {
		if (cm-&gt;cmsg_level == IPPROTO_IPV6 &amp;&amp;
		    cm-&gt;cmsg_type == IPV6_HOPLIMIT &amp;&amp;
		    cm-&gt;cmsg_len == CMSG_LEN(sizeof(int))) {
			found = true;
			(void)printf(&quot;hop limit: %d\n&quot;,
			    *(int *)CMSG_DATA(cm));
			break;
		}
	}
} while (!found);</pre> <h2>DIAGNOSTICS</h2>
<p>A socket operation may fail with one of the following errors returned:</p>
<dl> 
<dt>[<code>EISCONN</code>]</dt> 
<dd>when trying to establish a connection on a socket which already has one or when trying to send a datagram with the destination address specified and the socket is already connected.</dd> 
<dt>[<code>ENOTCONN</code>]</dt> 
<dd>when trying to send a datagram, but no destination address is specified, and the socket has not been connected.</dd> 
<dt>[<code>ENOBUFS</code>]</dt> 
<dd>when the system runs out of memory for an internal data structure.</dd> 
<dt>[<code>EADDRNOTAVAIL</code>]</dt> 
<dd>when an attempt is made to create a socket with a network address for which no network interface exists.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>when an attempt is made to create a raw IPv6 socket by a non-privileged process.</dd>
</dl>
<p>The following errors specific to IPv6 may occur when setting or getting header options:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An unknown socket option name was given.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An ancillary data object was improperly formed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2), <a href="/docs/linux/man/2-socket/">socket</a>(2), <a href="/docs/linux/man/3-cmsg_data/">CMSG_DATA</a>(3), <a href="/docs/linux/man/3-if_nametoindex/">if_nametoindex</a>(3), bpf(4), icmp6(4), inet6(4), ip(4), netintro(4), tcp(4), udp(4)</p>
<p><cite>W. Stevens and M. Thomas, Advanced Sockets API for IPv6, RFC 2292, February 1998.</cite></p>
<p><cite>S. Deering and R. Hinden, Internet Protocol, Version 6 (IPv6) Specification, RFC 2460, December 1998.</cite></p>
<p><cite>R. Gilligan, S. Thomson, J. Bound, and W. Stevens, Basic Socket Interface Extensions for IPv6, RFC 2553, March 1999.</cite></p>
<p><cite>W. Stevens, B. Fenner, and A. Rudoff, UNIX Network Programming, third edition.</cite></p> <h2>STANDARDS</h2>
<p>Most of the socket options are defined in RFC 2292 or RFC 2553. The <code>IPV6_V6ONLY</code> socket option is defined in RFC 3493 Section 5.3. The <code>IPV6_PORTRANGE</code> socket option and the conflict resolution rule are not defined in the RFCs and should be considered implementation dependent.</p>
