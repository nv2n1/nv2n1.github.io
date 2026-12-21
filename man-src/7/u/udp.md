---
title: "udp(7)"
name: "udp"
section: "7"
letter: "u"
url: "/docs/linux/man/7-udp/"
description: "udp – User Datagram Protocol for IPv4"
---

<p>udp – User Datagram Protocol for IPv4</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/udp.h&gt;
udp_socket = socket(AF_INET, SOCK_DGRAM, 0);</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of the User Datagram Protocol described in RFC 768. It implements a connectionless, unreliable datagram packet service. Packets may be reordered or duplicated before they arrive. UDP generates and checks checksums to catch transmission errors.</p>
<p>When a UDP socket is created, its local and remote addresses are unspecified. Datagrams can be sent immediately using <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) or <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) with a valid destination address as an argument. When <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) is called on the socket, the default destination address is set and datagrams can now be sent using <b><a href="/docs/linux/man/2-send/">send</a></b>(2) or <b><a href="/docs/linux/man/2-write/">write</a></b>(2) without specifying a destination address. It is still possible to send to other destinations by passing an address to <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) or <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2). In order to receive packets, the socket can be bound to a local address first by using <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2). Otherwise, the socket layer will automatically assign a free local port out of the range defined by <i>/proc/sys/net/ipv4/ip_local_port_range</i> and bind the socket to <b>INADDR_ANY</b>.</p>
<p>All receive operations return only one packet. When the packet is smaller than the passed buffer, only that much data is returned; when it is bigger, the packet is truncated and the <b>MSG_TRUNC</b> flag is set. <b>MSG_WAITALL</b> is not supported.</p>
<p>IP options may be sent or received using the socket options described in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7). They are processed by the kernel only when the appropriate <i>/proc</i> parameter is enabled (but still passed to the user even when it is turned off). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>
<p>When the <b>MSG_DONTROUTE</b> flag is set on sending, the destination address must refer to a local interface address and the packet is sent only to that interface.</p>
<p>By default, Linux UDP does path MTU (Maximum Transmission Unit) discovery. This means the kernel will keep track of the MTU to a specific target IP address and return <b>EMSGSIZE</b> when a UDP packet write exceeds it. When this happens, the application should decrease the packet size. Path MTU discovery can be also turned off using the <b>IP_MTU_DISCOVER</b> socket option or the <i>/proc/sys/net/ipv4/ip_no_pmtu_disc</i> file; see <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) for details. When turned off, UDP will fragment outgoing UDP packets that exceed the interface MTU. However, disabling it is not recommended for performance and reliability reasons.</p> <h3>Address format</h3>
<p>UDP uses the IPv4 <i>sockaddr_in</i> address format described in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h3>Error handling</h3>
<p>All fatal errors will be passed to the user as an error return even when the socket is not connected. This includes asynchronous errors received from the network. You may get an error for an earlier packet that was sent on the same socket. This behavior differs from many other BSD socket implementations which don't pass any errors unless the socket is connected. Linux's behavior is mandated by <b>RFC 1122</b>.</p>
<p>For compatibility with legacy code, in Linux 2.0 and 2.2 it was possible to set the <b>SO_BSDCOMPAT</b> <b>SOL_SOCKET</b> option to receive remote errors only when the socket has been connected (except for <b>EPROTO</b> and <b>EMSGSIZE</b>). Locally generated errors are always passed. Support for this socket option was removed in later kernels; see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) for further information.</p>
<p>When the <b>IP_RECVERR</b> option is enabled, all errors are stored in the socket error queue, and can be received by <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) with the <b>MSG_ERRQUEUE</b> flag set.</p> <h3>/proc interfaces</h3>
<p>System-wide UDP parameter settings can be accessed by files in the directory <i>/proc/sys/net/ipv4/</i>.</p>
<dl> 
<dt><i>udp_mem</i> (since Linux 2.6.25)</dt> 
<dd>This is a vector of three integers governing the number of pages allowed for queueing by all UDP sockets.</dd>
</dl> <dl> 
<dt><i>min</i></dt> 
<dd>Below this number of pages, UDP is not bothered about its memory appetite. When the amount of memory allocated by UDP exceeds this number, UDP starts to moderate memory usage.</dd> 
<dt><i>pressure</i></dt> 
<dd>This value was introduced to follow the format of <i>tcp_mem</i> (see <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)).</dd> 
<dt><i>max</i></dt> 
<dd>Number of pages allowed for queueing by all UDP sockets.</dd>
<dd>Defaults values for these three items are calculated at boot time from the amount of available memory.</dd></dl>
<dl> 
<dt><i>udp_rmem_min</i> (integer; default value: PAGE_SIZE; since Linux 2.6.25)</dt> 
<dd>Minimal size, in bytes, of receive buffers used by UDP sockets in moderation. Each UDP socket is able to use the size for receiving data, even if total pages of UDP sockets exceed <i>udp_mem</i> pressure.</dd> 
<dt><i>udp_wmem_min</i> (integer; default value: PAGE_SIZE; since Linux 2.6.25)</dt> 
<dd>Minimal size, in bytes, of send buffer used by UDP sockets in moderation. Each UDP socket is able to use the size for sending data, even if total pages of UDP sockets exceed <i>udp_mem</i> pressure.</dd>
</dl> <h3>Socket options</h3>
<p>To set or get a UDP socket option, call <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) to read or <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) to write the option with the option level argument set to <b>IPPROTO_UDP</b>. Unless otherwise noted, <i>optval</i> is a pointer to an <i>int</i>.</p>
<p>Following is a list of UDP-specific socket options. For details of some other socket options that are also applicable for UDP sockets, see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<dl> 
<dt><b>UDP_CORK</b> (since Linux 2.5.44)</dt> 
<dd>If this option is enabled, then all data output on this socket is accumulated into a single datagram that is transmitted when the option is disabled. This option should not be used in code intended to be portable.</dd> 
<dt><b>UDP_SEGMENT</b> (since Linux 4.18)</dt> 
<dd>Enables UDP segmentation offload. Segmentation offload reduces <b><a href="/docs/linux/man/2-send/">send</a></b>(2) cost by transferring multiple datagrams worth of data as a single large packet through the kernel transmit path, even when that exceeds MTU. As late as possible, the large packet is split by segment size into a series of datagrams. This segmentation offload step is deferred to hardware if supported, else performed in software. This option takes a value in the range [<b>0</b>, <b>USHRT_MAX</b>] that sets the segment size: the size of datagram payload, excluding the UDP header. The segment size must be chosen such that at most 64 datagrams are sent in a single call and that the datagrams after segmentation meet the same MTU rules that apply to datagrams sent without this option. Segmentation offload depends on checksum offload, as datagram checksums are computed after segmentation. The option may also be set for individual <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) calls by passing it as a <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3). A value of zero disables the feature. This option should not be used in code intended to be portable.</dd> 
<dt><b>UDP_GRO</b> (since Linux 5.0)</dt> 
<dd>Enables UDP receive offload. If enabled, the socket may receive multiple datagrams worth of data as a single large buffer, together with a <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3) that holds the segment size. This option is the inverse of segmentation offload. It reduces receive cost by handling multiple datagrams worth of data as a single large packet in the kernel receive path, even when that exceeds MTU. This option should not be used in code intended to be portable.</dd>
</dl> <h3>Ioctls</h3>
<p>These ioctls can be accessed using <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2). The correct syntax is:</p>
 <pre><b>int</b><i> value</i><b>;</b>
<i>error</i><b> = ioctl(</b><i>udp_socket</i><b>, </b><i>ioctl_type</i><b>, &amp;</b><i>value</i><b>);</b></pre> <dl> 
<dt><b>FIONREAD</b> (<b>SIOCINQ</b>)</dt> 
<dd>Gets a pointer to an integer as argument. Returns the size of the next pending datagram in the integer in bytes, or 0 when no datagram is pending. <b>Warning:</b> Using <b>FIONREAD</b>, it is impossible to distinguish the case where no datagram is pending from the case where the next pending datagram contains zero bytes of data. It is safer to use <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) to distinguish these cases.</dd> 
<dt><b>TIOCOUTQ</b> (<b>SIOCOUTQ</b>)</dt> 
<dd>Returns the number of data bytes in the local send queue. Supported only with Linux 2.4 and above.</dd>
</dl>
<p>In addition, all ioctls documented in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) and <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) are supported.</p> <h2>ERRORS</h2>
<p>All errors documented for <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) or <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7) may be returned by a send or receive on a UDP socket.</p>
<dl> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>No receiver was associated with the destination address. This might be caused by a previous packet sent over the socket.</dd>
</dl> <h2>VERSIONS</h2>
<p><b>IP_RECVERR</b> is a new feature in Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-raw/">raw</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-udplite/">udplite</a></b>(7)</p>
<p>The kernel source file <i>Documentation/networking/ip-sysctl.rst</i>.</p>
<p>RFC 768 for the User Datagram Protocol. <br/> RFC 1122 for the host requirements. <br/> RFC 1191 for a description of path MTU discovery.</p>
