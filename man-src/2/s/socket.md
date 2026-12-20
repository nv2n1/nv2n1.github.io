---

title: "socket(2)"
name: "socket"
section: "2"
letter: "s"
url: "/docs/linux/man/2-socket/"
description: "socket – create an endpoint for communication"
---

<p>socket – create an endpoint for communication</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int socket(int domain, int type, int protocol);</code></pre><h2>DESCRIPTION</h2>
<p><b>socket</b>() creates an endpoint for communication and returns a file descriptor that refers to that endpoint. The file descriptor returned by a successful call will be the lowest-numbered file descriptor not currently open for the process.</p>
<p>The <i>domain</i> argument specifies a communication domain; this selects the protocol family which will be used for communication. These families are defined in <i>&lt;sys/socket.h&gt;</i>. The formats currently understood by the Linux kernel include:</p>
<table> <tr> <td>Name</td> <td>Purpose</td> <td>Man page</td> </tr> <tr> <td>AF_UNIX</td> <td>Local communication</td> <td>unix (7)</td> </tr> <tr> <td>AF_LOCAL</td> <td>Synonym for AF_UNIX</td> <td></td> </tr> <tr> <td>AF_INET</td> <td>IPv4 Internet protocols</td> <td>ip (7)</td> </tr> <tr> <td>AF_AX25</td> <td>Amateur radio AX.25 protocol</td> <td>. ax25 (4)</td> </tr> <tr> <td>AF_IPX</td> <td>IPX - Novell protocols</td> </tr> <tr> <td>AF_APPLETALK</td> <td>AppleTalk</td> <td>ddp (7)</td> </tr> <tr> <td>AF_X25</td> <td>ITU-T X.25 / ISO/IEC 8208 protocol</td> <td>x25 (7)</td> </tr> <tr> <td>AF_INET6</td> <td>IPv6 Internet protocols</td> <td>ipv6 (7)</td> </tr> <tr> <td>AF_DECnet</td> <td>DECet protocol sockets</td> </tr> <tr> <td>AF_KEY</td> <td>Key management protocol, originally developed for usage with IPsec</td> </tr> <tr> <td>AF_NETLINK</td> <td>Kernel user interface device</td> <td>netlink (7)</td> </tr> <tr> <td>AF_PACKET</td> <td>Low-level packet interface</td> <td>packet (7)</td> </tr> <tr> <td>AF_RDS</td> <td>. Reliable Datagram Sockets (RDS) protocol</td> <td>. . rds (7) rds-rdma (7)</td> </tr> <tr> <td>AF_PPPOX</td> <td>Generic PPP transport layer, for setting up L2 tunnels (L2TP and PPPoE)</td> </tr> <tr> <td>AF_LLC</td> <td>. Logical link control (IEEE 802.2 LLC) protocol</td> </tr> <tr> <td>AF_IB</td> <td>. InfiniBand native addressing</td> </tr> <tr> <td>AF_MPLS</td> <td>. Multiprotocol Label Switching</td> </tr> <tr> <td>AF_CAN</td> <td>. Controller Area Network automotive bus protocol</td> </tr> <tr> <td>AF_TIPC</td> <td>. TIPC, &quot;cluster domain sockets&quot; protocol</td> </tr> <tr> <td>AF_BLUETOOTH</td> <td>. Bluetooth low-level socket protocol</td> </tr> <tr> <td>AF_ALG</td> <td>. Interface to kernel crypto API</td> </tr> <tr> <td>AF_VSOCK</td> <td>. VSOCK (originally &quot;VMWare VSockets&quot;) protocol for hypervisor-guest communication</td> <td>vsock (7)</td> </tr> <tr> <td>AF_KCM</td> <td>. KCM (kernel connection multiplexer) interface</td> </tr> <tr> <td>AF_XDP</td> <td>. XDP (express data path) interface</td> </tr>
</table>
<p>Further details of the above address families, as well as information on several other address families, can be found in <b><a href="/docs/linux/man/7-address_families/">address_families</a></b>(7).</p>
<p>The socket has the indicated <i>type</i>, which specifies the communication semantics. Currently defined types are:</p>
<dl> 
<dt><b>SOCK_STREAM</b></dt> 
<dd>Provides sequenced, reliable, two-way, connection-based byte streams. An out-of-band data transmission mechanism may be supported.</dd> 
<dt><b>SOCK_DGRAM</b></dt> 
<dd>Supports datagrams (connectionless, unreliable messages of a fixed maximum length).</dd> 
<dt><b>SOCK_SEQPACKET</b></dt> 
<dd>Provides a sequenced, reliable, two-way connection-based data transmission path for datagrams of fixed maximum length; a consumer is required to read an entire packet with each input system call.</dd> 
<dt><b>SOCK_RAW</b></dt> 
<dd>Provides raw network protocol access.</dd> 
<dt><b>SOCK_RDM</b></dt> 
<dd>Provides a reliable datagram layer that does not guarantee ordering.</dd> 
<dt><b>SOCK_PACKET</b></dt> 
<dd>Obsolete and should not be used in new programs; see <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7).</dd>
</dl>
<p>Some socket types may not be implemented by all protocol families.</p>
<p>Since Linux 2.6.27, the <i>type</i> argument serves a second purpose: in addition to specifying a socket type, it may include the bitwise OR of any of the following values, to modify the behavior of <b>socket</b>():</p>
<dl> 
<dt><b>SOCK_NONBLOCK</b></dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the new file descriptor. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>SOCK_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl>
<p>The <i>protocol</i> specifies a particular protocol to be used with the socket. Normally only a single protocol exists to support a particular socket type within a given protocol family, in which case <i>protocol</i> can be specified as 0. However, it is possible that many protocols may exist, in which case a particular protocol must be specified in this manner. The protocol number to use is specific to the “communication domain” in which communication is to take place; see <b><a href="/docs/linux/man/5-protocols/">protocols</a></b>(5). See <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3) on how to map protocol name strings to protocol numbers.</p>
<p>Sockets of type <b>SOCK_STREAM</b> are full-duplex byte streams. They do not preserve record boundaries. A stream socket must be in a <i>connected</i> state before any data may be sent or received on it. A connection to another socket is created with a <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) call. Once connected, data may be transferred using <b><a href="/docs/linux/man/2-read/">read</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) calls or some variant of the <b><a href="/docs/linux/man/2-send/">send</a></b>(2) and <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2) calls. When a session has been completed a <b><a href="/docs/linux/man/2-close/">close</a></b>(2) may be performed. Out-of-band data may also be transmitted as described in <b><a href="/docs/linux/man/2-send/">send</a></b>(2) and received as described in <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2).</p>
<p>The communications protocols which implement a <b>SOCK_STREAM</b> ensure that data is not lost or duplicated. If a piece of data for which the peer protocol has buffer space cannot be successfully transmitted within a reasonable length of time, then the connection is considered to be dead. When <b>SO_KEEPALIVE</b> is enabled on the socket the protocol checks in a protocol-specific manner if the other end is still alive. A <b>SIGPIPE</b> signal is raised if a process sends or receives on a broken stream; this causes naive processes, which do not handle the signal, to exit. <b>SOCK_SEQPACKET</b> sockets employ the same system calls as <b>SOCK_STREAM</b> sockets. The only difference is that <b><a href="/docs/linux/man/2-read/">read</a></b>(2) calls will return only the amount of data requested, and any data remaining in the arriving packet will be discarded. Also all message boundaries in incoming datagrams are preserved.</p>
<p><b>SOCK_DGRAM</b> and <b>SOCK_RAW</b> sockets allow sending of datagrams to correspondents named in <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) calls. Datagrams are generally received with <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2), which returns the next datagram along with the address of its sender.</p>
<p><b>SOCK_PACKET</b> is an obsolete socket type to receive raw packets directly from the device driver. Use <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7) instead.</p>
<p>An <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) <b>F_SETOWN</b> operation can be used to specify a process or process group to receive a <b>SIGURG</b> signal when the out-of-band data arrives or <b>SIGPIPE</b> signal when a <b>SOCK_STREAM</b> connection breaks unexpectedly. This operation may also be used to set the process or process group that receives the I/O and asynchronous notification of I/O events via <b>SIGIO</b>. Using <b>F_SETOWN</b> is equivalent to an <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call with the <b>FIOSETOWN</b> or <b>SIOCSPGRP</b> argument.</p>
<p>When the network signals an error condition to the protocol module (e.g., using an ICMP message for IP) the pending error flag is set for the socket. The next operation on this socket will return the error code of the pending error. For some protocols, it is possible to enable a per-socket error queue to retrieve detailed information about the error; see <b>IP_RECVERR</b> in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>
<p>The operation of sockets is controlled by socket level <i>options</i>. These options are defined in <i>&lt;sys/socket.h&gt;</i>. The functions <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2) and <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) are used to set and get options.</p> <h2>RETURN VALUE</h2>
<p>On success, a file descriptor for the new socket is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Permission to create a socket of the specified type and/or protocol is denied.</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The implementation does not support the specified address family.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Unknown protocol, or protocol family not available.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid flags in <i>type</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOBUFS</b> or <b>ENOMEM</b></dt> 
<dd>Insufficient memory is available. The socket cannot be created until sufficient resources are freed.</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>The protocol type or the specified protocol is not supported within this domain.</dd>
</dl>
<p>Other errors may be generated by the underlying protocol modules.</p> <h2>VERSIONS</h2>
<p>POSIX.1-2024 specifies <b>SOCK_CLOFORK</b>, but Linux doesn't support it.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.2BSD.</p>
<p>It is generally portable to/from non-BSD systems supporting clones of the BSD socket layer (including System V variants).</p>
<p>The manifest constants used under 4.x BSD for protocol families are <b>PF_UNIX</b>, <b>PF_INET</b>, and so on, while <b>AF_UNIX</b>, <b>AF_INET</b>, and so on are used for address families. However, already the BSD man page promises: &quot;The protocol family generally is the same as the address family&quot;, and subsequent standards use AF_* everywhere.</p>
<dl> 
<dt><b>SOCK_NONBLOCK</b></dt> 
<dd></dd> 
<dt><b>SOCK_CLOEXEC</b></dt> 
<dd>POSIX.1-2024.</dd>
</dl> <h2>EXAMPLES</h2>
<p>An example of the use of <b>socket</b>() is shown in <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-close/">close</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2), <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3), <b><a href="/docs/linux/man/7-address_families/">address_families</a></b>(7), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
<p>“An Introductory 4.3BSD Interprocess Communication Tutorial” and “BSD Interprocess Communication Tutorial”, reprinted in <i>UNIX Programmer's Supplementary Documents Volume 1.</i></p>
