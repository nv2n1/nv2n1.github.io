---

title: "ip(7)"
name: "ip"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ip/"
description: "ip – Linux IPv4 protocol implementation"
---

<p>ip – Linux IPv4 protocol implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;netinet/ip.h&gt;  /* superset of previous */
tcp_socket = socket(AF_INET, SOCK_STREAM, 0);
udp_socket = socket(AF_INET, SOCK_DGRAM, 0);
raw_socket = socket(AF_INET, SOCK_RAW, protocol);</code></pre><h2>DESCRIPTION</h2>
<p>Linux implements the Internet Protocol, version 4, described in RFC 791 and RFC 1122. <b>ip</b> contains a level 2 multicasting implementation conforming to RFC 1112. It also contains an IP router including a packet filter.</p>
<p>The programming interface is BSD-sockets compatible. For more information on sockets, see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<p>An IP socket is created using <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2):</p>

<pre>socket(AF_INET, socket_type, protocol);
</pre><p>Valid socket types include <b>SOCK_STREAM</b> to open a stream socket, <b>SOCK_DGRAM</b> to open a datagram socket, and <b>SOCK_RAW</b> to open a <b><a href="/docs/linux/man/7-raw/">raw</a></b>(7) socket to access the IP protocol directly.</p>
<p><i>protocol</i> is the IP protocol in the IP header to be received or sent. Valid values for <i>protocol</i> include:</p>
<dl> 
<dt>•</dt> 
<dd>0 and <b>IPPROTO_TCP</b> for <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) stream sockets;</dd> 
<dt>•</dt> 
<dd>0 and <b>IPPROTO_UDP</b> for <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7) datagram sockets;</dd> 
<dt>•</dt> 
<dd><b>IPPROTO_SCTP</b> for <b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) stream sockets; and</dd> 
<dt>•</dt> 
<dd><b>IPPROTO_UDPLITE</b> for <b><a href="/docs/linux/man/7-udplite/">udplite</a></b>(7) datagram sockets.</dd>
</dl>
<p>For <b>SOCK_RAW</b> you may specify a valid IANA IP protocol defined in RFC 1700 assigned numbers.</p>
<p>When a process wants to receive new incoming packets or connections, it should bind a socket to a local interface address using <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2). In this case, only one IP socket may be bound to any given local (address, port) pair. When <b>INADDR_ANY</b> is specified in the bind call, the socket will be bound to <i>all</i> local interfaces. When <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2) is called on an unbound socket, the socket is automatically bound to a random free port with the local address set to <b>INADDR_ANY</b>. When <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) is called on an unbound socket, the socket is automatically bound to a random free port or to a usable shared port with the local address set to <b>INADDR_ANY</b>.</p>
<p>A TCP local socket address that has been bound is unavailable for some time after closing, unless the <b>SO_REUSEADDR</b> flag has been set. Care should be taken when using this flag as it makes TCP less reliable.</p> <h3>Address format</h3>
<p>An IP socket address is defined as a combination of an IP interface address and a 16-bit port number. The basic IP protocol does not supply port numbers, they are implemented by higher level protocols like <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7) and <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7). On raw sockets <i>.sin_port</i> is set to the IP protocol.</p>
<p>See <b>sockaddr_in</b>(3type).</p>
<p><i>.sin_family</i> is always set to <b>AF_INET</b>. This is required; in Linux 2.2 most networking functions return <b>EINVAL</b> when this setting is missing. <i>.sin_port</i> contains the port in network byte order. The port numbers below 1024 are called <i>privileged ports</i> (or sometimes: <i>reserved ports</i>). Only a privileged process (on Linux: a process that has the <b>CAP_NET_BIND_SERVICE</b> capability in the user namespace governing its network namespace) may <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) to these sockets. Note that the raw IPv4 protocol as such has no concept of a port, they are implemented only by higher protocols like <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) and <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7).</p>
<p><i>.sin_addr</i> is the IP host address. The <i>.s_addr</i> member of the <b>in_addr</b>(3type) structure contains the host interface address in network byte order. <b>in_addr</b>(3type) should be assigned one of the <b>INADDR_*</b> values (e.g., <b>INADDR_LOOPBACK</b>) using <b><a href="/docs/linux/man/3-htonl/">htonl</a></b>(3) or set using the <b><a href="/docs/linux/man/3-inet_aton/">inet_aton</a></b>(3), <b><a href="/docs/linux/man/3-inet_addr/">inet_addr</a></b>(3), <b><a href="/docs/linux/man/3-inet_makeaddr/">inet_makeaddr</a></b>(3) library functions or directly with the name resolver (see <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3)).</p>
<p>IPv4 addresses are divided into unicast, broadcast, and multicast addresses. Unicast addresses specify a single interface of a host, broadcast addresses specify all hosts on a network, and multicast addresses address all hosts in a multicast group. Datagrams to broadcast addresses can be sent or received only when the <b>SO_BROADCAST</b> socket flag is set. In the current implementation, connection-oriented sockets are allowed to use only unicast addresses.</p>
<p>Note that the address and the port are always stored in network byte order. In particular, this means that you need to call <b><a href="/docs/linux/man/3-htons/">htons</a></b>(3) on the number that is assigned to a port. All address/port manipulation functions in the standard library work in network byte order.</p> <h3>Special and reserved addresses</h3>
<p>There are several special addresses:</p>
<dl> 
<dt><b>INADDR_LOOPBACK</b> (127.0.0.1)</dt> 
<dd>always refers to the local host via the loopback device;</dd> 
<dt><b>INADDR_ANY</b> (0.0.0.0)</dt> 
<dd>means any address for socket binding;</dd> 
<dt><b>INADDR_BROADCAST</b> (255.255.255.255)</dt> 
<dd>A packet addressed to <b>INADDR_BROADCAST</b> through a socket which has <b>SO_BROADCAST</b> set will be broadcast to all hosts on the local network segment, as long as the link is broadcast-capable.</dd> 
<dt>Highest-numbered address</dt> 
 
<dt>Lowest-numbered address</dt> 
<dd>On any locally-attached non-point-to-point IP subnet with a link type that supports broadcasts, the highest-numbered address (e.g., the .255 address on a subnet with netmask 255.255.255.0) is designated as a broadcast address. It cannot usefully be assigned to an individual interface, and can only be addressed with a socket on which the <b>SO_BROADCAST</b> option has been set. Internet standards have historically also reserved the lowest-numbered address (e.g., the .0 address on a subnet with netmask 255.255.255.0) for broadcast, though they call it &quot;obsolete&quot; for this purpose. (Some sources also refer to this as the &quot;network address.&quot;) Since Linux 5.14, it is treated as an ordinary unicast address and can be assigned to an interface.</dd>
</dl>
<p>Internet standards have traditionally also reserved various addresses for particular uses, though Linux no longer treats some of these specially.</p>
<dl> 
<dt>[0.0.0.1, 0.255.255.255]</dt> 
 
<dt>[240.0.0.0, 255.255.255.254]</dt> 
<dd>Addresses in these ranges (0/8 and 240/4) are reserved globally. Since Linux 5.3 and Linux 2.6.25, respectively, the 0/8 and 240/4 addresses, other than <b>INADDR_ANY</b> and <b>INADDR_BROADCAST</b>, are treated as ordinary unicast addresses. Systems that follow the traditional behaviors may not interoperate with these historically reserved addresses.</dd> 
<dt>[127.0.0.1, 127.255.255.254]</dt> 
<dd>Addresses in this range (127/8) are treated as loopback addresses akin to the standardized local loopback address <b>INADDR_LOOPBACK</b> (127.0.0.1);</dd> 
<dt>[224.0.0.0, 239.255.255.255]</dt> 
<dd>Addresses in this range (224/4) are dedicated to multicast use.</dd>
</dl> <h3>Socket options</h3>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const).</p> <h3>/proc interfaces</h3>
<p>See <b>proc_sys_net_ipv4</b>(5).</p> <h3>Ioctls</h3>
<p>All ioctls described in <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) apply to <b>ip</b>.</p>
<p>Ioctls to configure generic device parameters are described in <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The user tried to execute an operation without the necessary permissions. These include: sending a packet to a broadcast address without having the <b>SO_BROADCAST</b> flag set; sending a packet via a <i>prohibit</i> route; modifying firewall settings without superuser privileges (the <b>CAP_NET_ADMIN</b> capability); binding to a privileged port without superuser privileges (the <b>CAP_NET_BIND_SERVICE</b> capability).</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Tried to bind to an address already in use.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>A nonexistent interface was requested or the requested source address was not local.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>Operation on a nonblocking socket would block.</dd> 
<dt><b>EALREADY</b></dt> 
<dd>A connection operation on a nonblocking socket is already in progress.</dd> 
<dt><b>ECONNABORTED</b></dt> 
<dd>A connection was closed during an <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2).</dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>No valid routing table entry matches the destination address. This error can be caused by an ICMP message from a remote router or for the local routing table.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument passed. For send operations this can be caused by sending to a <i>blackhole</i> route.</dd> 
<dt><b>EISCONN</b></dt> 
<dd><b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) was called on an already connected socket.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>Datagram is bigger than an MTU on the path and it cannot be fragmented.</dd> 
<dt><b>ENOBUFS</b></dt> 
 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough free memory. This often means that the memory allocation is limited by the socket buffer limits, not by the system memory, but this is not 100% consistent.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><b>SIOCGSTAMP</b> was called on a socket where no packet arrived.</dd> 
<dt><b>ENOPKG</b></dt> 
<dd>A kernel subsystem was not configured.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Invalid socket option passed.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The operation is defined only on a connected socket, but the socket wasn't connected.</dd> 
<dt><b>EPERM</b></dt> 
<dd>User doesn't have permission to set high priority, change configuration, or send signals to the requested process or group.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>The connection was unexpectedly closed or shut down by the other end.</dd> 
<dt><b>ESOCKTNOSUPPORT</b></dt> 
<dd>The socket is not configured or an unknown socket type was requested.</dd>
</dl>
<p>Other errors may be generated by the overlaying protocols; see <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), <b><a href="/docs/linux/man/7-raw/">raw</a></b>(7), <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7), and <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p> <h2>NOTES</h2>
<p>Be very careful with the <b>SO_BROADCAST</b> option - it is not privileged in Linux. It is easy to overload the network with careless broadcasts. For new application protocols it is better to use a multicast group instead of broadcasting. Broadcasting is discouraged. See RFC 6762 for an example of a protocol (mDNS) using the more modern multicast approach to communicating with an open-ended group of hosts on the local network.</p>
<p>Using the <b>SOL_IP</b> socket options level isn't portable; BSD-based stacks use the <b>IPPROTO_IP</b> level.</p>
<p><b>INADDR_ANY</b> (0.0.0.0) and <b>INADDR_BROADCAST</b> (255.255.255.255) are byte-order-neutral. This means <b><a href="/docs/linux/man/3-htonl/">htonl</a></b>(3) has no effect on them.</p> <h3>Compatibility</h3>
<p>For compatibility with Linux 2.0, the obsolete <b>socket(AF_INET, SOCK_PACKET, </b><i>protocol</i><b>)</b> syntax is still supported to open a <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7) socket. This is deprecated and should be replaced by <b>socket(AF_PACKET, SOCK_RAW, </b><i>protocol</i><b>)</b> instead. The main difference is the new <i>sockaddr_ll</i> address structure for generic link layer information instead of the old <b>sockaddr_pkt</b>.</p> <h2>BUGS</h2>
<p>There are too many inconsistent error values.</p>
<p>The error used to diagnose exhaustion of the ephemeral port range differs across the various system calls (<b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2)) that can assign ephemeral ports.</p>
<p>The ioctls to configure IP-specific interface options and ARP tables are not described.</p>
<p>Receiving the original destination address with <b>MSG_ERRQUEUE</b> in <i>msg_name</i> by <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) does not work in some Linux 2.2 kernels.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-icmp/">icmp</a></b>(7), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7), <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7), <b><a href="/docs/linux/man/7-raw/">raw</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7), <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
<p>The kernel source file <i>Documentation/networking/ip-sysctl.rst</i>.</p>
<p>RFC 791 for the original IP specification. RFC 1122 for the IPv4 host requirements. RFC 1812 for the IPv4 router requirements.</p>
