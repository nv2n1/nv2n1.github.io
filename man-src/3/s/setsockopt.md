---
title: "setsockopt(3)"
name: "setsockopt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setsockopt/"
description: "setsockopt – set the socket options"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>setsockopt – set the socket options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int setsockopt(int socket, int level, int option_name,
    const void *option_value, socklen_t option_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>setsockopt</i>() function shall set the option specified by the <i>option_name</i> argument, at the protocol level specified by the <i>level</i> argument, to the value pointed to by the <i>option_value</i> argument for the socket associated with the file descriptor specified by the <i>socket</i> argument.</p>
<p>The <i>level</i> argument specifies the protocol level at which the option resides. To set options at the socket level, specify the <i>level</i> argument as SOL_SOCKET. To set options at other levels, supply the appropriate <i>level</i> identifier for the protocol controlling the option. For example, to indicate that an option is interpreted by the TCP (Transport Control Protocol), set <i>level</i> to IPPROTO_TCP as defined in the <i>&lt;netinet/in.h&gt;</i> header.</p>
<p>The <i>option_name</i> argument specifies a single option to set. It can be one of the socket-level options defined in <i><b>&lt;sys_socket.h&gt;</b></i> and described in <i>Section 2.10.16</i>, <i>Use of Options</i>. If <i>option_name</i> is equal to SO_RCVTIMEO or SO_SNDTIMEO and the implementation supports setting the option, it is unspecified whether the <b>struct timeval</b> pointed to by <i>option_value</i> is stored as provided by this function or is rounded up to align with the resolution of the clock being used. If <i>setsockopt</i>() is called with <i>option_name</i> equal to SO_ACCEPTCONN, SO_ERROR, or SO_TYPE, the behavior is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>setsockopt</i>() shall return 0. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>setsockopt</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>EDOM</b></dt> 
<dd>The send and receive timeout values are too big to fit into the timeout fields in the socket structure.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified option is invalid at the specified socket level or the socket has been shut down.</dd> 
<dt><b>EISCONN</b></dt> 
<dd>The socket is already connected, and a specified option cannot be set while the socket is connected.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>The option is not supported by the protocol.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd>
</dl>
<p>The <i>setsockopt</i>() function may fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory available for the operation to complete.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources are available in the system to complete the call.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The <i>setsockopt</i>() function provides an application program with the means to control socket behavior. An application program can use <i>setsockopt</i>() to allocate buffer space, control timeouts, or permit socket data broadcasts. The <i>&lt;sys/socket.h&gt;</i> header defines the socket-level options available to <i>setsockopt</i>().</p>
<p>Options may exist at multiple protocol levels. The SO_ options are always present at the uppermost socket level.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.10</i>, <i>Sockets</i>, <i><i>bind</i>()</i>, <i><i>endprotoent</i>()</i>, <i><i>getsockopt</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;netinet_in.h&gt;</b></i>, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
