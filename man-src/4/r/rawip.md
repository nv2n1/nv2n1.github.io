---
title: "rawip(4)"
name: "rawip"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rawip/"
description: "ip – Internet Protocol"
---

<p><code>ip</code> – Internet Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
int
socket(AF_INET, SOCK_RAW, proto);</code></pre><h2>DESCRIPTION</h2>
<p>IP is the transport layer protocol used by the Internet protocol family. Options may be set at the IP level when using higher-level protocols that are based on IP (such as TCP and UDP). It may also be accessed through a “raw socket” when developing new protocols, or special-purpose applications.</p>
<p>There are several IP-level <a href="/docs/linux/man/2-setsockopt/">setsockopt</a>(2) and <a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2) options. <code>IP_OPTIONS</code> may be used to provide IP options to be transmitted in the IP header of each outgoing packet or to examine the header options on incoming packets. IP options may be used with any socket type in the Internet family. The format of IP options to be sent is that specified by the IP protocol specification (RFC-791), with one exception: the list of addresses for Source Route options must include the first-hop gateway at the beginning of the list of gateways. The first-hop gateway address will be extracted from the option list and the size adjusted accordingly before use. To disable previously specified options, use a zero-length buffer:</p> <pre>setsockopt(s, IPPROTO_IP, IP_OPTIONS, NULL, 0);</pre> <p><code>IP_TOS</code> and <code>IP_TTL</code> may be used to set the type-of-service and time-to-live fields in the IP header for <code>SOCK_STREAM</code>, <code>SOCK_DGRAM</code>, and certain types of <code>SOCK_RAW</code> sockets. For example,</p> <pre>int tos = IPTOS_LOWDELAY;       /* see &lt;netinet/ip.h&gt; */
setsockopt(s, IPPROTO_IP, IP_TOS, &amp;tos, sizeof(tos));

int ttl = 60;                   /* max = 255 */
setsockopt(s, IPPROTO_IP, IP_TTL, &amp;ttl, sizeof(ttl));</pre> <p><code>IP_MINTTL</code> may be used to set the minimum acceptable TTL a packet must have when received on a socket. All packets with a lower TTL are silently dropped. This option is only really useful when set to 255, preventing packets from outside the directly connected networks reaching local listeners on sockets.</p>
<p><code>IP_DONTFRAG</code> may be used to set the Don't Fragment flag on IP packets. Currently this option is respected only on udp(4) and raw <code>ip</code> sockets, unless the <code>IP_HDRINCL</code> option has been set. On tcp(4) sockets, the Don't Fragment flag is controlled by the Path MTU Discovery option. Sending a packet larger than the MTU size of the egress interface, determined by the destination address, returns an <code>EMSGSIZE</code> error.</p>
<p>If the <code>IP_ORIGDSTADDR</code> option is enabled on a <code>SOCK_DGRAM</code> socket, the <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) call will return the destination IP address and destination port for a UDP datagram. The <var>msg_control</var> field in the <var>msghdr</var> structure points to a buffer that contains a <var>cmsghdr</var> structure followed by the sockaddr_in structure. The <var>cmsghdr</var> fields have the following values:</p> <pre>cmsg_len = CMSG_LEN(sizeof(struct sockaddr_in))
cmsg_level = IPPROTO_IP
cmsg_type = IP_ORIGDSTADDR</pre> <p>If the <code>IP_RECVDSTADDR</code> option is enabled on a <code>SOCK_DGRAM</code> socket, the <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) call will return the destination IP address for a UDP datagram. The <var>msg_control</var> field in the <var>msghdr</var> structure points to a buffer that contains a <var>cmsghdr</var> structure followed by the IP address. The <var>cmsghdr</var> fields have the following values:</p> <pre>cmsg_len = CMSG_LEN(sizeof(struct in_addr))
cmsg_level = IPPROTO_IP
cmsg_type = IP_RECVDSTADDR</pre> <p>The source address to be used for outgoing UDP datagrams on a socket can be specified as ancillary data with a type code of <code>IP_SENDSRCADDR</code>. The msg_control field in the msghdr structure should point to a buffer that contains a <var>cmsghdr</var> structure followed by the IP address. The cmsghdr fields should have the following values:</p> <pre>cmsg_len = CMSG_LEN(sizeof(struct in_addr))
cmsg_level = IPPROTO_IP
cmsg_type = IP_SENDSRCADDR</pre> <p>The socket should be either bound to <code>INADDR_ANY</code> and a local port, and the address supplied with <code>IP_SENDSRCADDR</code> should't be <code>INADDR_ANY</code>, or the socket should be bound to a local address and the address supplied with <code>IP_SENDSRCADDR</code> should be <code>INADDR_ANY</code>. In the latter case bound address is overridden via generic source address selection logic, which would choose IP address of interface closest to destination.</p>
<p>For convenience, <code>IP_SENDSRCADDR</code> is defined to have the same value as <code>IP_RECVDSTADDR</code>, so the <code>IP_RECVDSTADDR</code> control message from <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) can be used directly as a control message for <a href="/docs/linux/man/2-sendmsg/">sendmsg</a>(2).</p>
<p>If the <code>IP_ONESBCAST</code> option is enabled on a <code>SOCK_DGRAM</code> or a <code>SOCK_RAW</code> socket, the destination address of outgoing broadcast datagrams on that socket will be forced to the undirected broadcast address, <code>INADDR_BROADCAST</code>, before transmission. This is in contrast to the default behavior of the system, which is to transmit undirected broadcasts via the first network interface with the <code>IFF_BROADCAST</code> flag set.</p>
<p>This option allows applications to choose which interface is used to transmit an undirected broadcast datagram. For example, the following code would force an undirected broadcast to be transmitted via the interface configured with the broadcast address 192.168.2.255:</p> <pre>char msg[512];
struct sockaddr_in sin;
int onesbcast = 1;	/* 0 = disable (default), 1 = enable */

setsockopt(s, IPPROTO_IP, IP_ONESBCAST, &amp;onesbcast, sizeof(onesbcast));
sin.sin_addr.s_addr = inet_addr(&quot;192.168.2.255&quot;);
sin.sin_port = htons(1234);
sendto(s, msg, sizeof(msg), 0, &amp;sin, sizeof(sin));</pre> <p>It is the application's responsibility to set the <code>IP_TTL</code> option to an appropriate value in order to prevent broadcast storms. The application must have sufficient credentials to set the <code>SO_BROADCAST</code> socket level option, otherwise the <code>IP_ONESBCAST</code> option has no effect.</p>
<p>If the <code>IP_BINDANY</code> option is enabled on a <code>SOCK_STREAM</code>, <code>SOCK_DGRAM</code> or a <code>SOCK_RAW</code> socket, one can <a href="/docs/linux/man/2-bind/">bind</a>(2) to any address, even one not bound to any available network interface in the system. This functionality (in conjunction with special firewall rules) can be used for implementing a transparent proxy. The <code>PRIV_NETINET_BINDANY</code> privilege is needed to set this option.</p>
<p>If the <code>IP_RECVTTL</code> option is enabled on a <code>SOCK_DGRAM</code> socket, the <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) call will return the IP TTL (time to live) field for a UDP datagram. The msg_control field in the msghdr structure points to a buffer that contains a cmsghdr structure followed by the TTL. The cmsghdr fields have the following values:</p> <pre>cmsg_len = CMSG_LEN(sizeof(u_char))
cmsg_level = IPPROTO_IP
cmsg_type = IP_RECVTTL</pre> <p>If the <code>IP_RECVTOS</code> option is enabled on a <code>SOCK_DGRAM</code> socket, the <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) call will return the IP TOS (type of service) field for a UDP datagram. The msg_control field in the msghdr structure points to a buffer that contains a cmsghdr structure followed by the TOS. The cmsghdr fields have the following values:</p> <pre>cmsg_len = CMSG_LEN(sizeof(u_char))
cmsg_level = IPPROTO_IP
cmsg_type = IP_RECVTOS</pre> <p>If the <code>IP_RECVIF</code> option is enabled on a <code>SOCK_DGRAM</code> socket, the <a href="/docs/linux/man/2-recvmsg/">recvmsg</a>(2) call returns a <var>struct sockaddr_dl</var> corresponding to the interface on which the packet was received. The <var>msg_control</var> field in the <var>msghdr</var> structure points to a buffer that contains a <var>cmsghdr</var> structure followed by the <var>struct sockaddr_dl</var>. The <var>cmsghdr</var> fields have the following values:</p> <pre>cmsg_len = CMSG_LEN(sizeof(struct sockaddr_dl))
cmsg_level = IPPROTO_IP
cmsg_type = IP_RECVIF</pre> <p><code>IP_PORTRANGE</code> may be used to set the port range used for selecting a local port number on a socket with an unspecified (zero) port number. It has the following possible values:</p>
<dl> 
<dt><code>IP_PORTRANGE_DEFAULT</code></dt> 
<dd>use the default range of values, normally <code>IPPORT_HIFIRSTAUTO</code> through <code>IPPORT_HILASTAUTO</code>. This is adjustable through the sysctl setting: <var>net.inet.ip.portrange.first</var> and <var>net.inet.ip.portrange.last</var>.</dd> 
<dt><code>IP_PORTRANGE_HIGH</code></dt> 
<dd>use a high range of values, normally <code>IPPORT_HIFIRSTAUTO</code> and <code>IPPORT_HILASTAUTO</code>. This is adjustable through the sysctl setting: <var>net.inet.ip.portrange.hifirst</var> and <var>net.inet.ip.portrange.hilast</var>.</dd> 
<dt><code>IP_PORTRANGE_LOW</code></dt> 
<dd>use a low range of ports, which are normally restricted to privileged processes on UNIX systems. The range is normally from <code>IPPORT_RESERVED</code> - 1 down to <code>IPPORT_RESERVEDSTART</code> in descending order. This is adjustable through the sysctl setting: <var>net.inet.ip.portrange.lowfirst</var> and <var>net.inet.ip.portrange.lowlast</var>.</dd>
</dl>
<p>The range of privileged ports which only may be opened by root-owned processes may be modified by the <var>net.inet.ip.portrange.reservedlow</var> and <var>net.inet.ip.portrange.reservedhigh</var> sysctl settings. The values default to the traditional range, 0 through <code>IPPORT_RESERVED</code> - 1 (0 through 1023), respectively. Note that these settings do not affect and are not accounted for in the use or calculation of the other <var>net.inet.ip.portrange</var> values above. Changing these values departs from UNIX tradition and has security consequences that the administrator should carefully evaluate before modifying these settings.</p>
<p>Ports are allocated at random within the specified port range in order to increase the difficulty of random spoofing attacks. In scenarios such as benchmarking, this behavior may be undesirable. In these cases, <var>net.inet.ip.portrange.randomized</var> can be used to toggle randomization off. If more than <var>net.inet.ip.portrange.randomcps</var> ports have been allocated in the last second, then return to sequential port allocation. Return to random allocation only once the current port allocation rate drops below <var>net.inet.ip.portrange.randomcps</var> for at least <var>net.inet.ip.portrange.randomtime</var> seconds. The default values for <var>net.inet.ip.portrange.randomcps</var> and <var>net.inet.ip.portrange.randomtime</var> are 10 port allocations per second and 45 seconds correspondingly.</p> <h3>Multicast Options</h3>
<p>IP multicasting is supported only on <code>AF_INET</code> sockets of type <code>SOCK_DGRAM</code> and <code>SOCK_RAW</code>, and only on networks where the interface driver supports multicasting.</p>
<p>The <code>IP_MULTICAST_TTL</code> option changes the time-to-live (TTL) for outgoing multicast datagrams in order to control the scope of the multicasts:</p> <pre>u_char ttl;	/* range: 0 to 255, default = 1 */
setsockopt(s, IPPROTO_IP, IP_MULTICAST_TTL, &amp;ttl, sizeof(ttl));</pre> <p>Datagrams with a TTL of 1 are not forwarded beyond the local network. Multicast datagrams with a TTL of 0 will not be transmitted on any network, but may be delivered locally if the sending host belongs to the destination group and if multicast loopback has not been disabled on the sending socket (see below). Multicast datagrams with TTL greater than 1 may be forwarded to other networks if a multicast router is attached to the local network.</p>
<p>For hosts with multiple interfaces, where an interface has not been specified for a multicast group membership, each multicast transmission is sent from the primary network interface. The <code>IP_MULTICAST_IF</code> option overrides the default for subsequent transmissions from a given socket:</p> <pre>struct in_addr addr;
setsockopt(s, IPPROTO_IP, IP_MULTICAST_IF, &amp;addr, sizeof(addr));</pre> <p>where &quot;addr&quot; is the local IP address of the desired interface or <code>INADDR_ANY</code> to specify the default interface.</p>
<p>To specify an interface by index, an instance of <var>ip_mreqn</var> may be passed instead. The <var>imr_ifindex</var> member should be set to the index of the desired interface, or 0 to specify the default interface. The kernel differentiates between these two structures by their size.</p>
<p>The use of <var>IP_MULTICAST_IF</var> is <i>not recommended</i>, as multicast memberships are scoped to each individual interface. It is supported for legacy use only by applications, such as routing daemons, which expect to be able to transmit link-local IPv4 multicast datagrams (224.0.0.0/24) on multiple interfaces, without requesting an individual membership for each interface.</p>
<p>An interface's local IP address and multicast capability can be obtained via the <code>SIOCGIFCONF</code> and <code>SIOCGIFFLAGS</code> ioctls. Normal applications should not need to use this option.</p>
<p>If a multicast datagram is sent to a group to which the sending host itself belongs (on the outgoing interface), a copy of the datagram is, by default, looped back by the IP layer for local delivery. The <code>IP_MULTICAST_LOOP</code> option gives the sender explicit control over whether or not subsequent datagrams are looped back:</p> <pre>u_char loop;	/* 0 = disable, 1 = enable (default) */
setsockopt(s, IPPROTO_IP, IP_MULTICAST_LOOP, &amp;loop, sizeof(loop));</pre> <p>This option improves performance for applications that may have no more than one instance on a single host (such as a routing daemon), by eliminating the overhead of receiving their own transmissions. It should generally not be used by applications for which there may be more than one instance on a single host (such as a conferencing program) or for which the sender does not belong to the destination group (such as a time querying program).</p>
<p>The sysctl setting <var>net.inet.ip.mcast.loop</var> controls the default setting of the <code>IP_MULTICAST_LOOP</code> socket option for new sockets.</p>
<p>A multicast datagram sent with an initial TTL greater than 1 may be delivered to the sending host on a different interface from that on which it was sent, if the host belongs to the destination group on that other interface. The loopback control option has no effect on such delivery.</p>
<p>A host must become a member of a multicast group before it can receive datagrams sent to the group. To join a multicast group, use the <code>IP_ADD_MEMBERSHIP</code> option:</p> <pre>struct ip_mreqn mreqn;
setsockopt(s, IPPROTO_IP, IP_ADD_MEMBERSHIP, &amp;mreqn, sizeof(mreqn));</pre> <p>where <var>mreqn</var> is the following structure:</p> <pre>struct ip_mreqn {
    struct in_addr imr_multiaddr; /* IP multicast address of group */
    struct in_addr imr_interface; /* local IP address of interface */
    int            imr_ifindex;   /* interface index */
}</pre> <p><var>imr_ifindex</var> should be set to the index of a particular multicast-capable interface if the host is multihomed. If <var>imr_ifindex</var> is non-zero, value of <var>imr_interface</var> is ignored. Otherwise, if <var>imr_ifindex</var> is 0, kernel will use IP address from <var>imr_interface</var> to lookup the interface. Value of <var>imr_interface</var> may be set to <var>INADDR_ANY</var> to choose the default interface, although this is not recommended; this is considered to be the first interface corresponding to the default route. Otherwise, the first multicast-capable interface configured in the system will be used.</p>
<p>Legacy <var>struct ip_mreq</var>, that lacks <var>imr_ifindex</var> field is also supported by <code>IP_ADD_MEMBERSHIP</code> setsockopt. In this case kernel would behave as if <var>imr_ifindex</var> was set to zero: <var>imr_interface</var> will be used to lookup interface.</p>
<p>Prior to FreeBSD 7.0, if the <var>imr_interface</var> member is within the network range <code>0.0.0.0/8</code>, it is treated as an interface index in the system interface MIB, as per the RIP Version 2 MIB Extension (RFC-1724). In versions of FreeBSD since 7.0, this behavior is no longer supported. Developers should instead use the RFC 3678 multicast source filter APIs; in particular, <code>MCAST_JOIN_GROUP</code>.</p>
<p>Up to <code>IP_MAX_MEMBERSHIPS</code> memberships may be added on a single socket. Membership is associated with a single interface; programs running on multihomed hosts may need to join the same group on more than one interface.</p>
<p>To drop a membership, use:</p> <pre>struct ip_mreq mreq;
setsockopt(s, IPPROTO_IP, IP_DROP_MEMBERSHIP, &amp;mreq, sizeof(mreq));</pre> <p>where <var>mreq</var> contains the same values as used to add the membership. Memberships are dropped when the socket is closed or the process exits.</p>
<p>The IGMP protocol uses the primary IP address of the interface as its identifier for group membership. This is the first IP address configured on the interface. If this address is removed or changed, the results are undefined, as the IGMP membership state will then be inconsistent. If multiple IP aliases are configured on the same interface, they will be ignored.</p>
<p>This shortcoming was addressed in IPv6; MLDv2 requires that the unique link-local address for an interface is used to identify an MLDv2 listener.</p> <h3>Source-Specific Multicast Options</h3>
<p>Since FreeBSD 8.0, the use of Source-Specific Multicast (SSM) is supported. These extensions require an IGMPv3 multicast router in order to make best use of them. If a legacy multicast router is present on the link, FreeBSD will simply downgrade to the version of IGMP spoken by the router, and the benefits of source filtering on the upstream link will not be present, although the kernel will continue to squelch transmissions from blocked sources.</p>
<p>Each group membership on a socket now has a filter mode:</p>
<dl> 
<dt><code>MCAST_EXCLUDE</code></dt> 
<dd>Datagrams sent to this group are accepted, unless the source is in a list of blocked source addresses.</dd> 
<dt><code>MCAST_INCLUDE</code></dt> 
<dd>Datagrams sent to this group are accepted only if the source is in a list of accepted source addresses.</dd>
</dl>
<p>Groups joined using the legacy <code>IP_ADD_MEMBERSHIP</code> option are placed in exclusive-mode, and are able to request that certain sources are blocked or allowed. This is known as the <i>delta-based API</i>.</p>
<p>To block a multicast source on an existing group membership:</p> <pre>struct ip_mreq_source mreqs;
setsockopt(s, IPPROTO_IP, IP_BLOCK_SOURCE, &amp;mreqs, sizeof(mreqs));</pre> <p>where <var>mreqs</var> is the following structure:</p> <pre>struct ip_mreq_source {
    struct in_addr imr_multiaddr; /* IP multicast address of group */
    struct in_addr imr_sourceaddr; /* IP address of source */
    struct in_addr imr_interface; /* local IP address of interface */
}</pre><p><var>imr_sourceaddr</var> should be set to the address of the source to be blocked.</p><p>To unblock a multicast source on an existing group:</p> <pre>struct ip_mreq_source mreqs;
setsockopt(s, IPPROTO_IP, IP_UNBLOCK_SOURCE, &amp;mreqs, sizeof(mreqs));</pre> <p>The <code>IP_BLOCK_SOURCE</code> and <code>IP_UNBLOCK_SOURCE</code> options are <i>not permitted</i> for inclusive-mode group memberships.</p>
<p>To join a multicast group in <code>MCAST_INCLUDE</code> mode with a single source, or add another source to an existing inclusive-mode membership:</p> <pre>struct ip_mreq_source mreqs;
setsockopt(s, IPPROTO_IP, IP_ADD_SOURCE_MEMBERSHIP, &amp;mreqs, sizeof(mreqs));</pre> <p>To leave a single source from an existing group in inclusive mode:</p> <pre>struct ip_mreq_source mreqs;
setsockopt(s, IPPROTO_IP, IP_DROP_SOURCE_MEMBERSHIP, &amp;mreqs, sizeof(mreqs));</pre><p>If this is the last accepted source for the group, the membership will be dropped.</p><p>The <code>IP_ADD_SOURCE_MEMBERSHIP</code> and <code>IP_DROP_SOURCE_MEMBERSHIP</code> options are <i>not accepted</i> for exclusive-mode group memberships. However, both exclusive and inclusive mode memberships support the use of the <i>full-state API</i> documented in RFC 3678. For management of source filter lists using this API, please refer to sourcefilter(3).</p>
<p>The sysctl settings <var>net.inet.ip.mcast.maxsocksrc</var> and <var>net.inet.ip.mcast.maxgrpsrc</var> are used to specify an upper limit on the number of per-socket and per-group source filter entries which the kernel may allocate.</p> <h3>Raw IP Sockets</h3>
<p>Raw IP sockets are connectionless, and are normally used with the <a href="/docs/linux/man/2-sendto/">sendto</a>(2) and <a href="/docs/linux/man/2-recvfrom/">recvfrom</a>(2) calls, though the <a href="/docs/linux/man/2-connect/">connect</a>(2) call may also be used to fix the destination for future packets (in which case the <a href="/docs/linux/man/2-read/">read</a>(2) or <a href="/docs/linux/man/2-recv/">recv</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) or <a href="/docs/linux/man/2-send/">send</a>(2) system calls may be used).</p>
<p>If <var>proto</var> is 0, the default protocol <code>IPPROTO_RAW</code> is used for outgoing packets, and only incoming packets destined for that protocol are received. If <var>proto</var> is non-zero, that protocol number will be used on outgoing packets and to filter incoming packets.</p>
<p>Outgoing packets automatically have an IP header prepended to them (based on the destination address and the protocol number the socket is created with), unless the <code>IP_HDRINCL</code> option has been set. Unlike in previous BSD releases, incoming packets are received with IP header and options intact, leaving all fields in network byte order.</p>
<p><code>IP_HDRINCL</code> indicates the complete IP header is included with the data and may be used only with the <code>SOCK_RAW</code> type.</p> <pre>#include &lt;netinet/in_systm.h&gt;
#include &lt;netinet/ip.h&gt;

int hincl = 1;                  /* 1 = on, 0 = off */
setsockopt(s, IPPROTO_IP, IP_HDRINCL, &amp;hincl, sizeof(hincl));</pre> <p>Unlike previous BSD releases, the program must set all the fields of the IP header, including the following:</p> <pre>ip-&gt;ip_v = IPVERSION;
ip-&gt;ip_hl = hlen &gt;&gt; 2;
ip-&gt;ip_id = 0;  /* 0 means kernel set appropriate value */
ip-&gt;ip_off = htons(offset);
ip-&gt;ip_len = htons(len);</pre> <p>The packet should be provided as is to be sent over wire. This implies all fields, including <var>ip_len</var> and <var>ip_off</var> to be in network byte order. See <a href="/docs/linux/man/3-byteorder/">byteorder</a>(3) for more information on network byte order. If the <var>ip_id</var> field is set to 0 then the kernel will choose an appropriate value. If the header source address is set to <code>INADDR_ANY</code>, the kernel will choose an appropriate address.</p> <h2>ERRORS</h2>
<p>A socket operation may fail with one of the following errors returned:</p>
<dl> 
<dt>[<code>EISCONN</code>]</dt> 
<dd>when trying to establish a connection on a socket which already has one, or when trying to send a datagram with the destination address specified and the socket is already connected;</dd> 
<dt>[<code>ENOTCONN</code>]</dt> 
<dd>when trying to send a datagram, but no destination address is specified, and the socket has not been connected;</dd> 
<dt>[<code>ENOBUFS</code>]</dt> 
<dd>when the system runs out of memory for an internal data structure;</dd> 
<dt>[<code>EADDRNOTAVAIL</code>]</dt> 
<dd>when an attempt is made to create a socket with a network address for which no network interface exists.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>when an attempt is made to create a raw IP socket by a non-privileged process.</dd>
</dl>
<p>The following errors specific to IP may occur when setting or getting IP options:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>An unknown socket option name was given.</dd> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The IP option field was improperly formed; an option field was shorter than the minimum value or longer than the option buffer provided.</dd>
</dl>
<p>The following errors may occur when attempting to send IP datagrams via a “raw socket” with the <code>IP_HDRINCL</code> option set:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The user-supplied <var>ip_len</var> field was not equal to the length of the datagram written to the socket.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-getsockopt/">getsockopt</a>(2), <a href="/docs/linux/man/2-recv/">recv</a>(2), <a href="/docs/linux/man/2-send/">send</a>(2), <a href="/docs/linux/man/3-byteorder/">byteorder</a>(3), <a href="/docs/linux/man/3-cmsg_data/">CMSG_DATA</a>(3), sourcefilter(3), icmp(4), igmp(4), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), multicast(4)</p>
<p><cite>D. Thaler, B. Fenner, and B. Quinn, Socket Interface Extensions for Multicast Source Filters, RFC 3678, Jan 2004.</cite></p> <h2>HISTORY</h2>
<p>The <code>ip</code> protocol appeared in 4.2BSD. The <var>ip_mreqn</var> structure appeared in Linux 2.4.</p> <h2>BUGS</h2>
<p>Before FreeBSD 10.0 packets received on raw IP sockets had the <var>ip_hl</var> subtracted from the <var>ip_len</var> field.</p>
<p>Before FreeBSD 11.0 packets received on raw IP sockets had the <var>ip_len</var> and <var>ip_off</var> fields converted to host byte order. Packets written to raw IP sockets were expected to have <var>ip_len</var> and <var>ip_off</var> in host byte order.</p>
