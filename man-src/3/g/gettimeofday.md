---
title: "gettimeofday(3)"
name: "gettimeofday"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gettimeofday/"
description: "gettimeofday – get the date and time"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>gettimeofday – get the date and time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int gettimeofday(struct timeval *restrict tp, void *restrict tzp);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>gettimeofday</i>() function shall obtain the current time, expressed as seconds and microseconds since the Epoch, and store it in the <b>timeval</b> structure pointed to by <i>tp</i>. The resolution of the system clock is unspecified.</p>
<p>If <i>tzp</i> is not a null pointer, the behavior is unspecified.</p> <h2>RETURN VALUE</h2>
<p>The <i>gettimeofday</i>() function shall return 0 and no value shall be reserved to indicate an error.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications should use the <i>clock_gettime</i>() function instead of the obsolescent <i>gettimeofday</i>() function.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>gettimeofday</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>clock_getres</i>()</i>, <i><i>ctime</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_time.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
