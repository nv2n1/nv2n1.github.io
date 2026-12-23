---
title: "timespec_getres(3)"
name: "timespec_getres"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timespec_getres/"
description: "timespec_get, timespec_getres – ISO C interface to clock and time functions"
---

<p>timespec_get, timespec_getres – ISO C interface to clock and time functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int timespec_get(struct timespec *res, int base);
int timespec_getres(struct timespec *tp, int base);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>timespec_get(), TIME_UTC:</p><pre><code>    _ISOC11_SOURCE</code></pre><p>timespec_getres(), TIME_MONOTONIC, TIME_ACTIVE, TIME_THREAD_ACTIVE:</p><pre><code>    _ISOC23_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>timespec_get</b>() function stores the current time, based on the specified time base, in the <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3type) structure pointed to by <i>res</i>.</p>
<p>The <b>timespec_getres</b>() function stores the resolution of times retrieved by <b>timespec_get</b>() with the specified time base in the <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3type) structure pointed to by <i>tp</i>, if <i>tp</i> is non-NULL. For a particular time base, the resolution is constant for the lifetime of the calling process.</p>
<p>The time base <i>base</i> is one of the following:</p>
<dl> 
<dt><b>TIME_UTC</b></dt> 
<dd>A system-wide time base that measures real (i.e., wall-clock) time. The time and resolution in this time base are the same as those retrieved by <i>clock_gettime(CLOCK_REALTIME, res)</i> and <i>clock_getres(CLOCK_REALTIME, tp)</i>, respectively.</dd> 
<dt><b>TIME_MONOTONIC</b></dt> 
<dd>A time base that measures time since an unspecified point in the past, where the time within a process will not decrease even if the system's real time clock is set or adjusted. The time and resolution in this time base are the same as those retrieved by <i>clock_gettime(CLOCK_MONOTONIC, res)</i> and <i>clock_getres(CLOCK_MONOTONIC, tp)</i>, respectively.</dd> 
<dt><b>TIME_ACTIVE</b></dt> 
<dd>A process-specific time base that measures CPU time consumed by the calling process. The time and resolution in this time base are the same as those retrieved by <i>clock_gettime(CLOCK_PROCESS_CPUTIME_ID, res)</i> and <i>clock_getres(CLOCK_PROCESS_CPUTIME_ID, tp)</i>, respectively.</dd> 
<dt><b>TIME_THREAD_ACTIVE</b></dt> 
<dd>A thread-specific time base that measures CPU time consumed by the calling thread. The time and resolution in this time base are the same as those retrieved by <i>clock_gettime(CLOCK_THREAD_CPUTIME_ID, res)</i> and <i>clock_getres(CLOCK_THREAD_CPUTIME_ID, tp)</i>, respectively.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>timespec_get</b>() returns the nonzero <i>base</i> if it is a supported time base and the current time was successfully retrieved, or 0 otherwise.</p>
<p><b>timespec_getres</b>() returns the nonzero <i>base</i> if it is a supported time base, or 0 otherwise.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>timespec_get (), timespec_getres ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>timespec_get</b>()</dt> 
<dd>C23, POSIX.1-2024.</dd> 
<dt><b>TIME_UTC</b></dt> 
<dd>C23 (though ISO C doesn't specify the time epoch), POSIX.1-2024.</dd> 
<dt><b>timespec_getres</b>()</dt> 
 
<dt><b>TIME_MONOTONIC</b></dt> 
 
<dt><b>TIME_ACTIVE</b></dt> 
 
<dt><b>TIME_THREAD_ACTIVE</b></dt> 
<dd>C23.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>timespec_get</b>()</dt> 
 
<dt><b>TIME_UTC</b></dt> 
<dd>C11, POSIX.1-2024, glibc 2.16, musl 1.1.10.</dd> 
<dt><b>timespec_getres</b>()</dt> 
<dd>C23, glibc 2.34.</dd> 
<dt><b>TIME_MONOTONIC</b></dt> 
 
<dt><b>TIME_ACTIVE</b></dt> 
 
<dt><b>TIME_THREAD_ACTIVE</b></dt> 
<dd>C23, glibc 2.43.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2)</p>
