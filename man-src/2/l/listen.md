---

title: "listen(2)"
name: "listen"
section: "2"
letter: "l"
url: "/docs/linux/man/2-listen/"
description: "listen – listen for connections on a socket"
---

<p>listen – listen for connections on a socket</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int listen(int sockfd, int backlog);</code></pre><h2>DESCRIPTION</h2>
<p><b>listen</b>() marks the socket referred to by <i>sockfd</i> as a passive socket, that is, as a socket that will be used to accept incoming connection requests using <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2).</p>
<p>The <i>sockfd</i> argument is a file descriptor that refers to a socket of type <b>SOCK_STREAM</b> or <b>SOCK_SEQPACKET</b>.</p>
<p>The <i>backlog</i> argument defines the maximum length to which the queue of pending connections for <i>sockfd</i> may grow. If a connection request arrives when the queue is full, the client may receive an error with an indication of <b>ECONNREFUSED</b> or, if the underlying protocol supports retransmission, the request may be ignored so that a later reattempt at connection succeeds.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Another socket is already listening on the same port.</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>(Internet domain sockets) The socket referred to by <i>sockfd</i> had not previously been bound to an address and, upon attempting to bind it to an ephemeral port, it was determined that all port numbers in the ephemeral port range are currently in use. See the discussion of <i>/proc/sys/net/ipv4/ip_local_port_range</i> in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</dd> 
<dt><b>EBADF</b></dt> 
<dd>The argument <i>sockfd</i> is not a valid file descriptor.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The socket is not of a type that supports the <b>listen</b>() operation.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>4.2BSD, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>To accept connections, the following steps are performed:</p> <dl> 
<dt>(1)</dt> 
<dd>A socket is created with <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2).</dd> 
<dt>(2)</dt> 
<dd>The socket is bound to a local address using <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), so that other sockets may be <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2)ed to it.</dd> 
<dt>(3)</dt> 
<dd>A willingness to accept incoming connections and a queue limit for incoming connections are specified with <b>listen</b>().</dd> 
<dt>(4)</dt> 
<dd>Connections are accepted with <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2).</dd>
</dl> <p>The behavior of the <i>backlog</i> argument on TCP sockets changed with Linux 2.2. Now it specifies the queue length for <i>completely</i> established sockets waiting to be accepted, instead of the number of incomplete connection requests. The maximum length of the queue for incomplete sockets can be set using <i>/proc/sys/net/ipv4/tcp_max_syn_backlog</i>. When syncookies are enabled there is no logical maximum length and this setting is ignored. See <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7) for more information.</p>
<p>If the <i>backlog</i> argument is greater than the value in <i>/proc/sys/net/core/somaxconn</i>, then it is silently capped to that value. Since Linux 5.4, the default in this file is 4096; in earlier kernels, the default value is 128. Before Linux 2.4.25, this limit was a hard coded value, <b>SOMAXCONN</b>, with the value 128.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
