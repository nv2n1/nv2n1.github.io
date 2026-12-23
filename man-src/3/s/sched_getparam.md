---
title: "sched_getparam(3)"
name: "sched_getparam"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sched_getparam/"
description: "sched_getparam – get scheduling parameters (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sched_getparam – get scheduling parameters (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_getparam(pid_t pid, struct sched_param *param);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sched_getparam</i>() function shall return the scheduling parameters of a process specified by <i>pid</i> in the <b>sched_param</b> structure pointed to by <i>param</i>.</p>
<p>If a process specified by <i>pid</i> exists, and if the calling process has permission, the scheduling parameters for the process whose process ID is equal to <i>pid</i> shall be returned.</p>
<p>If <i>pid</i> is zero, the scheduling parameters for the calling process shall be returned. The behavior of the <i>sched_getparam</i>() function is unspecified if the value of <i>pid</i> is negative.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>sched_getparam</i>() function shall return zero. If the call to <i>sched_getparam</i>() is unsuccessful, the function shall return a value of -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>sched_getparam</i>() function shall fail if:</p>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The requesting process does not have permission to obtain the scheduling parameters of the specified process.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No process can be found corresponding to that specified by <i>pid</i>.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>sched_getscheduler</i>()</i>, <i><i>sched_setparam</i>()</i>, <i><i>sched_setscheduler</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sched.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
