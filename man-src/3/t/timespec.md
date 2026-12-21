---
title: "timespec(3)"
name: "timespec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timespec/"
description: "timespec – time in seconds and nanoseconds"
---

<p>timespec – time in seconds and nanoseconds</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
struct timespec {
    time_t     tv_sec;   /* Seconds */
    /* ... */  tv_nsec;  /* Nanoseconds [0, 999'999'999] */
};</code></pre><h2>DESCRIPTION</h2>
<p>Describes times in seconds and nanoseconds.</p>
<p><i>tv_nsec</i> is of an implementation-defined signed type capable of holding the specified range. Under glibc, this is usually <i>long</i>, and <i>long long</i> on X32. It can be safely down-cast to any concrete 32-bit integer type for processing.</p> <h2>VERSIONS</h2>
<p>Prior to C23, <i>tv_nsec</i> was <i>long</i>.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996.</p> <h2>NOTES</h2>
<p>The following headers also provide this type: <i>&lt;aio.h&gt;</i>, <i>&lt;mqueue.h&gt;</i>, <i>&lt;sched.h&gt;</i>, <i>&lt;signal.h&gt;</i>, <i>&lt;sys/select.h&gt;</i>, and <i>&lt;sys/stat.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-nanosleep/">nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_gettime/">timerfd_gettime</a></b>(2), <b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2), <b><a href="/docs/linux/man/3-time_t/">time_t</a></b>(3type), <b><a href="/docs/linux/man/3-timeval/">timeval</a></b>(3type)</p>
