---
title: "getsid(3)"
name: "getsid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsid/"
description: "getsid – get the process group ID of a session leader"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getsid – get the process group ID of a session leader</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
pid_t getsid(pid_t pid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getsid</i>() function shall obtain the process group ID of the process that is the session leader of the process specified by <i>pid</i>. If <i>pid</i> is (<b>pid_t</b>)0, it specifies the calling process.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>getsid</i>() shall return the process group ID of the session leader of the specified process. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>getsid</i>() function shall fail if:</p>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The process specified by <i>pid</i> is not in the same session as the calling process, and the implementation does not allow access to the process group ID of the session leader of that process from the calling process.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>There is no process with a process ID equal to <i>pid</i>.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>exec</i></i>, <i><i>fork</i>()</i>, <i><i>getpid</i>()</i>, <i><i>getpgid</i>()</i>, <i><i>setpgid</i>()</i>, <i><i>setsid</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
