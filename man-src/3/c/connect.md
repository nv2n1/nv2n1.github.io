---
title: "connect(3)"
name: "connect"
section: "3"
letter: "c"
url: "/docs/linux/man/3-connect/"
description: "connect – connect a socket"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>connect – connect a socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int connect(int socket, const struct sockaddr *address,
    socklen_t address_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>connect</i>() function shall attempt to make a connection on a connection-mode socket or to set or reset the peer address of a connectionless-mode socket. The function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies the file descriptor associated with the socket.</dd> 
<dt><i>address</i></dt> 
<dd>Points to a <b>sockaddr</b> structure containing the peer address. The length and format of the address depend on the address family of the socket.</dd> 
<dt><i>address_len</i></dt> 
<dd>Specifies the length of the <b>sockaddr</b> structure pointed to by the <i>address</i> argument.</dd>
</dl>
<p>If the socket has not already been bound to a local address, <i>connect</i>() shall bind it to an address which, unless the socket's address family is AF_UNIX, is an unused local address.</p>
<p>If the initiating socket is not connection-mode, then <i>connect</i>() shall set the socket's peer address, and no connection is made. For SOCK_DGRAM sockets, the peer address identifies where all datagrams are sent on subsequent <i>send</i>() functions, and limits the remote sender for subsequent <i>recv</i>() functions. If the <i>sa_family</i> member of <i>address</i> is AF_UNSPEC, the socket's peer address shall be reset. Note that despite no connection being made, the term ``connected'' is used to describe a connectionless-mode socket for which a peer address has been set.</p>
<p>If the initiating socket is connection-mode, then <i>connect</i>() shall attempt to establish a connection to the address specified by the <i>address</i> argument. If the connection cannot be established immediately and O_NONBLOCK is not set for the file descriptor for the socket, <i>connect</i>() shall block for up to an unspecified timeout interval until the connection is established. If the timeout interval expires before the connection is established, <i>connect</i>() shall fail and the connection attempt shall be aborted. If <i>connect</i>() is interrupted by a signal that is caught while blocked waiting to establish a connection, <i>connect</i>() shall fail and set <i>errno</i> to <b>[EINTR]</b>, but the connection request shall not be aborted, and the connection shall be established asynchronously.</p>
<p>If the connection cannot be established immediately and O_NONBLOCK is set for the file descriptor for the socket, <i>connect</i>() shall fail and set <i>errno</i> to <b>[EINPROGRESS]</b>, but the connection request shall not be aborted, and the connection shall be established asynchronously. Subsequent calls to <i>connect</i>() for the same socket, before the connection is established, shall fail and set <i>errno</i> to <b>[EALREADY]</b>.</p>
<p>When the connection has been established asynchronously, <i>pselect</i>(), <i>select</i>(), and <i>poll</i>() shall indicate that the file descriptor for the socket is ready for writing.</p>
<p>The socket in use may require the process to have appropriate privileges to use the <i>connect</i>() function.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>connect</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>connect</i>() function shall fail if:</p>
<dl> 
<dt><b>EADDRNOTAVAIL</b></dt> 
<dd>The specified address is not available from the local machine.</dd> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The specified address is not a valid address for the address family of the specified socket.</dd> 
<dt><b>EALREADY</b></dt> 
<dd>A connection request is already in progress for the specified socket.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>ECONNREFUSED</b></dt> 
<dd>The target address was not listening for connections or refused the connection request.</dd> 
<dt><b>EINPROGRESS</b></dt> 
<dd>O_NONBLOCK is set for the file descriptor for the socket and the connection cannot be immediately established; the connection shall be established asynchronously.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The attempt to establish a connection was interrupted by delivery of a signal that was caught; the connection shall be established asynchronously.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>The specified socket is connection-mode and is already connected.</dd> 
<dt><b>ENETUNREACH</b></dt> 
<dd>No route to the network is present.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EPROTOTYPE</b></dt> 
<dd>The specified address has a different type than the socket bound to the specified peer address.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>The attempt to connect timed out before a connection was made.</dd>
</dl>
<p>If the address family of the socket is AF_UNIX, then <i>connect</i>() shall fail if:</p>
<dl> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to the file system.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the pathname in <i>address</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of the pathname does not name an existing file or the pathname is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of the pathname in <i>address</i> names an existing file that is neither a directory nor a symbolic link to a directory, or the pathname in <i>address</i> contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd>
</dl>
<p>The <i>connect</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for a component of the path prefix; or write access to the named socket is denied.</dd> 
<dt><b>EADDRINUSE</b></dt> 
<dd>Attempt to establish a connection that uses addresses that are already in use.</dd> 
<dt><b>ECONNRESET</b></dt> 
<dd>Remote host reset the connection request.</dd> 
<dt><b>EHOSTUNREACH</b></dt> 
<dd>The destination host cannot be reached (probably because the host is down or a remote router cannot reach it).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>address_len</i> argument is not a valid length for the address family; or invalid address family in the <b>sockaddr</b> structure.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the pathname in <i>address</i>.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd> 
<dt><b>ENETDOWN</b></dt> 
<dd>The local network interface used to reach the destination is down.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>No buffer space is available.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The socket is listening and cannot be connected.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>If <i>connect</i>() fails, the state of the socket is unspecified. Conforming applications should close the file descriptor and create a new socket before attempting to reconnect.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>accept</i>()</i>, <i><i>bind</i>()</i>, <i><i>close</i>()</i>, <i><i>getsockname</i>()</i>, <i><i>poll</i>()</i>, <i><i>pselect</i>()</i>, <i><i>send</i>()</i>, <i><i>shutdown</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
