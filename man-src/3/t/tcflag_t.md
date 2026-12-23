---
title: "tcflag_t(3)"
name: "tcflag_t"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcflag_t/"
description: "cc_t, speed_t, tcflag_t – terminal special characters, baud rates, modes"
---

<p>cc_t, speed_t, tcflag_t – terminal special characters, baud rates, modes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termios.h&gt;
typedef /* ... */ cc_t;
typedef /* ... */ speed_t;
typedef /* ... */ tcflag_t;</code></pre><h2>DESCRIPTION</h2>
<p><i>cc_t</i> is used for terminal special characters, <i>speed_t</i> for baud rates, and <i>tcflag_t</i> for modes.</p>
<p>All are unsigned integer types.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-1988.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type), <b>termios</b>(7)</p>
