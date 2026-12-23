---
title: "sched_rr_get_interval(3)"
name: "sched_rr_get_interval"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sched_rr_get_interval/"
description: "sched_rr_get_interval – get execution time limits (REALTIME)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sched_rr_get_interval – get execution time limits (<b>REALTIME</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sched.h&gt;
int sched_rr_get_interval(pid_t pid, struct timespec *interval);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sched_rr_get_interval</i>() function shall update the <b>timespec</b> structure referenced by the <i>interval</i> argument to contain the current execution time limit (that is, time quantum) for the process specified by <i>pid</i>. If <i>pid</i> is zero, the current execution time limit for the calling process shall be returned.</p> <h2>RETURN VALUE</h2>
<p>If successful, the <i>sched_rr_get_interval</i>() function shall return zero. Otherwise, it shall return a value of -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>sched_rr_get_interval</i>() function shall fail if:</p>
<dl> 
<dt><b>ESRCH</b></dt> 
<dd>No process can be found corresponding to that specified by <i>pid</i>.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>sched_getparam</i>()</i>, <i><i>sched_get_priority_max</i>()</i>, <i><i>sched_getscheduler</i>()</i>, <i><i>sched_setparam</i>()</i>, <i><i>sched_setscheduler</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sched.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
