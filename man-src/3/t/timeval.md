---
title: "timeval(3)"
name: "timeval"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timeval/"
description: "timeval – time in seconds and microseconds"
---

<p>timeval – time in seconds and microseconds</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/time.h&gt;
struct timeval {
    time_t       tv_sec;   /* Seconds */
    suseconds_t  tv_usec;  /* Microseconds */
};</code></pre><h2>DESCRIPTION</h2>
<p>Describes times in seconds and microseconds.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>SUSv1, POSIX.1-2001.</p> <h2>NOTES</h2>
<p>The following headers also provide this type: <i>&lt;sys/resource.h&gt;</i>, <i>&lt;sys/select.h&gt;</i>, and <i>&lt;utmpx.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-utimes/">utimes</a></b>(2), <b><a href="/docs/linux/man/3-adjtime/">adjtime</a></b>(3), <b><a href="/docs/linux/man/3-futimes/">futimes</a></b>(3), <b><a href="/docs/linux/man/3-timeradd/">timeradd</a></b>(3), <b><a href="/docs/linux/man/3-suseconds_t/">suseconds_t</a></b>(3type), <b><a href="/docs/linux/man/3-time_t/">time_t</a></b>(3type), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3type)</p>
