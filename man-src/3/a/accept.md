---

title: "accept(3)"
name: "accept"
section: "3"
letter: "a"
url: "/docs/linux/man/3-accept/"
description: "accept – accept a new connection on a socket"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>accept – accept a new connection on a socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int accept(int socket, struct sockaddr *restrict address,
    socklen_t *restrict address_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>accept</i>() function shall extract the first connection on the queue of pending connections, create a new socket with the same socket type protocol and address family as the specified socket, and allocate a new file descriptor for that socket. The file descriptor shall be allocated as described in <i>Section 2.14</i>, <i>File Descriptor Allocation</i>.</p>
<p>The <i>accept</i>() function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies a socket that was created with <i>socket</i>(), has been bound to an address with <i>bind</i>(), and has issued a successful call to <i>listen</i>().</dd> 
<dt><i>address</i></dt> 
<dd>Either a null pointer, or a pointer to a <b>sockaddr</b> structure where the address of the connecting socket shall be returned.</dd> 
<dt><i>address_len</i></dt> 
<dd>Either a null pointer, if <i>address</i> is a null pointer, or a pointer to a <b>socklen_t</b> object which on input specifies the length of the supplied <b>sockaddr</b> structure, and on output specifies the length of the stored address.</dd>
</dl>
<p>If <i>address</i> is not a null pointer, the address of the peer for the accepted connection shall be stored in the <b>sockaddr</b> structure pointed to by <i>address</i>, and the length of this address shall be stored in the object pointed to by <i>address_len</i>.</p>
<p>If the actual length of the address is greater than the length of the supplied <b>sockaddr</b> structure, the stored address shall be truncated.</p>
<p>If the protocol permits connections by unbound clients, and the peer is not bound, then the value stored in the object pointed to by <i>address</i> is unspecified.</p>
<p>If the listen queue is empty of connection requests and O_NONBLOCK is not set on the file descriptor for the socket, <i>accept</i>() shall block until a connection is present. If the <i>listen</i>() queue is empty of connection requests and O_NONBLOCK is set on the file descriptor for the socket, <i>accept</i>() shall fail and set <i>errno</i> to <b>[EAGAIN]</b> or <b>[EWOULDBLOCK]</b>.</p>
<p>The accepted socket cannot itself accept more connections. The original socket remains open and can accept more connections.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>accept</i>() shall return the non-negative file descriptor of the accepted socket. Otherwise, -1 shall be returned, <i>errno</i> shall be set to indicate the error, and any object pointed to by <i>address_len</i> shall remain unchanged.</p> <h2>ERRORS</h2>
<p>The <i>accept</i>() function shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b> or <b>EWOULDBLOCK</b></dt> 
<dd>O_NONBLOCK is set for the socket file descriptor and no connections are present to be accepted.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>ECONNABORTED</b></dt> 
<dd>A connection has been aborted.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>accept</i>() function was interrupted by a signal that was caught before a valid connection arrived.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>socket</i> is not accepting connections.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>All file descriptors available to the process are currently open.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The maximum number of file descriptors in the system are already open.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>No buffer space is available.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory available to complete the operation.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The socket type of the specified socket does not support accepting connections.</dd>
</dl>
<p>The <i>accept</i>() function may fail if:</p>
<dl> 
<dt><b>EPROTO</b></dt> 
<dd>A protocol error has occurred; for example, the STREAMS protocol stack has not been initialized.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>When a connection is available, <i>select</i>() indicates that the file descriptor for the socket is ready for reading.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>File Descriptor Allocation</i>, <i><i>bind</i>()</i>, <i><i>connect</i>()</i>, <i><i>listen</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
