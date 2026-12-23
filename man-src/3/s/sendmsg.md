---
title: "sendmsg(3)"
name: "sendmsg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendmsg/"
description: "sendmsg – send a message on a socket using a message structure"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sendmsg – send a message on a socket using a message structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
ssize_t sendmsg(int socket, const struct msghdr *message, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sendmsg</i>() function shall send a message through a connection-mode or connectionless-mode socket. If the socket is a connectionless-mode socket, the message shall be sent to the address specified by <b>msghdr</b> if no pre-specified peer address has been set. If a peer address has been pre-specified, either the message shall be sent to the address specified in <b>msghdr</b> (overriding the pre-specified peer address), or the function shall return -1 and set <i>errno</i> to <b>[EISCONN]</b>. If the socket is connection-mode, the destination address in <b>msghdr</b> shall be ignored.</p>
<p>The <i>sendmsg</i>() function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies the socket file descriptor.</dd> 
<dt><i>message</i></dt> 
<dd>Points to a <b>msghdr</b> structure, containing both the destination address and the buffers for the outgoing message. The length and format of the address depend on the address family of the socket. The <i>msg_flags</i> member is ignored.</dd> 
<dt><i>flags</i></dt> 
<dd>Specifies the type of message transmission. The application may specify 0 or the following flag:</dd>
</dl> <dl> 
<dt>MSG_EOR</dt> 
<dd>Terminates a record (if supported by the protocol).</dd> 
<dt>MSG_OOB</dt> 
<dd>Sends out-of-band data on sockets that support out-of-bound data. The significance and semantics of out-of-band data are protocol-specific.</dd> 
<dt>MSG_NOSIGNAL</dt> 
<dd>Requests not to send the SIGPIPE signal if an attempt to send is made on a stream-oriented socket that is no longer connected. The <b>[EPIPE]</b> error shall still be returned.</dd>
</dl> <p>The <i>msg_iov</i> and <i>msg_iovlen</i> fields of <i>message</i> specify zero or more buffers containing the data to be sent. <i>msg_iov</i> points to an array of <b>iovec</b> structures; <i>msg_iovlen</i> shall be set to the dimension of this array. In each <b>iovec</b> structure, the <i>iov_base</i> field specifies a storage area and the <i>iov_len</i> field gives its size in bytes. Some of these sizes can be zero. The data from each storage area indicated by <i>msg_iov</i> is sent in turn.</p>
<p>Successful completion of a call to <i>sendmsg</i>() does not guarantee delivery of the message. A return value of -1 indicates only locally-detected errors.</p>
<p>If space is not available at the sending socket to hold the message to be transmitted and the socket file descriptor does not have O_NONBLOCK set, the <i>sendmsg</i>() function shall block until space is available. If space is not available at the sending socket to hold the message to be transmitted and the socket file descriptor does have O_NONBLOCK set, the <i>sendmsg</i>() function shall fail.</p>
<p>If the socket protocol supports broadcast and the specified address is a broadcast address for the socket protocol, <i>sendmsg</i>() shall fail if the SO_BROADCAST option is not set for the socket.</p>
<p>The socket in use may require the process to have appropriate privileges to use the <i>sendmsg</i>() function.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>sendmsg</i>() shall return the number of bytes sent. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>sendmsg</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>The socket's file descriptor is marked O_NONBLOCK and the requested operation would block.</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>Addresses in the specified address family cannot be used with this socket.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>A connection was forcibly closed by a peer.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal interrupted <i>sendmsg</i>() before any data was transmitted.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The sum of the <i>iov_len</i> values overflows an <b>ssize_t</b>.</dd> 
<dt><b>EMSGSIZE</b></dt> 
<dd>The message is too large to be sent all at once (as the socket requires), or the <i>msg_iovlen</i> member of the <b>msghdr</b> structure pointed to by <i>message</i> is less than or equal to 0 or is greater than {IOV_MAX}.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is connection-mode but is not connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The <i>socket</i> argument is associated with a socket that does not support one or more of the values set in <i>flags</i>.</dd> 
<dt><b>EPIPE</b></dt> 
<dd>The socket is shut down for writing, or the socket is connection-mode and is no longer connected. In the latter case, and if the socket is of type SOCK_STREAM or SOCK_SEQPACKET and the MSG_NOSIGNAL flag is not set, the SIGPIPE signal is generated to the calling thread.</dd>
</dl>
<p>If the address family of the socket is AF_UNIX, then <i>sendmsg</i>() shall fail if:</p>
<dl> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the pathname in the socket address.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of the pathname does not name an existing file or the path name is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of the pathname in the socket address names an existing file that is neither a directory nor a symbolic link to a directory, or the pathname in the socket address contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd>
</dl>
<p>The <i>sendmsg</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for a component of the path prefix; or write access to the named socket is denied.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd>The socket is not connection-mode and does not have its peer address set, and no destination address was specified.</dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>The destination host cannot be reached (probably because the host is down or a remote router cannot reach it).</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>A destination address was specified and the socket is already connected.</dd> 
<dt><b>ENETDOWN</b></dt> 
<dd>The local network interface used to reach the destination is down.</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>No route to the network is present.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to perform the operation.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available to fulfill the request.</dd>
</dl>
<p>If the address family of the socket is AF_UNIX, then <i>sendmsg</i>() may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the pathname in the socket address.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>Done.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>select</i>() and <i>poll</i>() functions can be used to determine when it is possible to send more data.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>getsockopt</i>()</i>, <i><i>poll</i>()</i>, <i><i>pselect</i>()</i>, <i><i>recv</i>()</i>, <i><i>recvfrom</i>()</i>, <i><i>recvmsg</i>()</i>, <i><i>send</i>()</i>, <i><i>sendto</i>()</i>, <i><i>setsockopt</i>()</i>, <i><i>shutdown</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
