---
title: "socket(3)"
name: "socket"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socket/"
description: "socket – create an endpoint for communication"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>socket – create an endpoint for communication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int socket(int domain, int type, int protocol);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>socket</i>() function shall create an unbound socket in a communications domain, and return a file descriptor that can be used in later function calls that operate on sockets. The file descriptor shall be allocated as described in <i>Section 2.14</i>, <i>File Descriptor Allocation</i>.</p>
<p>The <i>socket</i>() function takes the following arguments:</p>
<dl> 
<dt><i>domain</i></dt> 
<dd>Specifies the communications domain in which a socket is to be created.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of socket to be created.</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies a particular protocol to be used with the socket. Specifying a <i>protocol</i> of 0 causes <i>socket</i>() to use an unspecified default protocol appropriate for the requested socket type.</dd>
</dl>
<p>The <i>domain</i> argument specifies the address family used in the communications domain. The address families supported by the system are implementation-defined.</p>
<p>Symbolic constants that can be used for the domain argument are defined in the <i>&lt;sys/socket.h&gt;</i> header.</p>
<p>The <i>type</i> argument specifies the socket type, which determines the semantics of communication over the socket. The following socket types are defined; implementations may specify additional socket types:</p>
<dl> 
<dt>SOCK_STREAM</dt> 
<dd>Provides sequenced, reliable, bidirectional, connection-mode byte streams, and may provide a transmission mechanism for out-of-band data.</dd> 
<dt>SOCK_DGRAM</dt> 
<dd>Provides datagrams, which are connectionless-mode, unreliable messages of fixed maximum length.</dd> 
<dt>SOCK_SEQPACKET</dt> 
<dd>Provides sequenced, reliable, bidirectional, connection-mode transmission paths for records. A record can be sent using one or more output operations and received using one or more input operations, but a single operation never transfers part of more than one record. Record boundaries are visible to the receiver via the MSG_EOR flag.</dd>
</dl>
<p>If the <i>protocol</i> argument is non-zero, it shall specify a protocol that is supported by the address family. If the <i>protocol</i> argument is zero, the default protocol for this address family and type shall be used. The protocols supported by the system are implementation-defined.</p>
<p>The process may need to have appropriate privileges to use the <i>socket</i>() function or to create some sockets.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>socket</i>() shall return a non-negative integer, the socket file descriptor. Otherwise, a value of -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>socket</i>() function shall fail if:</p>
<dl> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The implementation does not support the specified address family.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>All file descriptors available to the process are currently open.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>No more file descriptors are available for the system.</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>The protocol is not supported by the address family, or the protocol is not supported by the implementation.</dd> 
<dt><b>EPROTOTYPE</b></dt> 
<dd>The socket type is not supported by the protocol.</dd>
</dl>
<p>The <i>socket</i>() function may fail if:</p>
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
<p>The application can determine whether an address family is supported by trying to create a socket with <i>domain</i> set to the protocol in question.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.14</i>, <i>File Descriptor Allocation</i>, <i><i>accept</i>()</i>, <i><i>bind</i>()</i>, <i><i>connect</i>()</i>, <i><i>getsockname</i>()</i>, <i><i>getsockopt</i>()</i>, <i><i>listen</i>()</i>, <i><i>recv</i>()</i>, <i><i>recvfrom</i>()</i>, <i><i>recvmsg</i>()</i>, <i><i>send</i>()</i>, <i><i>sendmsg</i>()</i>, <i><i>setsockopt</i>()</i>, <i><i>shutdown</i>()</i>, <i><i>socketpair</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;netinet_in.h&gt;</b></i>, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
