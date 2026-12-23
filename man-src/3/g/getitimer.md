---
title: "getitimer(3)"
name: "getitimer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getitimer/"
description: "getitimer, setitimer – get and set value of interval timer"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>getitimer, setitimer – get and set value of interval timer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int getitimer(int which, struct itimerval *value);
int setitimer(int which, const struct itimerval *restrict value,
    struct itimerval *restrict ovalue);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>getitimer</i>() function shall store the current value of the timer specified by <i>which</i> into the structure pointed to by <i>value</i>. The <i>setitimer</i>() function shall set the timer specified by <i>which</i> to the value specified in the structure pointed to by <i>value</i>, and if <i>ovalue</i> is not a null pointer, store the previous value of the timer in the structure pointed to by <i>ovalue</i>.</p>
<p>A timer value is defined by the <b>itimerval</b> structure, specified in <i>&lt;sys/time.h&gt;</i>. If <i>it_value</i> is non-zero, it shall indicate the time to the next timer expiration. If <i>it_interval</i> is non-zero, it shall specify a value to be used in reloading <i>it_value</i> when the timer expires. Setting <i>it_value</i> to 0 shall disable a timer, regardless of the value of <i>it_interval</i>. Setting <i>it_interval</i> to 0 shall disable a timer after its next expiration (assuming <i>it_value</i> is non-zero).</p>
<p>Implementations may place limitations on the granularity of timer values. For each interval timer, if the requested timer value requires a finer granularity than the implementation supports, the actual timer value shall be rounded up to the next supported value.</p>
<p>An XSI-conforming implementation provides each process with at least three interval timers, which are indicated by the <i>which</i> argument:</p>
<dl> 
<dt>ITIMER_PROF</dt> 
<dd>Decrements both in process virtual time and when the system is running on behalf of the process. It is designed to be used by interpreters in statistically profiling the execution of interpreted programs. Each time the ITIMER_PROF timer expires, the SIGPROF signal is delivered.</dd> 
<dt>ITIMER_REAL</dt> 
<dd>Decrements in real time. A SIGALRM signal is delivered when this timer expires.</dd> 
<dt>ITIMER_VIRTUAL</dt> 
<dd>Decrements in process virtual time. It runs only when the process is executing. A SIGVTALRM signal is delivered when it expires.</dd>
</dl>
<p>The interaction between <i>setitimer</i>() and <i>alarm</i>() or <i>sleep</i>() is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>getitimer</i>() or <i>setitimer</i>() shall return 0; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>setitimer</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>value</i> argument is not in canonical form. (In canonical form, the number of microseconds is a non-negative integer less than 1000000 and the number of seconds is a non-negative integer.)</dd>
</dl>
<p>The <i>getitimer</i>() and <i>setitimer</i>() functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>which</i> argument is not recognized.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Applications should use the <i>timer_gettime</i>() and <i>timer_settime</i>() functions instead of the obsolescent <i>getitimer</i>() and <i>setitimer</i>() functions, respectively.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>getitimer</i>() and <i>setitimer</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>alarm</i>()</i>, <i><i>exec</i></i>, <i><i>sleep</i>()</i>, <i><i>timer_getoverrun</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_time.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
