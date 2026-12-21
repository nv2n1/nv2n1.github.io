---

title: "clock_nanosleep(2)"
name: "clock_nanosleep"
section: "2"
letter: "c"
url: "/docs/linux/man/2-clock_nanosleep/"
description: "clock_nanosleep – high-resolution sleep with specifiable clock"
---

<p>clock_nanosleep – high-resolution sleep with specifiable clock</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>), since glibc 2.17</p>
<p>Before glibc 2.17, Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int clock_nanosleep(clockid_t clockid, int flags,
                    const struct timespec *t,
                    struct timespec *_Nullable remain);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>clock_nanosleep():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>Like <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b>clock_nanosleep</b>() allows the calling thread to sleep for an interval specified with nanosecond precision. It differs in allowing the caller to select the clock against which the sleep interval is to be measured, and in allowing the sleep interval to be specified as either an absolute or a relative value.</p>
<p>The time values passed to and returned by this call are specified using <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structures.</p>
<p>The <i>clockid</i> argument specifies the clock against which the sleep interval is to be measured. This argument can have one of the following values:</p>
<dl> 
<dt><b>CLOCK_REALTIME</b></dt> 
<dd>A settable system-wide real-time clock.</dd> 
<dt><b>CLOCK_TAI</b> (since Linux 3.10)</dt> 
<dd>A system-wide clock derived from wall-clock time but counting leap seconds.</dd> 
<dt><b>CLOCK_MONOTONIC</b></dt> 
<dd>A nonsettable, monotonically increasing clock that measures time since some unspecified point in the past that does not change after system startup.</dd> 
<dt><b>CLOCK_BOOTTIME</b> (since Linux 2.6.39)</dt> 
<dd>Identical to <b>CLOCK_MONOTONIC</b>, except that it also includes any time that the system is suspended.</dd> 
<dt><b>CLOCK_PROCESS_CPUTIME_ID</b></dt> 
<dd>A settable per-process clock that measures CPU time consumed by all threads in the process.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2) for further details on these clocks. In addition, the CPU clock IDs returned by <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3) and <b><a href="/docs/linux/man/3-pthread_getcpuclockid/">pthread_getcpuclockid</a></b>(3) can also be passed in <i>clockid</i>.</p>
<p>If <i>flags</i> is 0, then the value specified in <i>t</i> is interpreted as an interval relative to the current value of the clock specified by <i>clockid</i>.</p>
<p>If <i>flags</i> is <b>TIMER_ABSTIME</b>, then <i>t</i> is interpreted as an absolute time as measured by the clock, <i>clockid</i>. If <i>t</i> is less than or equal to the current value of the clock, then <b>clock_nanosleep</b>() returns immediately without suspending the calling thread.</p>
<p><b>clock_nanosleep</b>() suspends the execution of the calling thread until either at least the time specified by <i>t</i> has elapsed, or a signal is delivered that causes a signal handler to be called or that terminates the process.</p>
<p>If the call is interrupted by a signal handler, <b>clock_nanosleep</b>() fails with the error <b>EINTR</b>. In addition, if <i>remain</i> is not NULL, and <i>flags</i> was not <b>TIMER_ABSTIME</b>, it returns the remaining unslept time in <i>remain</i>. This value can then be used to call <b>clock_nanosleep</b>() again and complete a (relative) sleep.</p> <h2>RETURN VALUE</h2>
<p>On successfully sleeping for the requested interval, <b>clock_nanosleep</b>() returns 0. If the call is interrupted by a signal handler or encounters an error, then it returns one of the positive error number listed in ERRORS.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>t</i> or <i>remain</i> specified an invalid address.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The sleep was interrupted by a signal handler; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value in the <i>tv_nsec</i> field was not in the range [0, 999999999] or <i>tv_sec</i> was negative.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>clockid</i> was invalid. (<b>CLOCK_THREAD_CPUTIME_ID</b> is not a permitted value for <i>clockid</i>.)</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>The kernel does not support sleeping against this <i>clockid</i>.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001. Linux 2.6, glibc 2.1.</p> <h2>NOTES</h2>
<p>If the interval specified in <i>t</i> is not an exact multiple of the granularity underlying clock (see <b><a href="/docs/linux/man/7-time/">time</a></b>(7)), then the interval will be rounded up to the next multiple. Furthermore, after the sleep completes, there may still be a delay before the CPU becomes free to once again execute the calling thread.</p>
<p>Using an absolute timer is useful for preventing timer drift problems of the type described in <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2). (Such problems are exacerbated in programs that try to restart a relative sleep that is repeatedly interrupted by signals.) To perform a relative sleep that avoids these problems, call <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) for the desired clock, add the desired interval to the returned time value, and then call <b>clock_nanosleep</b>() with the <b>TIMER_ABSTIME</b> flag.</p>
<p><b>clock_nanosleep</b>() is never restarted after being interrupted by a signal handler, regardless of the use of the <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2) <b>SA_RESTART</b> flag.</p>
<p>The <i>remain</i> argument is unused, and unnecessary, when <i>flags</i> is <b>TIMER_ABSTIME</b>. (An absolute sleep can be restarted using the same <i>t</i> argument.)</p>
<p>POSIX.1 specifies that <b>clock_nanosleep</b>() has no effect on signals dispositions or the signal mask.</p>
<p>POSIX.1 specifies that after changing the value of the <b>CLOCK_REALTIME</b> clock via <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2), the new clock value shall be used to determine the time at which a thread blocked on an absolute <b>clock_nanosleep</b>() will wake up; if the new clock value falls past the end of the sleep interval, then the <b>clock_nanosleep</b>() call will return immediately.</p>
<p>POSIX.1 specifies that changing the value of the <b>CLOCK_REALTIME</b> clock via <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2) shall have no effect on a thread that is blocked on a relative <b>clock_nanosleep</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-restart_syscall/">restart_syscall</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
