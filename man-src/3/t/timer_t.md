---
title: "timer_t(3)"
name: "timer_t"
section: "3"
letter: "t"
url: "/docs/linux/man/3-timer_t/"
description: "timer_t – timer ID"
---

<p>timer_t – timer ID</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
typedef /* ... */  timer_t;</code></pre><h2>DESCRIPTION</h2>
<p>Used for timer ID returned by <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1996.</p> <h2>NOTES</h2>
<p>The following header also provides <i>timer_t</i>: <i>&lt;time.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_delete/">timer_delete</a></b>(2), <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2)</p>
