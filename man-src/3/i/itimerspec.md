---
title: "itimerspec(3)"
name: "itimerspec"
section: "3"
letter: "i"
url: "/docs/linux/man/3-itimerspec/"
description: "itimerspec – interval for a timer with nanosecond precision"
---

<p>itimerspec – interval for a timer with nanosecond precision</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
struct itimerspec {
    struct timespec  it_interval;  /* Interval for periodic timer */
    struct timespec  it_value;     /* Initial expiration */
};</code></pre><h2>DESCRIPTION</h2>
<p>Describes the initial expiration of a timer, and its interval, in seconds and nanoseconds.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3type)</p>
