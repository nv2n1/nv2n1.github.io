---
title: "rest(3)"
name: "rest"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rest/"
description: "rest – Waits a specified number of milliseconds or yields CPU. Allegro game programming library."
---

<p>rest – Waits a specified number of milliseconds or yields CPU. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void rest(unsigned int time);</code></pre><h2>DESCRIPTION</h2>
<p>This function waits for the specified number of milliseconds.</p>
<p>Passing 0 as parameter will not wait, but just yield. This can be useful in order to &quot;play nice&quot; with other processes. Other values will cause CPU time to be dropped on most platforms. This will look better to users, and also does things like saving battery power and making fans less noisy.</p>
<p>Note that calling this inside your active game loop is a bad idea, as you never know when the OS will give you the CPU back, so you could end up missing the vertical retrace and skipping frames. On the other hand, on multitasking operating systems it is good form to give up the CPU for a while if you will not be using it.</p>
 <h2>SEE ALSO</h2>
<p><b>install_timer</b>(3alleg4), <b>rest_callback</b>(3alleg4), <b>vsync</b>(3alleg4), <b>d_yield_proc</b>(3alleg4)</p>
