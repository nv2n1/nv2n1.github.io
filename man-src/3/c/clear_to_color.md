---
title: "clear_to_color(3)"
name: "clear_to_color"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clear_to_color/"
description: "clear_to_color – Clears the bitmap to the specified color. Allegro game programming library."
---

<p>clear_to_color – Clears the bitmap to the specified color. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void clear_to_color(BITMAP *bitmap, int color);</code></pre><h2>DESCRIPTION</h2>
<p>Clears the bitmap to the specified color. Example:</p>

<pre>   /* Clear the screen to red. */
   clear_to_color(bmp, makecol(255, 0, 0));</pre>
 <h2>SEE ALSO</h2>
<p><b>clear_bitmap</b>(3alleg4), <b>makecol</b>(3alleg4)</p>
