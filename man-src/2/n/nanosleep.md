---

title: "nanosleep(2)"
name: "nanosleep"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nanosleep/"
description: "nanosleep – high-resolution sleep"
---

<p>nanosleep – high-resolution sleep</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int nanosleep(const struct timespec *duration,
              struct timespec *_Nullable rem);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nanosleep():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p><b>nanosleep</b>() suspends the execution of the calling thread until either at least the time specified in <i>*duration</i> has elapsed, or the delivery of a signal that triggers the invocation of a handler in the calling thread or that terminates the process.</p>
<p>If the call is interrupted by a signal handler, <b>nanosleep</b>() returns -1, sets <i>errno</i> to <b>EINTR</b>, and writes the remaining time into the structure pointed to by <i>rem</i> unless <i>rem</i> is NULL. The value of <i>*rem</i> can then be used to call <b>nanosleep</b>() again and complete the specified pause (but see NOTES).</p>
<p>The <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure is used to specify intervals of time with nanosecond precision.</p>
<p>The value of the nanoseconds field must be in the range [0, 999999999].</p>
<p>Compared to <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3) and <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3), <b>nanosleep</b>() has the following advantages: it provides a higher resolution for specifying the sleep interval; POSIX.1 explicitly specifies that it does not interact with signals; and it makes the task of resuming a sleep that has been interrupted by a signal handler easier.</p> <h2>RETURN VALUE</h2>
<p>On successfully sleeping for the requested duration, <b>nanosleep</b>() returns 0. If the call is interrupted by a signal handler or encounters an error, then it returns -1, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Problem with copying information from user space.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The pause has been interrupted by a signal that was delivered to the thread (see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)). The remaining sleep time has been written into <i>*rem</i> so that the thread can easily call <b>nanosleep</b>() again and continue with the pause.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value in the <i>tv_nsec</i> field was not in the range [0, 999999999] or <i>tv_sec</i> was negative.</dd>
</dl> <h2>VERSIONS</h2>
<p>POSIX.1 specifies that <b>nanosleep</b>() should measure time against the <b>CLOCK_REALTIME</b> clock. However, Linux measures the time using the <b>CLOCK_MONOTONIC</b> clock. This probably does not matter, since the POSIX.1 specification for <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2) says that discontinuous changes in <b>CLOCK_REALTIME</b> should not affect <b>nanosleep</b>():</p> <p>Setting the value of the <b>CLOCK_REALTIME</b> clock via <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2) shall have no effect on threads that are blocked waiting for a relative time service based upon this clock, including the <b>nanosleep</b>() function. Consequently, these time services shall expire when the requested duration elapses, independently of the new or old value of the clock.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>In order to support applications requiring much more precise pauses (e.g., in order to control some time-critical hardware), <b>nanosleep</b>() would handle pauses of up to 2 milliseconds by busy waiting with microsecond precision when called from a thread scheduled under a real-time policy like <b>SCHED_FIFO</b> or <b>SCHED_RR</b>. This special extension was removed in Linux 2.5.39, and is thus not available in Linux 2.6.0 and later kernels.</p> <h2>NOTES</h2>
<p>If the <i>duration</i> is not an exact multiple of the granularity underlying clock (see <b><a href="/docs/linux/man/7-time/">time</a></b>(7)), then the interval will be rounded up to the next multiple. Furthermore, after the sleep completes, there may still be a delay before the CPU becomes free to once again execute the calling thread.</p>
<p>The fact that <b>nanosleep</b>() sleeps for a relative interval can be problematic if the call is repeatedly restarted after being interrupted by signals, since the time between the interruptions and restarts of the call will lead to drift in the time when the sleep finally completes. This problem can be avoided by using <b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2) with an absolute time value.</p> <h2>BUGS</h2>
<p>If a program that catches signals and uses <b>nanosleep</b>() receives signals at a very high rate, then scheduling delays and rounding errors in the kernel's calculation of the sleep interval and the returned <i>remain</i> value mean that the <i>remain</i> value may steadily <i>increase</i> on successive restarts of the <b>nanosleep</b>() call. To avoid such problems, use <b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2) with the <b>TIMER_ABSTIME</b> flag to sleep to an absolute deadline.</p>
<p>In Linux 2.4, if <b>nanosleep</b>() is stopped by a signal (e.g., <b>SIGTSTP</b>), then the call fails with the error <b>EINTR</b> after the thread is resumed by a <b>SIGCONT</b> signal. If the system call is subsequently restarted, then the time that the thread spent in the stopped state is <i>not</i> counted against the sleep interval. This problem is fixed in Linux 2.6.0 and later kernels.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-restart_syscall/">restart_syscall</a></b>(2), <b><a href="/docs/linux/man/2-sched_setscheduler/">sched_setscheduler</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
