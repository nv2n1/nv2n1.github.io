---
title: "raw(7)"
name: "raw"
section: "7"
letter: "r"
url: "/docs/linux/man/7-raw/"
description: "raw – Linux IPv4 raw sockets"
---

<p>raw – Linux IPv4 raw sockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
raw_socket = socket(AF_INET, SOCK_RAW, int protocol);</code></pre><h2>DESCRIPTION</h2>
<p>Raw sockets allow new IPv4 protocols to be implemented in user space. A raw socket receives or sends the raw datagram not including link level headers.</p>
<p>The IPv4 layer generates an IP header when sending a packet unless the <b>IP_HDRINCL</b> socket option is enabled on the socket. When it is enabled, the packet must contain an IP header. For receiving, the IP header is always included in the packet.</p>
<p>In order to create a raw socket, a process must have the <b>CAP_NET_RAW</b> capability in the user namespace that governs its network namespace.</p>
<p>All packets or errors matching the <i>protocol</i> number specified for the raw socket are passed to this socket. For a list of the allowed protocols, see the IANA list of assigned protocol numbers at <a href="http://www.iana.org/assignments/protocol-numbers/">http://www.iana.org/assignments/protocol-numbers/</a> and <b><a href="/docs/linux/man/3-getprotobyname/">getprotobyname</a></b>(3).</p>
<p>A protocol of <b>IPPROTO_RAW</b> implies enabled <b>IP_HDRINCL</b> and is able to send any IP protocol that is specified in the passed header. Receiving of all IP protocols via <b>IPPROTO_RAW</b> is not possible using raw sockets.</p> <table border="1" style="border-style: solid;"> <tr> <td colspan="2" style="text-align: center;">IP Header fields modified on sending by <b>IP_HDRINCL</b></td> </tr> <tr> <td>IP Checksum</td> <td>Always filled in</td> </tr> <tr> <td>Source Address</td> <td>Filled in when zero</td> </tr> <tr> <td>Packet ID</td> <td>Filled in when zero</td> </tr> <tr> <td>Total Length</td> <td>Always filled in</td> </tr>
</table> <p>If <b>IP_HDRINCL</b> is specified and the IP header has a nonzero destination address, then the destination address of the socket is used to route the packet. When <b>MSG_DONTROUTE</b> is specified, the destination address should refer to a local interface, otherwise a routing table lookup is done anyway but gatewayed routes are ignored.</p>
<p>If <b>IP_HDRINCL</b> isn't set, then IP header options can be set on raw sockets with <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2); see <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) for more information.</p>
<p>Starting with Linux 2.2, all IP header fields and options can be set using IP socket options. This means raw sockets are usually needed only for new protocols or protocols with no user interface (like ICMP).</p>
<p>When a packet is received, it is passed to any raw sockets which have been bound to its protocol before it is passed to other protocol handlers (e.g., kernel protocol modules).</p> <h3>Address format</h3>
<p>For sending and receiving datagrams (<b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2), and similar), raw sockets use the standard <i>sockaddr_in</i> address structure defined in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7). The <i>sin_port</i> field could be used to specify the IP protocol number, but it is ignored for sending in Linux 2.2 and later, and should be always set to 0 (see BUGS). For incoming packets, <i>sin_port</i> is set to zero.</p> <h3>Socket options</h3>
<p>Raw socket options can be set with <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) and read with <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) by passing the <b>IPPROTO_RAW</b> family flag.</p>
<dl> 
<dt><b>ICMP_FILTER</b></dt> 
<dd>Enable a special filter for raw sockets bound to the <b>IPPROTO_ICMP</b> protocol. The value has a bit set for each ICMP message type which should be filtered out. The default is to filter no ICMP messages.</dd>
</dl>
<p>In addition, all <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) <b>IPPROTO_IP</b> socket options valid for datagram sockets are supported.</p> <h3>Error handling</h3>
<p>Errors originating from the network are passed to the user only when the socket is connected or the <b>IP_RECVERR</b> flag is enabled. For connected sockets, only <b>EMSGSIZE</b> and <b>EPROTO</b> are passed for compatibility. With <b>IP_RECVERR</b>, all network errors are saved in the error queue.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>User tried to send to a broadcast address without having the broadcast flag set on the socket.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An invalid memory address was supplied.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>Packet too big. Either Path MTU Discovery is enabled (the <b>IP_MTU_DISCOVER</b> socket flag) or the packet size exceeds the maximum allowed IPv4 packet size of 64 kB.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Invalid flag has been passed to a socket call (like <b>MSG_OOB</b>).</dd> 
<dt><b>EPERM</b></dt> 
<dd>The user doesn't have permission to open raw sockets. Only processes with an effective user ID of 0 or the <b>CAP_NET_RAW</b> attribute may do that.</dd> 
<dt><b>EPROTO</b></dt> 
<dd>An ICMP error has arrived reporting a parameter problem.</dd>
</dl> <h2>VERSIONS</h2>
<p><b>IP_RECVERR</b> and <b>ICMP_FILTER</b> are new in Linux 2.2. They are Linux extensions and should not be used in portable programs.</p>
<p>Linux 2.0 enabled some bug-to-bug compatibility with BSD in the raw socket code when the <b>SO_BSDCOMPAT</b> socket option was set; since Linux 2.2, this option no longer has that effect.</p> <h2>NOTES</h2>
<p>By default, raw sockets do path MTU (Maximum Transmission Unit) discovery. This means the kernel will keep track of the MTU to a specific target IP address and return <b>EMSGSIZE</b> when a raw packet write exceeds it. When this happens, the application should decrease the packet size. Path MTU discovery can be also turned off using the <b>IP_MTU_DISCOVER</b> socket option or the <i>/proc/sys/net/ipv4/ip_no_pmtu_disc</i> file, see <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) for details. When turned off, raw sockets will fragment outgoing packets that exceed the interface MTU. However, disabling it is not recommended for performance and reliability reasons.</p>
<p>A raw socket can be bound to a specific local address using the <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) call. If it isn't bound, all packets with the specified IP protocol are received. In addition, a raw socket can be bound to a specific network device using <b>SO_BINDTODEVICE</b>; see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<p>An <b>IPPROTO_RAW</b> socket is send only. If you really want to receive all IP packets, use a <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7) socket with the <b>ETH_P_IP</b> protocol. Note that packet sockets don't reassemble IP fragments, unlike raw sockets.</p>
<p>If you want to receive all ICMP packets for a datagram socket, it is often better to use <b>IP_RECVERR</b> on that particular socket; see <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>
<p>Raw sockets may tap all IP protocols in Linux, even protocols like ICMP or TCP which have a protocol module in the kernel. In this case, the packets are passed to both the kernel module and the raw socket(s). This should not be relied upon in portable programs, many other BSD socket implementation have limitations here.</p>
<p>Linux never changes headers passed from the user (except for filling in some zeroed fields as described for <b>IP_HDRINCL</b>). This differs from many other implementations of raw sockets.</p>
<p>Raw sockets are generally rather unportable and should be avoided in programs intended to be portable.</p>
<p>Sending on raw sockets should take the IP protocol from <i>sin_port</i>; this ability was lost in Linux 2.2. The workaround is to use <b>IP_HDRINCL</b>.</p> <h2>BUGS</h2>
<p>Transparent proxy extensions are not described.</p>
<p>When the <b>IP_HDRINCL</b> option is set, datagrams will not be fragmented and are limited to the interface MTU.</p>
<p>Setting the IP protocol for sending in <i>sin_port</i> got lost in Linux 2.2. The protocol that the socket was bound to or that was specified in the initial <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) call is always used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
<p><b>RFC 1191</b> for path MTU discovery. <b>RFC 791</b> and the <i>&lt;linux/ip.h&gt;</i> header file for the IP protocol.</p>
