---
title: "send(3)"
name: "send"
section: "3"
letter: "s"
url: "/docs/linux/man/3-send/"
description: "send – send a message on a socket"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>send – send a message on a socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
ssize_t send(int socket, const void *buffer, size_t length, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>send</i>() function shall initiate transmission of a message from the specified socket to its peer. The <i>send</i>() function shall send a message only when the socket is connected. If the socket is a connectionless-mode socket, the message shall be sent to the pre-specified peer address.</p>
<p>The <i>send</i>() function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies the socket file descriptor.</dd> 
<dt><i>buffer</i></dt> 
<dd>Points to the buffer containing the message to send.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length of the message in bytes.</dd> 
<dt><i>flags</i></dt> 
<dd>Specifies the type of message transmission. Values of this argument are formed by logically OR'ing zero or more of the following flags:</dd>
</dl> <dl> 
<dt>MSG_EOR</dt> 
<dd>Terminates a record (if supported by the protocol).</dd> 
<dt>MSG_OOB</dt> 
<dd>Sends out-of-band data on sockets that support out-of-band communications. The significance and semantics of out-of-band data are protocol-specific.</dd> 
<dt>MSG_NOSIGNAL</dt> 
<dd>Requests not to send the SIGPIPE signal if an attempt to send is made on a stream-oriented socket that is no longer connected. The <b>[EPIPE]</b> error shall still be returned.</dd>
</dl> <p>The length of the message to be sent is specified by the <i>length</i> argument. If the message is too long to pass through the underlying protocol, <i>send</i>() shall fail and no data shall be transmitted.</p>
<p>Successful completion of a call to <i>send</i>() does not guarantee delivery of the message. A return value of -1 indicates only locally-detected errors.</p>
<p>If space is not available at the sending socket to hold the message to be transmitted, and the socket file descriptor does not have O_NONBLOCK set, <i>send</i>() shall block until space is available. If space is not available at the sending socket to hold the message to be transmitted, and the socket file descriptor does have O_NONBLOCK set, <i>send</i>() shall fail. The <i>select</i>() and <i>poll</i>() functions can be used to determine when it is possible to send more data.</p>
<p>The socket in use may require the process to have appropriate privileges to use the <i>send</i>() function.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>send</i>() shall return the number of bytes sent. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>send</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The socket's file descriptor is marked O_NONBLOCK and the requested operation would block.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>A connection was forcibly closed by a peer.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd>The socket is not connection-mode and no peer address is set.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal interrupted <i>send</i>() before any data was transmitted.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>The message is too large to be sent all at once, as the socket requires.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The <i>socket</i> argument is associated with a socket that does not support one or more of the values set in <i>flags</i>.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>The socket is shut down for writing, or the socket is connection-mode and is no longer connected. In the latter case, and if the socket is of type SOCK_STREAM or SOCK_SEQPACKET and the MSG_NOSIGNAL flag is not set, the SIGPIPE signal is generated to the calling thread.</dd>
</dl>
<p>The <i>send</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have appropriate privileges.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt><b>ENETDOWN</b></dt> 
<dd>The local network interface used to reach the destination is down.</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>No route to the network is present.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to perform the operation.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>If the <i>socket</i> argument refers to a connection-mode socket, the <i>send</i>() function is equivalent to <i>sendto</i>() (with any value for the <i>dest_addr</i> and <i>dest_len</i> arguments, as they are ignored in this case). If the <i>socket</i> argument refers to a socket and the <i>flags</i> argument is 0, the <i>send</i>() function is equivalent to <i>write</i>().</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>connect</i>()</i>, <i><i>getsockopt</i>()</i>, <i><i>poll</i>()</i>, <i><i>pselect</i>()</i>, <i><i>recv</i>()</i>, <i><i>recvfrom</i>()</i>, <i><i>recvmsg</i>()</i>, <i><i>sendmsg</i>()</i>, <i><i>sendto</i>()</i>, <i><i>setsockopt</i>()</i>, <i><i>shutdown</i>()</i>, <i><i>socket</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
