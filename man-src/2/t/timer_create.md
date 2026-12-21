---

title: "timer_create(2)"
name: "timer_create"
section: "2"
letter: "t"
url: "/docs/linux/man/2-timer_create/"
description: "timer_create – create a POSIX per-process timer"
---

<p>timer_create – create a POSIX per-process timer</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;           /* Definition of SIGEV_* constants */
#include &lt;time.h&gt;
int timer_create(clockid_t clockid,
                 struct sigevent *_Nullable restrict sevp,
                 timer_t *restrict timerid);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>timer_create():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p><b>timer_create</b>() creates a new per-process interval timer. The ID of the new timer is returned in the buffer pointed to by <i>timerid</i>, which must be a non-null pointer. This ID is unique within the process, until the timer is deleted. The new timer is initially disarmed.</p>
<p>The <i>clockid</i> argument specifies the clock that the new timer uses to measure time. It can be specified as one of the following values:</p>
<dl> 
<dt><b>CLOCK_REALTIME</b></dt> 
<dd>A settable system-wide real-time clock.</dd> 
<dt><b>CLOCK_MONOTONIC</b></dt> 
<dd>A nonsettable monotonically increasing clock that measures time from some unspecified point in the past that does not change after system startup.</dd> 
<dt><b>CLOCK_PROCESS_CPUTIME_ID</b> (since Linux 2.6.12)</dt> 
<dd>A clock that measures (user and system) CPU time consumed by (all of the threads in) the calling process.</dd> 
<dt><b>CLOCK_THREAD_CPUTIME_ID</b> (since Linux 2.6.12)</dt> 
<dd>A clock that measures (user and system) CPU time consumed by the calling thread.</dd> 
<dt><b>CLOCK_BOOTTIME</b> (Since Linux 2.6.39)</dt> 
<dd>Like <b>CLOCK_MONOTONIC</b>, this is a monotonically increasing clock. However, whereas the <b>CLOCK_MONOTONIC</b> clock does not measure the time while a system is suspended, the <b>CLOCK_BOOTTIME</b> clock does include the time during which the system is suspended. This is useful for applications that need to be suspend-aware. <b>CLOCK_REALTIME</b> is not suitable for such applications, since that clock is affected by discontinuous changes to the system clock.</dd> 
<dt><b>CLOCK_REALTIME_ALARM</b> (since Linux 3.0)</dt> 
<dd>This clock is like <b>CLOCK_REALTIME</b>, but will wake the system if it is suspended. The caller must have the <b>CAP_WAKE_ALARM</b> capability in order to set a timer against this clock.</dd> 
<dt><b>CLOCK_BOOTTIME_ALARM</b> (since Linux 3.0)</dt> 
<dd>This clock is like <b>CLOCK_BOOTTIME</b>, but will wake the system if it is suspended. The caller must have the <b>CAP_WAKE_ALARM</b> capability in order to set a timer against this clock.</dd> 
<dt><b>CLOCK_TAI</b> (since Linux 3.10)</dt> 
<dd>A system-wide clock derived from wall-clock time but counting leap seconds.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2) for some further details on the above clocks.</p>
<p>As well as the above values, <i>clockid</i> can be specified as the <i>clockid</i> returned by a call to <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3) or <b><a href="/docs/linux/man/3-pthread_getcpuclockid/">pthread_getcpuclockid</a></b>(3).</p>
<p>The <i>sevp</i> argument points to a <i>sigevent</i> structure that specifies how the caller should be notified when the timer expires. For the definition and general details of this structure, see <b>sigevent</b>(3type).</p>
<p>The <i>sevp.sigev_notify</i> field can have the following values:</p>
<dl> 
<dt><b>SIGEV_NONE</b></dt> 
<dd>Don't asynchronously notify when the timer expires. Progress of the timer can be monitored using <b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2).</dd> 
<dt><b>SIGEV_SIGNAL</b></dt> 
<dd>Upon timer expiration, generate the signal <i>sigev_signo</i> for the process. See <b>sigevent</b>(3type) for general details. The <i>si_code</i> field of the <i>siginfo_t</i> structure will be set to <b>SI_TIMER</b>. At any point in time, at most one signal is queued to the process for a given timer; see <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2) for more details.</dd> 
<dt><b>SIGEV_THREAD</b></dt> 
<dd>Upon timer expiration, invoke <i>sigev_notify_function</i> as if it were the start function of a new thread. See <b>sigevent</b>(3type) for details.</dd> 
<dt><b>SIGEV_THREAD_ID</b> (Linux-specific)</dt> 
<dd>As for <b>SIGEV_SIGNAL</b>, but the signal is targeted at the thread whose ID is given in <i>sigev_notify_thread_id</i>, which must be a thread in the same process as the caller. The <i>sigev_notify_thread_id</i> field specifies a kernel thread ID, that is, the value returned by <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) or <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2). This flag is intended only for use by threading libraries.</dd>
</dl>
<p>Specifying <i>sevp</i> as NULL is equivalent to specifying a pointer to a <i>sigevent</i> structure in which <i>sigev_notify</i> is <b>SIGEV_SIGNAL</b>, <i>sigev_signo</i> is <b>SIGALRM</b>, and <i>sigev_value.sival_int</i> is the timer ID.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>timer_create</b>() returns 0, and the ID of the new timer is placed in <i>*timerid</i>. On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>Temporary error during kernel allocation of timer structures.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Clock ID, <i>sigev_notify</i>, <i>sigev_signo</i>, or <i>sigev_notify_thread_id</i> is invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Could not allocate memory.</dd> 
<dt><b>ENOTSUP</b></dt> 
<dd>The kernel does not support creating a timer against this <i>clockid</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>clockid</i> was <b>CLOCK_REALTIME_ALARM</b> or <b>CLOCK_BOOTTIME_ALARM</b> but the caller did not have the <b>CAP_WAKE_ALARM</b> capability.</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>Part of the implementation of the POSIX timers API is provided by glibc. In particular:</p>
<dl> 
<dt>•</dt> 
<dd>Much of the functionality for <b>SIGEV_THREAD</b> is implemented within glibc, rather than the kernel. (This is necessarily so, since the thread involved in handling the notification is one that must be managed by the C library POSIX threads implementation.) Although the notification delivered to the process is via a thread, internally the NPTL implementation uses a <i>sigev_notify</i> value of <b>SIGEV_THREAD_ID</b> along with a real-time signal that is reserved by the implementation (see <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7)).</dd> 
<dt>•</dt> 
<dd>The implementation of the default case where <i>evp</i> is NULL is handled inside glibc, which invokes the underlying system call with a suitably populated <i>sigevent</i> structure.</dd> 
<dt>•</dt> 
<dd>The timer IDs presented at user level are maintained by glibc, which maps these IDs to the timer IDs employed by the kernel.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>Linux 2.6. POSIX.1-2001.</p>
<p>Prior to Linux 2.6, glibc provided an incomplete user-space implementation (<b>CLOCK_REALTIME</b> timers only) using POSIX threads, and before glibc 2.17, the implementation falls back to this technique on systems running kernels older than Linux 2.6.</p> <h2>NOTES</h2>
<p>A program may create multiple interval timers using <b>timer_create</b>().</p>
<p>Timers are not inherited by the child of a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), and are disarmed and deleted during an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>The kernel preallocates a &quot;queued real-time signal&quot; for each timer created using <b>timer_create</b>(). Consequently, the number of timers is limited by the <b>RLIMIT_SIGPENDING</b> resource limit (see <b><a href="/docs/linux/man/2-setrlimit/">setrlimit</a></b>(2)).</p>
<p>The timers created by <b>timer_create</b>() are commonly known as &quot;POSIX (interval) timers&quot;. The POSIX timers API consists of the following interfaces:</p>
<dl> 
<dt><b>timer_create</b>()</dt> 
<dd>Create a timer.</dd> 
<dt><b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2)</dt> 
<dd>Arm (start) or disarm (stop) a timer.</dd> 
<dt><b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2)</dt> 
<dd>Fetch the time remaining until the next expiration of a timer, along with the interval setting of the timer.</dd> 
<dt><b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2)</dt> 
<dd>Return the overrun count for the last timer expiration.</dd> 
<dt><b><a href="/docs/linux/man/2-timer_delete/">timer_delete</a></b>(2)</dt> 
<dd>Disarm and delete a timer.</dd>
</dl>
<p>Since Linux 3.10, the <i>/proc/</i>pid<i>/timers</i> file can be used to list the POSIX timers for the process with PID <i>pid</i>. See <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for further information.</p>
<p>Since Linux 4.10, support for POSIX timers is a configurable option that is enabled by default. Kernel support can be disabled via the <b>CONFIG_POSIX_TIMERS</b> option.</p> <h2>EXAMPLES</h2>
<p>The program below takes two arguments: a sleep period in seconds, and a timer frequency in nanoseconds. The program establishes a handler for the signal it uses for the timer, blocks that signal, creates and arms a timer that expires with the given frequency, sleeps for the specified number of seconds, and then unblocks the timer signal. Assuming that the timer expired at least once while the program slept, the signal handler will be invoked, and the handler displays some information about the timer notification. The program terminates after one invocation of the signal handler.</p>
<p>In the following example run, the program sleeps for 1 second, after creating a timer that has a frequency of 100 nanoseconds. By the time the signal is unblocked and delivered, there have been around ten million overruns.</p>

<pre>$<b> ./a.out 1 100</b>;
Establishing handler for signal 34
Blocking signal 34
timer ID is 0x804c008
Sleeping for 1 seconds
Unblocking signal 34
Caught signal 34
    sival_ptr = 0xbfb174f4;     *sival_ptr = 0x804c008
    overrun count = 10004886
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
#define CLOCKID CLOCK_REALTIME
#define SIG SIGRTMIN
static void
print_siginfo(siginfo_t *si)
{
    int      or;
    timer_t  *tidp;
    tidp = si-&gt;si_value.sival_ptr;
    printf(&quot;    sival_ptr = %p; &quot;, si-&gt;si_value.sival_ptr);
    printf(&quot;    *sival_ptr = %#jx\n&quot;, (uintmax_t) *tidp);
    or = timer_getoverrun(*tidp);
    if (or == -1)
        err(EXIT_FAILURE, &quot;timer_getoverrun&quot;);
    printf(&quot;    overrun count = %d\n&quot;, or);
}
static void
handler(int sig, siginfo_t *si, void *uc)
{
    /* Note: calling printf() from a signal handler is not safe
       (and should not be done in production programs), since
       printf() is not async-signal-safe; see signal-safety(7).
       Nevertheless, we use printf() here as a simple way of
       showing that the handler was called.  */
    printf(&quot;Caught signal %d\n&quot;, sig);
    print_siginfo(si);
    signal(sig, SIG_IGN);
}
int
main(int argc, char *argv[])
{
    timer_t            timerid;
    sigset_t           mask;
    long long          freq_nanosecs;
    struct sigevent    sev;
    struct sigaction   sa;
    struct itimerspec  its;
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s &lt;sleep-secs&gt; &lt;freq-nanosecs&gt;\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Establish handler for timer signal.  */
    printf(&quot;Establishing handler for signal %d\n&quot;, SIG);
    sa.sa_flags = SA_SIGINFO;
    sa.sa_sigaction = handler;
    sigemptyset(&amp;sa.sa_mask);
    if (sigaction(SIG, &amp;sa, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigaction&quot;);
    /* Block timer signal temporarily.  */
    printf(&quot;Blocking signal %d\n&quot;, SIG);
    sigemptyset(&amp;mask);
    sigaddset(&amp;mask, SIG);
    if (sigprocmask(SIG_SETMASK, &amp;mask, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigprocmask&quot;);
    /* Create the timer.  */
    sev.sigev_notify = SIGEV_SIGNAL;
    sev.sigev_signo = SIG;
    sev.sigev_value.sival_ptr = &amp;timerid;
    if (timer_create(CLOCKID, &amp;sev, &amp;timerid) == -1)
        err(EXIT_FAILURE, &quot;timer_create&quot;);
    printf(&quot;timer ID is %#jx\n&quot;, (uintmax_t) timerid);
    /* Start the timer.  */
    freq_nanosecs = atoll(argv[2]);
    its.it_value.tv_sec = freq_nanosecs / 1000000000;
    its.it_value.tv_nsec = freq_nanosecs % 1000000000;
    its.it_interval.tv_sec = its.it_value.tv_sec;
    its.it_interval.tv_nsec = its.it_value.tv_nsec;
    if (timer_settime(timerid, 0, &amp;its, NULL) == -1)
         err(EXIT_FAILURE, &quot;timer_settime&quot;);
    /* Sleep for a while; meanwhile, the timer may expire
       multiple times.  */
    printf(&quot;Sleeping for %d seconds\n&quot;, atoi(argv[1]));
    sleep(atoi(argv[1]));
    /* Unlock the timer signal, so that timer notification
       can be delivered.  */
    printf(&quot;Unblocking signal %d\n&quot;, SIG);
    if (sigprocmask(SIG_UNBLOCK, &amp;mask, NULL) == -1)
        err(EXIT_FAILURE, &quot;sigprocmask&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-timer_delete/">timer_delete</a></b>(2), <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3), <b><a href="/docs/linux/man/3-pthread_getcpuclockid/">pthread_getcpuclockid</a></b>(3), <b><a href="/docs/linux/man/7-pthreads/">pthreads</a></b>(7), <b>sigevent</b>(3type), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
