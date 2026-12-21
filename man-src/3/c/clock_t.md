---

title: "clock_t(3)"
name: "clock_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clock_t/"
description: "clock_t – system time"
---

<p>clock_t – system time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
typedef /* ... */ clock_t;</code></pre><h2>DESCRIPTION</h2>
<p>Used for system time in clock ticks or <b>CLOCKS_PER_SEC</b> (defined in <i>&lt;time.h&gt;</i>). According to POSIX, it is an integer type or a real-floating type.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>C89, POSIX.1-1988.</p> <h2>NOTES</h2>
<p>The following headers also provide this type: <i>&lt;sys/types.h&gt;</i> and <i>&lt;sys/times.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-times/">times</a></b>(2), <b><a href="/docs/linux/man/3-clock/">clock</a></b>(3)</p>
