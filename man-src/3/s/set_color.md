---
title: "set_color(3)"
name: "set_color"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_color/"
description: "set_color – Sets the specified palette entry to the specified RGB triplet. Allegro game programming library."
---

<p>set_color – Sets the specified palette entry to the specified RGB triplet. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_color(int index, const RGB *p);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the specified palette entry to the specified RGB triplet. Unlike the other palette functions this doesn't do any retrace synchronisation, so you should call vsync() before it to prevent snow problems. Example:</p>

<pre>   RGB rgb;
   ...
   vsync();
   set_color(192, &amp;rgb);</pre>
 <h2>SEE ALSO</h2>
<p><b>set_palette</b>(3alleg4), <b>get_color</b>(3alleg4), <b>_set_color</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>exscroll</b>(3alleg4)</p>
