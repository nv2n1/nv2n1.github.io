---
title: "listen(3)"
name: "listen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-listen/"
description: "listen – listen for socket connections and limit the queue of incoming connections"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>listen – listen for socket connections and limit the queue of incoming connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int listen(int socket, int backlog);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>listen</i>() function shall mark a connection-mode socket, specified by the <i>socket</i> argument, as accepting connections.</p>
<p>The <i>backlog</i> argument provides a hint to the implementation which the implementation shall use to limit the number of outstanding connections in the socket's listen queue. Implementations may impose a limit on <i>backlog</i> and silently reduce the specified value. Normally, a larger <i>backlog</i> argument value shall result in a larger or equal length of the listen queue. Implementations shall support values of <i>backlog</i> up to SOMAXCONN, defined in <i>&lt;sys/socket.h&gt;</i>.</p>
<p>The implementation may include incomplete connections in its listen queue. The limits on the number of incomplete connections and completed connections queued may be different.</p>
<p>The implementation may have an upper limit on the length of the listen queue—either global or per accepting socket. If <i>backlog</i> exceeds this limit, the length of the listen queue is set to the limit.</p>
<p>If <i>listen</i>() is called with a <i>backlog</i> argument value that is less than 0, the function behaves as if it had been called with a <i>backlog</i> argument value of 0.</p>
<p>A <i>backlog</i> argument of 0 may allow the socket to accept connections, in which case the length of the listen queue may be set to an implementation-defined minimum value.</p>
<p>The socket in use may require the process to have appropriate privileges to use the <i>listen</i>() function.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completions, <i>listen</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>listen</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>socket</i> argument is not a valid file descriptor.</dd> 
<dt><b>EDESTADDRREQ</b></dt> 
<dd>The socket is not bound to a local address, and the protocol does not support listening on an unbound socket.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>socket</i> is already connected.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The <i>socket</i> argument does not refer to a socket.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The socket protocol does not support <i>listen</i>().</dd>
</dl>
<p>The <i>listen</i>() function may fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have appropriate privileges.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>socket</i> has been shut down.</dd> 
<dt><b>ENOBUFS</b></dt> 
<dd>Insufficient resources are available in the system to complete the call.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>accept</i>()</i>, <i><i>connect</i>()</i>, <i><i>socket</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_socket.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
