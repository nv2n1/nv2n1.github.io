---
title: "getpeername(3)"
name: "getpeername"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpeername/"
description: "getpeername – get the name of the peer socket"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getpeername – get the name of the peer socket</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int getpeername(int socket, struct sockaddr *restrict address,
    socklen_t *restrict address_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getpeername</i>() function shall retrieve the peer address of the specified socket, store this address in the <b>sockaddr</b> structure pointed to by the <i>address</i> argument, and store the length of this address in the object pointed to by the <i>address_len</i> argument.</p>
<p>The <i>address_len</i> argument points to a <b>socklen_t</b> object which on input specifies the length of the supplied <b>sockaddr</b> structure, and on output specifies the length of the stored address. If the actual length of the address is greater than the length of the supplied <b>sockaddr</b> structure, the stored address shall be truncated.</p>
<p>If the protocol permits connections by unbound clients, and the peer is not bound, then the value stored in the object pointed to by <i>address</i> is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 shall be returned. Otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>getpeername</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The socket has been shut down.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected or otherwise has not had the peer pre-specified.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The operation is not supported for the socket protocol.</dd>
</dl>
<p>The <i>getpeername</i>() function may fail if:</p>
<dl> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to complete the call.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>accept</i>()</i>, <i><i>bind</i>()</i>, <i><i>getsockname</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i> <br/>
</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
