---
title: "sys_time.h(7)"
name: "sys_time-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_time-h/"
description: "sys/time.h – time types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/time.h – time types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/time.h&gt;</i> header shall define the <b>timeval</b> structure, which shall include at least the following members:</p>
 <pre>time_t         tv_sec      Seconds.
suseconds_t    tv_usec     Microseconds.</pre> <p>The <i>&lt;sys/time.h&gt;</i> header shall define the <b>itimerval</b> structure, which shall include at least the following members:</p>
 <pre>struct timeval it_interval Timer interval.
struct timeval it_value    Current value.</pre> <p>The <i>&lt;sys/time.h&gt;</i> header shall define the <b>time_t</b> and <b>suseconds_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sys/time.h&gt;</i> header shall define the <b>fd_set</b> type as described in <i>&lt;sys/select.h&gt;</i>.</p>
<p>The <i>&lt;sys/time.h&gt;</i> header shall define the following symbolic constants for the <i>which</i> argument of <i>getitimer</i>() and <i>setitimer</i>():</p>
<dl> 
<dt>ITIMER_REAL</dt> 
<dd>Decrements in real time.</dd> 
<dt>ITIMER_VIRTUAL</dt> 
<dd>Decrements in process virtual time.</dd> 
<dt>ITIMER_PROF</dt> 
<dd>Decrements both in process virtual time and when the system is running on behalf of the process.</dd>
</dl>
<p>The <i>&lt;sys/time.h&gt;</i> header shall define the following as described in <i>&lt;sys/select.h&gt;</i>: <i>FD_CLR</i>() <i>FD_ISSET</i>() <i>FD_SET</i>() <i>FD_ZERO</i>() FD_SETSIZE</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int   getitimer(int, struct itimerval *);
int   gettimeofday(struct timeval *restrict, void *restrict);
int   setitimer(int, const struct itimerval *restrict,
          struct itimerval *restrict);
int   select(int, fd_set *restrict, fd_set *restrict, fd_set *restrict,
          struct timeval *restrict);
int   utimes(const char *, const struct timeval [2]);</pre> <p>Inclusion of the <i>&lt;sys/time.h&gt;</i> header may make visible all symbols from the <i>&lt;sys/select.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_select.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>futimens</i>()</i>, <i><i>getitimer</i>()</i>, <i><i>gettimeofday</i>()</i>, <i><i>pselect</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
