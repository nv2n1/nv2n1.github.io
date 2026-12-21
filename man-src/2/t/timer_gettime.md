---

title: "timer_gettime(2)"
name: "timer_gettime"
section: "2"
letter: "t"
url: "/docs/linux/man/2-timer_gettime/"
description: "timer_settime, timer_gettime – arm/disarm and fetch state of POSIX per-process timer"
---

<p>timer_settime, timer_gettime – arm/disarm and fetch state of POSIX per-process timer</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int timer_gettime(timer_t timerid, struct itimerspec *curr_value);
int timer_settime(timer_t timerid, int flags,
                  const struct itimerspec *restrict new_value,
                  struct itimerspec *_Nullable restrict old_value);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>timer_settime(), timer_gettime():</p><pre><code>    _POSIX_C_SOURCE &gt;= 199309L</code></pre><h2>DESCRIPTION</h2>
<p><b>timer_settime</b>() arms or disarms the timer identified by <i>timerid</i>. The <i>new_value</i> argument is pointer to an <i>itimerspec</i> structure that specifies the new initial value and the new interval for the timer. The <i>itimerspec</i> structure is described in <b>itimerspec</b>(3type).</p>
<p>Each of the substructures of the <i>itimerspec</i> structure is a <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3) structure that allows a time value to be specified in seconds and nanoseconds. These time values are measured according to the clock that was specified when the timer was created by <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</p>
<p>If <i>new_value-&gt;it_value</i> specifies a nonzero value (i.e., either subfield is nonzero), then <b>timer_settime</b>() arms (starts) the timer, setting it to initially expire at the given time. (If the timer was already armed, then the previous settings are overwritten.) If <i>new_value-&gt;it_value</i> specifies a zero value (i.e., both subfields are zero), then the timer is disarmed.</p>
<p>The <i>new_value-&gt;it_interval</i> field specifies the period of the timer, in seconds and nanoseconds. If this field is nonzero, then each time that an armed timer expires, the timer is reloaded from the value specified in <i>new_value-&gt;it_interval</i>. If <i>new_value-&gt;it_interval</i> specifies a zero value, then the timer expires just once, at the time specified by <i>it_value</i>.</p>
<p>By default, the initial expiration time specified in <i>new_value-&gt;it_value</i> is interpreted relative to the current time on the timer's clock at the time of the call. This can be modified by specifying <b>TIMER_ABSTIME</b> in <i>flags</i>, in which case <i>new_value-&gt;it_value</i> is interpreted as an absolute value as measured on the timer's clock; that is, the timer will expire when the clock value reaches the value specified by <i>new_value-&gt;it_value</i>. If the specified absolute time has already passed, then the timer expires immediately, and the overrun count (see <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2)) will be set correctly.</p>
<p>If the value of the <b>CLOCK_REALTIME</b> clock is adjusted while an absolute timer based on that clock is armed, then the expiration of the timer will be appropriately adjusted. Adjustments to the <b>CLOCK_REALTIME</b> clock have no effect on relative timers based on that clock.</p>
<p>If <i>old_value</i> is not NULL, then it points to a buffer that is used to return the previous interval of the timer (in <i>old_value-&gt;it_interval</i>) and the amount of time until the timer would previously have next expired (in <i>old_value-&gt;it_value</i>).</p>
<p><b>timer_gettime</b>() returns the time until next expiration, and the interval, for the timer specified by <i>timerid</i>, in the buffer pointed to by <i>curr_value</i>. The time remaining until the next timer expiration is returned in <i>curr_value-&gt;it_value</i>; this is always a relative value, regardless of whether the <b>TIMER_ABSTIME</b> flag was used when arming the timer. If the value returned in <i>curr_value-&gt;it_value</i> is zero, then the timer is currently disarmed. The timer interval is returned in <i>curr_value-&gt;it_interval</i>. If the value returned in <i>curr_value-&gt;it_interval</i> is zero, then this is a &quot;one-shot&quot; timer.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>timer_settime</b>() and <b>timer_gettime</b>() return 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions may fail with the following errors:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>new_value</i>, <i>old_value</i>, or <i>curr_value</i> is not a valid pointer.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>timerid</i> is invalid.</dd>
</dl>
<p><b>timer_settime</b>() may fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>new_value.it_value</i> is negative; or <i>new_value.it_value.tv_nsec</i> is negative or greater than 999,999,999.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>Linux 2.6. POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
