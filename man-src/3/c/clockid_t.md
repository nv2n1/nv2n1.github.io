---

title: "clockid_t(3)"
name: "clockid_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clockid_t/"
description: "clockid_t – clock ID for the clock and timer functions"
---

<p>clockid_t – clock ID for the clock and timer functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
typedef /* ... */ clockid_t;</code></pre><h2>DESCRIPTION</h2>
<p>Used for clock ID type in the clock and timer functions. It is defined as an arithmetic type.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996.</p> <h2>NOTES</h2>
<p>The following header also provides this type: <i>&lt;time.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_adjtime/">clock_adjtime</a></b>(2), <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2), <b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/3-clock_getcpuclockid/">clock_getcpuclockid</a></b>(3)</p>
