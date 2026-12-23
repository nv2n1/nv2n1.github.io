---
title: "shutdown(3)"
name: "shutdown"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shutdown/"
description: "shutdown – shut down socket send and receive operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>shutdown – shut down socket send and receive operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int shutdown(int socket, int how);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>shutdown</i>() function shall cause all or part of a full-duplex connection on the socket associated with the file descriptor <i>socket</i> to be shut down.</p>
<p>The <i>shutdown</i>() function takes the following arguments:</p>
<dl> 
<dt><i>socket</i></dt> 
<dd>Specifies the file descriptor of the socket.</dd> 
<dt><i>how</i></dt> 
<dd>Specifies the type of shutdown. The values are as follows:</dd>
</dl> <dl> 
<dt>SHUT_RD</dt> 
<dd>Disables further receive operations.</dd> 
<dt>SHUT_WR</dt> 
<dd>Disables further send operations.</dd> 
<dt>SHUT_RDWR</dt> 
<dd>Disables further send and receive operations.</dd>
</dl> <p>The <i>shutdown</i>() function disables subsequent send and/or receive operations on a socket, depending on the value of the <i>how</i> argument.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>shutdown</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>shutdown</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>how</i> argument is invalid.</dd> 
<dt><b>ENOTCONN</b></dt> 
<dd>The socket is not connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd>
</dl>
<p>The <i>shutdown</i>() function may fail if:</p>
<dl> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources were available in the system to perform the operation.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>getsockopt</i>()</i>, <i><i>pselect</i>()</i>, <i><i>read</i>()</i>, <i><i>recv</i>()</i>, <i><i>recvfrom</i>()</i>, <i><i>recvmsg</i>()</i>, <i><i>send</i>()</i>, <i><i>sendto</i>()</i>, <i><i>setsockopt</i>()</i>, <i><i>socket</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
