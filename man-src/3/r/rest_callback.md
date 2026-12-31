---
title: "rest_callback(3)"
name: "rest_callback"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rest_callback/"
description: "rest_callback – Like rest(), but calls the callback during the wait. Allegro game programming library."
---

<p>rest_callback – Like rest(), but calls the callback during the wait. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void rest_callback(long time, void (*callback)())</code></pre><h2>DESCRIPTION</h2>
<p>Like rest(), but for non-zero values continually calls the specified function while it is waiting for the required time to elapse. If the provided `callback' parameter is NULL, this function does exactly the same thing as calling rest().</p>

 <h2>SEE ALSO</h2>
<p><b>install_timer</b>(3alleg4), <b>rest</b>(3alleg4)</p>
