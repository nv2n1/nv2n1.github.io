---

title: "connect(2)"
name: "connect"
section: "2"
letter: "c"
url: "/docs/linux/man/2-connect/"
description: "connect – initiate a connection on a socket"
---

<p>connect – initiate a connection on a socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int connect(int sockfd, const struct sockaddr *addr,
            socklen_t addrlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>connect</b>() system call connects the socket referred to by the file descriptor <i>sockfd</i> to the address specified by <i>addr</i>. The <i>addrlen</i> argument specifies the size of <i>addr</i>. The format of the address in <i>addr</i> is determined by the address space of the socket <i>sockfd</i>; see <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) for further details.</p>
<p>If the socket <i>sockfd</i> is of type <b>SOCK_DGRAM</b>, then <i>addr</i> is the address to which datagrams are sent by default, and the only address from which datagrams are received. If the socket is of type <b>SOCK_STREAM</b> or <b>SOCK_SEQPACKET</b>, this call attempts to make a connection to the socket that is bound to the address specified by <i>addr</i>.</p>
<p>Some protocol sockets (e.g., UNIX domain stream sockets) may successfully <b>connect</b>() only once.</p>
<p>Some protocol sockets (e.g., datagram sockets in the UNIX and Internet domains) may use <b>connect</b>() multiple times to change their association.</p>
<p>Some protocol sockets (e.g., TCP sockets as well as datagram sockets in the UNIX and Internet domains) may dissolve the association by connecting to an address with the <i>sa_family</i> member of <i>sockaddr</i> set to <b>AF_UNSPEC</b>; thereafter, the socket can be connected to another address. (<b>AF_UNSPEC</b> is supported since Linux 2.2.)</p> <h2>RETURN VALUE</h2>
<p>If the connection or binding succeeds, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The following are general socket errors only. There may be other domain-specific error codes.</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>For UNIX domain sockets, which are identified by pathname: Write permission is denied on the socket file, or search permission is denied for one of the directories in the path prefix. (See also <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7).)</dd> 
<dt><b>EACCES</b></dt> 
 
<dt><b>EPERM</b></dt> 
<dd>The user tried to connect to a broadcast address without having the socket broadcast flag enabled or the connection request failed because of a local firewall rule.</dd> 
<dt><b>EACCES</b></dt> 
<dd>It can also be returned if an SELinux policy denied a connection (for example, if there is a policy saying that an HTTP proxy can only connect to ports associated with HTTP servers, and the proxy tries to connect to a different port).</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Local address is already in use.</dd> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>(Internet domain sockets) The socket referred to by <i>sockfd</i> had not previously been bound to an address and, upon attempting to bind it to an ephemeral port, it was determined that all port numbers in the ephemeral port range are currently in use. See the discussion of <i>/proc/sys/net/ipv4/ip_local_port_range</i> in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The passed address didn't have the correct address family in its <i>sa_family</i> field.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>For nonblocking UNIX domain sockets, the socket is nonblocking, and the connection cannot be completed immediately. For other socket families, there are insufficient entries in the routing cache.</dd> 
<dt><b>EALREADY</b></dt> 
<dd>The socket is nonblocking and a previous connection attempt has not yet been completed.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>sockfd</i> is not a valid open file descriptor.</dd> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>A <b>connect</b>() on a stream socket found no one listening on the remote address.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The socket structure address is outside the user's address space.</dd> 
<dt><b>EINPROGRESS</b></dt> 
<dd>The socket is nonblocking and the connection cannot be completed immediately. (UNIX domain sockets failed with <b>EAGAIN</b> instead.) It is possible to <b><a href="/docs/linux/man/2-select/">select</a></b>(2) or <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) for completion by selecting the socket for writing. After <b><a href="/docs/linux/man/2-select/">select</a></b>(2) indicates writability, use <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) to read the <b>SO_ERROR</b> option at level <b>SOL_SOCKET</b> to determine whether <b>connect</b>() completed successfully (<b>SO_ERROR</b> is zero) or unsuccessfully (<b>SO_ERROR</b> is one of the usual error codes listed here, explaining the reason for the failure).</dd> 
<dt><b>EINTR</b></dt> 
<dd>The system call was interrupted by a signal that was caught; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EISCONN</b></dt> 
<dd>The socket is already connected.</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>Network is unreachable.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd> 
<dt><b>EPROTOTYPE</b></dt> 
<dd>The socket type does not support the requested communications protocol. This error can occur, for example, on an attempt to connect a UNIX domain datagram socket to a stream socket.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>Timeout while attempting connection. The server may be too busy to accept new connections. Note that for IP sockets the timeout may be very long when syncookies are enabled on the server.</dd>
</dl> <h2>VERSIONS</h2>
<p>Portable programs must ensure that <i>addr.sun_path</i> is a null-terminated string for <b>AF_UNIX</b> sockets.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.2BSD.</p> <h2>NOTES</h2>
<p>If <b>connect</b>() fails, consider the state of the socket as unspecified. Portable applications should close the socket and create a new one for reconnecting.</p> <h2>EXAMPLES</h2>
<p>An example of the use of <b>connect</b>() is shown in <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
