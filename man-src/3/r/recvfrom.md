---
title: "recvfrom(3)"
name: "recvfrom"
section: "3"
letter: "r"
url: "/docs/linux/man/3-recvfrom/"
description: "recvfrom – receive a message from a socket"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>recvfrom – receive a message from a socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
ssize_t recvfrom(int socket, void *restrict buffer, size_t length,
    int flags, struct sockaddr *restrict address,
    socklen_t *restrict address_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>recvfrom</i>() function shall receive a message from a connection-mode or connectionless-mode socket. It is normally used with connectionless-mode sockets because it permits the application to retrieve the source address of received data.</p>
<p>The <i>recvfrom</i>() function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies the socket file descriptor.</dd> 
<dt><i>buffer</i></dt> 
<dd>Points to the buffer where the message should be stored.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length in bytes of the buffer pointed to by the <i>buffer</i> argument.</dd> 
<dt><i>flags</i></dt> 
<dd>Specifies the type of message reception. Values of this argument are formed by logically OR'ing zero or more of the following values:</dd>
</dl> <dl> 
<dt>MSG_PEEK</dt> 
<dd>Peeks at an incoming message. The data is treated as unread and the next <i>recvfrom</i>() or similar function shall still return this data.</dd> 
<dt>MSG_OOB</dt> 
<dd>Requests out-of-band data. The significance and semantics of out-of-band data are protocol-specific.</dd> 
<dt>MSG_WAITALL</dt> 
<dd>On SOCK_STREAM sockets this requests that the function block until the full amount of data can be returned. The function may return the smaller amount of data if the socket is a message-based socket, if a signal is caught, if the connection is terminated, if MSG_PEEK was specified, or if an error is pending for the socket.</dd>
</dl> <dl> 
<dt><i>address</i></dt> 
<dd>A null pointer, or points to a <b>sockaddr</b> structure in which the sending address is to be stored. The length and format of the address depend on the address family of the socket.</dd> 
<dt><i>address_len</i></dt> 
<dd>Either a null pointer, if <i>address</i> is a null pointer, or a pointer to a <b>socklen_t</b> object which on input specifies the length of the supplied <b>sockaddr</b> structure, and on output specifies the length of the stored address.</dd>
</dl>
<p>The <i>recvfrom</i>() function shall return the length of the message written to the buffer pointed to by the <i>buffer</i> argument. For message-based sockets, such as SOCK_RAW, SOCK_DGRAM, and SOCK_SEQPACKET, the entire message shall be read in a single operation. If a message is too long to fit in the supplied buffer, and MSG_PEEK is not set in the <i>flags</i> argument, the excess bytes shall be discarded. For stream-based sockets, such as SOCK_STREAM, message boundaries shall be ignored. In this case, data shall be returned to the user as soon as it becomes available, and no data shall be discarded.</p>
<p>If the MSG_WAITALL flag is not set, data shall be returned only up to the end of the first message.</p>
<p>Not all protocols provide the source address for messages. If the <i>address</i> argument is not a null pointer and the protocol provides the source address of messages, the source address of the received message shall be stored in the <b>sockaddr</b> structure pointed to by the <i>address</i> argument, and the length of this address shall be stored in the object pointed to by the <i>address_len</i> argument.</p>
<p>If the actual length of the address is greater than the length of the supplied <b>sockaddr</b> structure, the stored address shall be truncated.</p>
<p>If the <i>address</i> argument is not a null pointer and the protocol does not provide the source address of messages, the value stored in the object pointed to by <i>address</i> is unspecified.</p>
<p>If no messages are available at the socket and O_NONBLOCK is not set on the socket's file descriptor, <i>recvfrom</i>() shall block until a message arrives. If no messages are available at the socket and O_NONBLOCK is set on the socket's file descriptor, <i>recvfrom</i>() shall fail and set <i>errno</i> to <b>[EAGAIN]</b> or <b>[EWOULDBLOCK]</b>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>recvfrom</i>() shall return the length of the message in bytes. If no messages are available to be received and the peer has performed an orderly shutdown, <i>recvfrom</i>() shall return 0. Otherwise, the function shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>recvfrom</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The socket's file descriptor is marked O_NONBLOCK and no data is waiting to be received; or MSG_OOB is set and no out-of-band data is available and either the socket's file descriptor is marked O_NONBLOCK or the socket does not support blocking to await out-of-band data.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>A connection was forcibly closed by a peer.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal interrupted <i>recvfrom</i>() before any data was available.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The MSG_OOB flag is set and no out-of-band data is available.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>A receive is attempted on a connection-mode socket that is not connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The specified flags are not supported for this socket type.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The connection timed out during connection establishment, or due to a transmission timeout on active connection.</dd>
</dl>
<p>The <i>recvfrom</i>() function may fail if:</p>
<dl> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to perform the operation.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available to fulfill the request.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>select</i>() and <i>poll</i>() functions can be used to determine when data is available to be received.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>poll</i>()</i>, <i><i>pselect</i>()</i>, <i><i>read</i>()</i>, <i><i>recv</i>()</i>, <i><i>recvmsg</i>()</i>, <i><i>send</i>()</i>, <i><i>sendmsg</i>()</i>, <i><i>sendto</i>()</i>, <i><i>shutdown</i>()</i>, <i><i>socket</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
