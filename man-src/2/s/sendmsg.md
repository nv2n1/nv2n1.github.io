---

title: "sendmsg(2)"
name: "sendmsg"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sendmsg/"
description: "send, sendto, sendmsg – send a message on a socket"
---

<p>send, sendto, sendmsg – send a message on a socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
ssize_t send(size_t size;
               int sockfd, const void buf[size], size_t size, int flags);
ssize_t sendto(size_t size;
               int sockfd, const void buf[size], size_t size, int flags,
               const struct sockaddr *dest_addr, socklen_t addrlen);
ssize_t sendmsg(int sockfd, const struct msghdr *msg, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The system calls <b>send</b>(), <b>sendto</b>(), and <b>sendmsg</b>() are used to transmit a message to another socket.</p>
<p>The <b>send</b>() call may be used only when the socket is in a <i>connected</i> state (so that the intended recipient is known). The only difference between <b>send</b>() and <b><a href="/docs/linux/man/2-write/">write</a></b>(2) is the presence of <i>flags</i>. With a zero <i>flags</i> argument, <b>send</b>() is equivalent to <b><a href="/docs/linux/man/2-write/">write</a></b>(2). Also, the following call</p>

<pre>send(sockfd, buf, size, flags);
</pre><p>is equivalent to</p>

<pre>sendto(sockfd, buf, size, flags, NULL, 0);
</pre><p>The argument <i>sockfd</i> is the file descriptor of the sending socket.</p>
<p>If <b>sendto</b>() is used on a connection-mode (<b>SOCK_STREAM</b>, <b>SOCK_SEQPACKET</b>) socket, the arguments <i>dest_addr</i> and <i>addrlen</i> are ignored (and the error <b>EISCONN</b> may be returned when they are not NULL and 0), and the error <b>ENOTCONN</b> is returned when the socket was not actually connected. Otherwise, the address of the target is given by <i>dest_addr</i> with <i>addrlen</i> specifying its size. For <b>sendmsg</b>(), the address of the target is given by <i>msg.msg_name</i>, with <i>msg.msg_namelen</i> specifying its size.</p>
<p>For <b>send</b>() and <b>sendto</b>(), the message is found in <i>buf</i> and has size <i>size</i>. For <b>sendmsg</b>(), the message is pointed to by the elements of the array <i>msg.msg_iov</i>. The <b>sendmsg</b>() call also allows sending ancillary data (also known as control information).</p>
<p>If the message is too long to pass atomically through the underlying protocol, the error <b>EMSGSIZE</b> is returned, and the message is not transmitted.</p>
<p>No indication of failure to deliver is implicit in a <b>send</b>(). Locally detected errors are indicated by a return value of -1.</p>
<p>When the message does not fit into the send buffer of the socket, <b>send</b>() normally blocks, unless the socket has been placed in nonblocking I/O mode. In nonblocking mode it would fail with the error <b>EAGAIN</b> or <b>EWOULDBLOCK</b> in this case. The <b><a href="/docs/linux/man/2-select/">select</a></b>(2) call may be used to determine when it is possible to send more data.</p> <h3>The flags argument</h3>
<p>The <i>flags</i> argument is the bitwise OR of zero or more of the following flags.</p>
<dl> 
<dt><b>MSG_CONFIRM</b> (since Linux 2.3.15)</dt> 
<dd>Tell the link layer that forward progress happened: you got a successful reply from the other side. If the link layer doesn't get this it will regularly reprobe the neighbor (e.g., via a unicast ARP). Valid only on <b>SOCK_DGRAM</b> and <b>SOCK_RAW</b> sockets and currently implemented only for IPv4 and IPv6. See <b><a href="/docs/linux/man/7-arp/">arp</a></b>(7) for details.</dd> 
<dt><b>MSG_DONTROUTE</b></dt> 
<dd>Don't use a gateway to send out the packet, send to hosts only on directly connected networks. This is usually used only by diagnostic or routing programs. This is defined only for protocol families that route; packet sockets don't.</dd> 
<dt><b>MSG_DONTWAIT</b> (since Linux 2.2)</dt> 
<dd>Enables nonblocking operation; if the operation would block, <b>EAGAIN</b> or <b>EWOULDBLOCK</b> is returned. This provides similar behavior to setting the <b>O_NONBLOCK</b> flag (via the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) <b>F_SETFL</b> operation), but differs in that <b>MSG_DONTWAIT</b> is a per-call option, whereas <b>O_NONBLOCK</b> is a setting on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)), which will affect all threads in the calling process as well as other processes that hold file descriptors referring to the same open file description.</dd> 
<dt><b>MSG_EOR</b> (since Linux 2.2)</dt> 
<dd>Terminates a record (when this notion is supported, as for sockets of type <b>SOCK_SEQPACKET</b>).</dd> 
<dt><b>MSG_MORE</b> (since Linux 2.4.4)</dt> 
<dd>The caller has more data to send. This flag is used with TCP sockets to obtain the same effect as the <b>TCP_CORK</b> socket option (see <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7)), with the difference that this flag can be set on a per-call basis.</dd>
<dd>Since Linux 2.6, this flag is also supported for UDP sockets, and informs the kernel to package all of the data sent in calls with this flag set into a single datagram which is transmitted only when a call is performed that does not specify this flag. (See also the <b>UDP_CORK</b> socket option described in <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7).)</dd></dl>
<dl> 
<dt><b>MSG_NOSIGNAL</b> (since Linux 2.2)</dt> 
<dd>Don't generate a <b>SIGPIPE</b> signal if the peer on a stream-oriented socket has closed the connection. The <b>EPIPE</b> error is still returned. This provides similar behavior to using <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) to ignore <b>SIGPIPE</b>, but, whereas <b>MSG_NOSIGNAL</b> is a per-call feature, ignoring <b>SIGPIPE</b> sets a process attribute that affects all threads in the process.</dd> 
<dt><b>MSG_OOB</b></dt> 
<dd>Sends <i>out-of-band</i> data on sockets that support this notion (e.g., of type <b>SOCK_STREAM</b>); the underlying protocol must also support <i>out-of-band</i> data.</dd> 
<dt><b>MSG_FASTOPEN</b> (since Linux 3.7)</dt> 
<dd>Attempts TCP Fast Open (RFC7413) and sends data in the SYN like a combination of <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) and <b><a href="/docs/linux/man/2-write/">write</a></b>(2), by performing an implicit <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) operation. It blocks until the data is buffered and the handshake has completed. For a non-blocking socket, it returns the number of bytes buffered and sent in the SYN packet. If the cookie is not available locally, it returns <b>EINPROGRESS</b>, and sends a SYN with a Fast Open cookie request automatically. The caller needs to write the data again when the socket is connected. On errors, it sets the same <i>errno</i> as <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) if the handshake fails. This flag requires enabling TCP Fast Open client support on sysctl <i>net.ipv4.tcp_fastopen</i>.</dd>
<dd>Refer to <b>TCP_FASTOPEN_CONNECT</b> socket option in <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) for an alternative approach.</dd></dl> <h3>sendmsg()</h3>
<p>The definition of the <i>msghdr</i> structure employed by <b>sendmsg</b>() is as follows:</p>

<pre>struct msghdr {
    void         *msg_name;       /* Optional address */
    socklen_t     msg_namelen;    /* Size of address */
    struct iovec *msg_iov;        /* Scatter/gather array */
    size_t        msg_iovlen;     /* # elements in msg_iov */
    void         *msg_control;    /* Ancillary data, see below */
    size_t        msg_controllen; /* Ancillary data buffer size */
    int           msg_flags;      /* Flags (unused) */
};
</pre><p>The <i>msg_name</i> field is used on an unconnected socket to specify the target address for a datagram. It points to a buffer containing the address; the <i>msg_namelen</i> field should be set to the size of the address. For a connected socket, these fields should be specified as NULL and 0, respectively.</p>
<p>The <i>msg_iov</i> and <i>msg_iovlen</i> fields specify scatter-gather locations, as for <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2).</p>
<p>You may send control information (ancillary data) using the <i>msg_control</i> and <i>msg_controllen</i> members. The maximum control buffer size the kernel can process is limited per socket by the value in <i>/proc/sys/net/core/optmem_max</i>; see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7). For further information on the use of ancillary data in various socket domains, see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) and <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p>
<p>The <i>msg_flags</i> field is ignored.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return the number of bytes sent. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>These are some standard errors generated by the socket layer. Additional errors may be generated and returned from the underlying protocol modules; see their respective manual pages.</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>(For UNIX domain sockets, which are identified by pathname) Write permission is denied on the destination socket file, or search permission is denied for one of the directories the path prefix. (See <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd>
<dd>(For UDP sockets) An attempt was made to send to a network/broadcast address as though it was a unicast address.</dd></dl>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The socket is marked nonblocking and the requested operation would block. POSIX.1-2001 allows either error to be returned for this case, and does not require these constants to have the same value, so a portable application should check for both possibilities.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>(Internet domain datagram sockets) The socket referred to by <i>sockfd</i> had not previously been bound to an address and, upon attempting to bind it to an ephemeral port, it was determined that all port numbers in the ephemeral port range are currently in use. See the discussion of <i>/proc/sys/net/ipv4/ip_local_port_range</i> in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</dd> 
<dt><b>EALREADY</b></dt> 
<dd>Another Fast Open is in progress.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>sockfd</i> is not a valid open file descriptor.</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>Connection reset by peer.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd>The socket is not connection-mode, and no peer address is set.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>An invalid user space address was specified for an argument.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal occurred before any data was transmitted; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid argument passed.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>The connection-mode socket was connected already but a recipient was specified. (Now either this error is returned, or the recipient specification is ignored.)</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>The socket type requires that message be sent atomically, and the size of the message to be sent made this impossible.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>The output queue for a network interface was full. This generally indicates that the interface has stopped sending, but may be caused by transient congestion. (Normally, this does not occur in Linux. Packets are just silently dropped when a device queue overflows.)</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>No memory available.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected, and no target has been given.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>Some bit in the <i>flags</i> argument is inappropriate for the socket type.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>The local end has been shut down on a connection oriented socket. In this case, the process will also receive a <b>SIGPIPE</b> unless <b>MSG_NOSIGNAL</b> is set.</dd>
</dl> <h2>VERSIONS</h2>
<p>According to POSIX.1-2001, the <i>msg_controllen</i> field of the <i>msghdr</i> structure should be typed as <i>socklen_t</i>, and the <i>msg_iovlen</i> field should be typed as <i>int</i>, but glibc currently types both as <i>size_t</i>.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p>
<p><b>MSG_CONFIRM</b> is a Linux extension.</p> <h2>HISTORY</h2>
<p>4.4BSD, SVr4, POSIX.1-2001. (first appeared in 4.2BSD).</p>
<p>POSIX.1-2001 describes only the <b>MSG_OOB</b> and <b>MSG_EOR</b> flags. POSIX.1-2008 adds a specification of <b>MSG_NOSIGNAL</b>.</p> <h2>NOTES</h2>
<p>See <b><a href="/docs/linux/man/2-sendmmsg/">sendmmsg</a></b>(2) for information about a Linux-specific system call that can be used to transmit multiple datagrams in a single call.</p> <h2>BUGS</h2>
<p>Linux may return <b>EPIPE</b> instead of <b>ENOTCONN</b>.</p> <h2>EXAMPLES</h2>
<p>An example of the use of <b>sendto</b>() is shown in <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-sendfile/">sendfile</a></b>(2), <b><a href="/docs/linux/man/2-sendmmsg/">sendmmsg</a></b>(2), <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-ipv6/">ipv6</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
