---
title: "retrace_count(3)"
name: "retrace_count"
section: "3"
letter: "r"
url: "/docs/linux/man/3-retrace_count/"
description: "retrace_count – Retrace count simulator. Allegro game programming library."
---

<p>retrace_count – Retrace count simulator. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern volatile int retrace_count;</code></pre><h2>DESCRIPTION</h2>
<p>If the retrace simulator is installed, this count is incremented on each vertical retrace; otherwise, if the refresh rate is known, the count is incremented at the same rate (ignoring retraces); otherwise, it is incremented 70 times a second. This provides a way of controlling the speed of your program without installing user timer functions.</p>
 <h2>SEE ALSO</h2>
<p><b>ex3d</b>(3alleg4), <b>exblend</b>(3alleg4), <b>exdbuf</b>(3alleg4), <b>exflip</b>(3alleg4), <b>exlights</b>(3alleg4)</p>
