---
title: "getsockopt(3)"
name: "getsockopt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsockopt/"
description: "getsockopt – get the socket options"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getsockopt – get the socket options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int getsockopt(int socket, int level, int option_name,
    void *restrict option_value, socklen_t *restrict option_len);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getsockopt</i>() function manipulates options associated with a socket.</p>
<p>The <i>getsockopt</i>() function shall retrieve the value for the option specified by the <i>option_name</i> argument for the socket specified by the <i>socket</i> argument. If the size of the option value is greater than <i>option_len</i>, the value stored in the object pointed to by the <i>option_value</i> argument shall be silently truncated. Otherwise, the object pointed to by the <i>option_len</i> argument shall be modified to indicate the actual length of the value.</p>
<p>The <i>level</i> argument specifies the protocol level at which the option resides. To retrieve options at the socket level, specify the <i>level</i> argument as SOL_SOCKET. To retrieve options at other levels, supply the appropriate level identifier for the protocol controlling the option. For example, to indicate that an option is interpreted by the TCP (Transmission Control Protocol), set <i>level</i> to IPPROTO_TCP as defined in the <i>&lt;netinet/in.h&gt;</i> header.</p>
<p>The socket in use may require the process to have appropriate privileges to use the <i>getsockopt</i>() function.</p>
<p>The <i>option_name</i> argument specifies a single option to be retrieved. It can be one of the socket-level options defined in <i><b>&lt;sys_socket.h&gt;</b></i> and described in <i>Section 2.10.16</i>, <i>Use of Options</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>getsockopt</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>getsockopt</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The specified option is invalid at the specified socket level.</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>The option is not supported by the protocol.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd>
</dl>
<p>The <i>getsockopt</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have appropriate privileges.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The socket has been shut down.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources are available in the system to complete the function.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.10.16</i>, <i>Use of Options</i>, <i><i>bind</i>()</i>, <i><i>close</i>()</i>, <i><i>endprotoent</i>()</i>, <i><i>setsockopt</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i>, <i><b>&lt;netinet_in.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
