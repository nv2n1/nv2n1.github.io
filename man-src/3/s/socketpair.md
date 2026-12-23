---
title: "socketpair(3)"
name: "socketpair"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socketpair/"
description: "socketpair – create a pair of connected sockets"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>socketpair – create a pair of connected sockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int socketpair(int domain, int type, int protocol,
    int socket_vector[2]);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>socketpair</i>() function shall create an unbound pair of connected sockets in a specified <i>domain</i>, of a specified <i>type</i>, under the protocol optionally specified by the <i>protocol</i> argument. The two sockets shall be identical. The file descriptors used in referencing the created sockets shall be returned in <i>socket_vector</i>[0] and <i>socket_vector</i>[1]. The file descriptors shall be allocated as described in <i>Section 2.14</i>, <i>File Descriptor Allocation</i>.</p>
<p>The <i>socketpair</i>() function takes the following arguments:</p>
<dl> 
<dt><i>domain</i></dt> 
<dd>Specifies the communications domain in which the sockets are to be created.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of sockets to be created.</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies a particular protocol to be used with the sockets. Specifying a <i>protocol</i> of 0 causes <i>socketpair</i>() to use an unspecified default protocol appropriate for the requested socket type.</dd> 
<dt><i>socket_vector</i></dt> 
<dd>Specifies a 2-integer array to hold the file descriptors of the created socket pair.</dd>
</dl>
<p>The <i>type</i> argument specifies the socket type, which determines the semantics of communications over the socket. The following socket types are defined; implementations may specify additional socket types:</p>
<dl> 
<dt>SOCK_STREAM</dt> 
<dd>Provides sequenced, reliable, bidirectional, connection-mode byte streams, and may provide a transmission mechanism for out-of-band data.</dd> 
<dt>SOCK_DGRAM</dt> 
<dd>Provides datagrams, which are connectionless-mode, unreliable messages of fixed maximum length.</dd> 
<dt>SOCK_SEQPACKET</dt> 
<dd>Provides sequenced, reliable, bidirectional, connection-mode transmission paths for records. A record can be sent using one or more output operations and received using one or more input operations, but a single operation never transfers part of more than one record. Record boundaries are visible to the receiver via the MSG_EOR flag.</dd>
</dl>
<p>If the <i>protocol</i> argument is non-zero, it shall specify a protocol that is supported by the address family. If the <i>protocol</i> argument is zero, the default protocol for this address family and type shall be used. The protocols supported by the system are implementation-defined.</p>
<p>The process may need to have appropriate privileges to use the <i>socketpair</i>() function or to create some sockets.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, this function shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error, no file descriptors shall be allocated, and the contents of <i>socket_vector</i> shall be left unmodified.</p> <h2>ERRORS</h2>
<p>The <i>socketpair</i>() function shall fail if:</p>
<dl> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The implementation does not support the specified address family.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>All, or all but one, of the file descriptors available to the process are currently open.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>No more file descriptors are available for the system.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The specified protocol does not permit creation of socket pairs.</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>The protocol is not supported by the address family, or the protocol is not supported by the implementation.</dd> 
<dt><b>EPROTOTYPE</b></dt> 
<dd>The socket type is not supported by the protocol.</dd>
</dl>
<p>The <i>socketpair</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The process does not have appropriate privileges.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to perform the operation.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory was available to fulfill the request.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The documentation for specific address families specifies which protocols each address family supports. The documentation for specific protocols specifies which socket types each protocol supports.</p>
<p>The <i>socketpair</i>() function is used primarily with UNIX domain sockets and need not be supported for other domains.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>File Descriptor Allocation</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
