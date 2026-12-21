---

title: "getpeername(2)"
name: "getpeername"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getpeername/"
description: "getpeername – get name of connected peer socket"
---

<p>getpeername – get name of connected peer socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int getpeername(int sockfd, struct sockaddr *restrict addr,
                socklen_t *restrict addrlen);</code></pre><h2>DESCRIPTION</h2>
<p><b>getpeername</b>() returns the address of the peer connected to the socket <i>sockfd</i>, in the buffer pointed to by <i>addr</i>. The <i>addrlen</i> argument should be initialized to indicate the amount of space pointed to by <i>addr</i>. On return it contains the actual size of the name returned (in bytes). The name is truncated if the buffer provided is too small.</p>
<p>The returned address is truncated if the buffer provided is too small; in this case, <i>addrlen</i> will return a value greater than was supplied to the call.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The argument <i>sockfd</i> is not a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The <i>addr</i> argument points to memory not in a valid part of the process address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>addrlen</i> is invalid (e.g., is negative).</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to perform the operation.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.4BSD (first appeared in 4.2BSD).</p> <h2>NOTES</h2>
<p>For stream sockets, once a <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) has been performed, either socket can call <b>getpeername</b>() to obtain the address of the peer socket. On the other hand, datagram sockets are connectionless. Calling <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) on a datagram socket merely sets the peer address for outgoing datagrams sent with <b><a href="/docs/linux/man/2-write/">write</a></b>(2) or <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2). The caller of <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) can use <b>getpeername</b>() to obtain the peer address that it earlier set for the socket. However, the peer socket is unaware of this information, and calling <b>getpeername</b>() on the peer socket will return no useful information (unless a <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2) call was also executed on the peer). Note also that the receiver of a datagram can obtain the address of the sender when using <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
