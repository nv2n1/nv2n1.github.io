---

title: "accept4(2)"
name: "accept4"
section: "2"
letter: "a"
url: "/docs/linux/man/2-accept4/"
description: "accept, accept4 – accept a connection on a socket"
---

<p>accept, accept4 – accept a connection on a socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int accept(int sockfd, struct sockaddr *_Nullable restrict addr,
           socklen_t *_Nullable restrict addrlen);
#define _GNU_SOURCE             /* See feature_test_macros(7) */
#include &lt;sys/socket.h&gt;
int accept4(int sockfd, struct sockaddr *_Nullable restrict addr,
           socklen_t *_Nullable restrict addrlen, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>accept</b>() system call is used with connection-based socket types (<b>SOCK_STREAM</b>, <b>SOCK_SEQPACKET</b>). It extracts the first connection request on the queue of pending connections for the listening socket, <i>sockfd</i>, creates a new connected socket, and returns a new file descriptor referring to that socket. The newly created socket is not in the listening state. The original socket <i>sockfd</i> is unaffected by this call.</p>
<p>The argument <i>sockfd</i> is a socket that has been created with <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), bound to a local address with <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), and is listening for connections after a <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2).</p>
<p>The argument <i>addr</i> is a pointer to a <i>sockaddr</i> structure. This structure is filled in with the address of the peer socket, as known to the communications layer. The exact format of the address returned <i>addr</i> is determined by the socket's address family (see <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2) and the respective protocol man pages). When <i>addr</i> is NULL, nothing is filled in; in this case, <i>addrlen</i> is not used, and should also be NULL.</p>
<p>The <i>addrlen</i> argument is a value-result argument: the caller must initialize it to contain the size (in bytes) of the structure pointed to by <i>addr</i>; on return it will contain the actual size of the peer address.</p>
<p>The returned address is truncated if the buffer provided is too small; in this case, <i>addrlen</i> will return a value greater than was supplied to the call.</p>
<p>If no pending connections are present on the queue, and the socket is not marked as nonblocking, <b>accept</b>() blocks the caller until a connection is present. If the socket is marked nonblocking and no pending connections are present on the queue, <b>accept</b>() fails with the error <b>EAGAIN</b> or <b>EWOULDBLOCK</b>.</p>
<p>In order to be notified of incoming connections on a socket, you can use <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). A readable event will be delivered when a new connection is attempted and you may then call <b>accept</b>() to get a socket for that connection. Alternatively, you can set the socket to deliver <b>SIGIO</b> when activity occurs on a socket; see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) for details.</p>
<p>If <i>flags</i> is 0, then <b>accept4</b>() is the same as <b>accept</b>(). The following values can be bitwise ORed in <i>flags</i> to obtain different behavior:</p>
<dl> 
<dt><b>SOCK_NONBLOCK</b></dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the new file descriptor. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>SOCK_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these system calls return a file descriptor for the accepted socket (a nonnegative integer). On error, -1 is returned, <i>errno</i> is set to indicate the error, and <i>addrlen</i> is left unchanged.</p> <h3>Error handling</h3>
<p>Linux <b>accept</b>() (and <b>accept4</b>()) passes already-pending network errors on the new socket as an error code from <b>accept</b>(). This behavior differs from other BSD socket implementations. For reliable operation the application should detect the network errors defined for the protocol after <b>accept</b>() and treat them like <b>EAGAIN</b> by retrying. In the case of TCP/IP, these are <b>ENETDOWN</b>, <b>EPROTO</b>, <b>ENOPROTOOPT</b>, <b>EHOSTDOWN</b>, <b>ENONET</b>, <b>EHOSTUNREACH</b>, <b>EOPNOTSUPP</b>, and <b>ENETUNREACH</b>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The socket is marked nonblocking and no connections are present to be accepted. POSIX.1-2001 and POSIX.1-2008 allow either error to be returned for this case, and do not require these constants to have the same value, so a portable application should check for both possibilities.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>sockfd</i> is not an open file descriptor.</dd> 
<dt><b>ECONNABORTED</b></dt> 
<dd>A connection has been aborted.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The <i>addr</i> argument is not in a writable part of the user address space.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The system call was interrupted by a signal that was caught before a valid connection arrived; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Socket is not listening for connections, or <i>addrlen</i> is invalid (e.g., is negative).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>accept4</b>()) invalid value in <i>flags</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOBUFS</b></dt> 
 
<dt><b>ENOMEM</b></dt> 
<dd>Not enough free memory. This often means that the memory allocation is limited by the socket buffer limits, not by the system memory.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The referenced socket is not of type <b>SOCK_STREAM</b>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Firewall rules forbid connection.</dd> 
<dt><b>EPROTO</b></dt> 
<dd>Protocol error.</dd>
</dl>
<p>In addition, network errors for the new socket and as defined for the protocol may be returned. Various Linux kernels can return other errors such as <b>ENOSR</b>, <b>ESOCKTNOSUPPORT</b>, <b>EPROTONOSUPPORT</b>, <b>ETIMEDOUT</b>. The value <b>ERESTARTSYS</b> may be seen during a trace.</p> <h2>VERSIONS</h2>
<p>On Linux, the new socket returned by <b>accept</b>() does <i>not</i> inherit file status flags such as <b>O_NONBLOCK</b> and <b>O_ASYNC</b> from the listening socket. This behavior differs from the canonical BSD sockets implementation. Portable programs should not rely on inheritance or noninheritance of file status flags and always explicitly set all required flags on the socket returned from <b>accept</b>().</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>accept</b>()</dt> 
<dd>POSIX.1-2001, SVr4, 4.4BSD (<b>accept</b>() first appeared in 4.2BSD).</dd> 
<dt><b>accept4</b>()</dt> 
<dd>POSIX.1-2024. Linux 2.6.28, glibc 2.10.</dd>
</dl> <h2>NOTES</h2>
<p>There may not always be a connection waiting after a <b>SIGIO</b> is delivered or <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) return a readability event because the connection might have been removed by an asynchronous network error or another thread before <b>accept</b>() is called. If this happens, then the call will block waiting for the next connection to arrive. To ensure that <b>accept</b>() never blocks, the passed socket <i>sockfd</i> needs to have the <b>O_NONBLOCK</b> flag set (see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)).</p>
<p>For certain protocols which require an explicit confirmation, such as DECnet, <b>accept</b>() can be thought of as merely dequeuing the next connection request and not implying confirmation. Confirmation can be implied by a normal read or write on the new file descriptor, and rejection can be implied by closing the new socket. Currently, only DECnet has these semantics on Linux.</p> <h3>The socklen_t type</h3>
<p>In the original BSD sockets implementation (and on other older systems) the third argument of <b>accept</b>() was declared as an <i>int *</i>. A POSIX.1g draft standard wanted to change it into a <i>size_t *</i>; later POSIX standards and glibc 2.x have <i>socklen_t * </i>.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
