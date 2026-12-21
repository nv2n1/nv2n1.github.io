---

title: "setitimer(2)"
name: "setitimer"
section: "2"
letter: "s"
url: "/docs/linux/man/2-setitimer/"
description: "getitimer, setitimer – get or set value of an interval timer"
---

<p>getitimer, setitimer – get or set value of an interval timer</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
int getitimer(int which, struct itimerval *curr_value);
int setitimer(int which, const struct itimerval *restrict new_value,
              struct itimerval *_Nullable restrict old_value);</code></pre><h2>DESCRIPTION</h2>
<p>These system calls provide access to interval timers, that is, timers that initially expire at some point in the future, and (optionally) at regular intervals after that. When a timer expires, a signal is generated for the calling process, and the timer is reset to the specified interval (if the interval is nonzero).</p>
<p>Three types of timers—specified via the <i>which</i> argument—are provided, each of which counts against a different clock and generates a different signal on timer expiration:</p>
<dl> 
<dt><b>ITIMER_REAL</b></dt> 
<dd>This timer counts down in real (i.e., wall clock) time. At each expiration, a <b>SIGALRM</b> signal is generated.</dd> 
<dt><b>ITIMER_VIRTUAL</b></dt> 
<dd>This timer counts down against the user-mode CPU time consumed by the process. (The measurement includes CPU time consumed by all threads in the process.) At each expiration, a <b>SIGVTALRM</b> signal is generated.</dd> 
<dt><b>ITIMER_PROF</b></dt> 
<dd>This timer counts down against the total (i.e., both user and system) CPU time consumed by the process. (The measurement includes CPU time consumed by all threads in the process.) At each expiration, a <b>SIGPROF</b> signal is generated.</dd>
<dd>In conjunction with <b>ITIMER_VIRTUAL</b>, this timer can be used to profile user and system CPU time consumed by the process.</dd></dl>
<p>A process has only one of each of the three types of timers.</p>
<p>Timer values are defined by the following structures:</p>

<pre>struct itimerval {
    struct timeval it_interval; /* Interval for periodic timer */
    struct timeval it_value;    /* Time until next expiration */
};
struct timeval {
    time_t      tv_sec;         /* seconds */
    suseconds_t tv_usec;        /* microseconds */
};
</pre><h3>getitimer()</h3>
<p>The function <b>getitimer</b>() places the current value of the timer specified by <i>which</i> in the buffer pointed to by <i>curr_value</i>.</p>
<p>The <i>it_value</i> substructure is populated with the amount of time remaining until the next expiration of the specified timer. This value changes as the timer counts down, and will be reset to <i>it_interval</i> when the timer expires. If both fields of <i>it_value</i> are zero, then this timer is currently disarmed (inactive).</p>
<p>The <i>it_interval</i> substructure is populated with the timer interval. If both fields of <i>it_interval</i> are zero, then this is a single-shot timer (i.e., it expires just once).</p> <h3>setitimer()</h3>
<p>The function <b>setitimer</b>() arms or disarms the timer specified by <i>which</i>, by setting the timer to the value specified by <i>new_value</i>. If <i>old_value</i> is non-NULL, the buffer it points to is used to return the previous value of the timer (i.e., the same information that is returned by <b>getitimer</b>()).</p>
<p>If either field in <i>new_value.it_value</i> is nonzero, then the timer is armed to initially expire at the specified time. If both fields in <i>new_value.it_value</i> are zero, then the timer is disarmed.</p>
<p>The <i>new_value.it_interval</i> field specifies the new interval for the timer; if both of its subfields are zero, the timer is single-shot.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>new_value</i>, <i>old_value</i>, or <i>curr_value</i> is not a valid pointer.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>which</i> is not one of <b>ITIMER_REAL</b>, <b>ITIMER_VIRTUAL</b>, or <b>ITIMER_PROF</b>; or (since Linux 2.6.22) one of the <i>tv_usec</i> fields in the structure pointed to by <i>new_value</i> contains a value outside the range [0, 999999].</dd>
</dl> <h2>VERSIONS</h2>
<p>The standards are silent on the meaning of the call:</p>

<pre>setitimer(which, NULL, &amp;old_value);
</pre><p>Many systems (Solaris, the BSDs, and perhaps others) treat this as equivalent to:</p>

<pre>getitimer(which, &amp;old_value);
</pre><p>In Linux, this is treated as being equivalent to a call in which the <i>new_value</i> fields are zero; that is, the timer is disabled. <i>Don't use this Linux misfeature</i>: it is nonportable and unnecessary.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.2BSD, SVr4, SUSv1, POSIX.1-2001. POSIX.1-2008 marked <b>getitimer</b>() and <b>setitimer</b>() obsolete, recommending the use of the POSIX timers API (<b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), etc.) instead. POSIX.1-2024 removed them.</p> <h2>NOTES</h2>
<p>Timers will never expire before the requested time, but may expire some (short) time afterward, which depends on the system timer resolution and on the system load; see <b><a href="/docs/linux/man/7-time/">time</a></b>(7). (But see BUGS below.) If the timer expires while the process is active (always true for <b>ITIMER_VIRTUAL</b>), the signal will be delivered immediately when generated.</p>
<p>A child created via <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) does not inherit its parent's interval timers. Interval timers are preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>POSIX.1 leaves the interaction between <b>setitimer</b>() and the three interfaces <b><a href="/docs/linux/man/2-alarm/">alarm</a></b>(2), <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3), and <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3) unspecified.</p> <h2>BUGS</h2>
<p>The generation and delivery of a signal are distinct, and only one instance of each of the signals listed above may be pending for a process. Under very heavy loading, an <b>ITIMER_REAL</b> timer may expire before the signal from a previous expiration has been delivered. The second signal in such an event will be lost.</p>
<p>Before Linux 2.6.16, timer values are represented in jiffies. If a request is made set a timer with a value whose jiffies representation exceeds <b>MAX_SEC_IN_JIFFIES</b> (defined in <i>include/linux/jiffies.h</i>), then the timer is silently truncated to this ceiling value. On Linux/i386 (where, since Linux 2.6.13, the default jiffy is 0.004 seconds), this means that the ceiling value for a timer is approximately 99.42 days. Since Linux 2.6.16, the kernel uses a different internal representation for times, and this ceiling is removed.</p>
<p>On certain systems (including i386), Linux kernels before Linux 2.6.12 have a bug which will produce premature timer expirations of up to one jiffy under some circumstances. This bug is fixed in Linux 2.6.12.</p>
<p>POSIX.1-2001 says that <b>setitimer</b>() should fail if a <i>tv_usec</i> value is specified that is outside of the range [0, 999999]. However, up to and including Linux 2.6.21, Linux does not give an error, but instead silently adjusts the corresponding seconds value for the timer. From Linux 2.6.22 onward, this nonconformance has been repaired: an improper <i>tv_usec</i> value results in an <b>EINVAL</b> error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
