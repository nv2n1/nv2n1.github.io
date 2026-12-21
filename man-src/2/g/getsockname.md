---

title: "getsockname(2)"
name: "getsockname"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getsockname/"
description: "getsockname – get socket name"
---

<p>getsockname – get socket name</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int getsockname(int sockfd, struct sockaddr *restrict addr,
                socklen_t *restrict addrlen);</code></pre><h2>DESCRIPTION</h2>
<p><b>getsockname</b>() returns the current address to which the socket <i>sockfd</i> is bound, in the buffer pointed to by <i>addr</i>. The <i>addrlen</i> argument should be initialized to indicate the amount of space (in bytes) pointed to by <i>addr</i>. On return it contains the actual size of the socket address.</p>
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
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.2BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a></b>(3), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
