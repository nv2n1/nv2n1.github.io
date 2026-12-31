---
title: "set_palette_range(3)"
name: "set_palette_range"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_palette_range/"
description: "set_palette_range – Sets a specific range of the palette. Allegro game programming library."
---

<p>set_palette_range – Sets a specific range of the palette. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_palette_range(const PALETTE p, int from, int to, int vsync);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the palette entries between from and to (inclusive: pass 0 and 255 to set the entire palette). If vsync is set it waits for the vertical retrace, otherwise it sets the colors immediately. Example:</p>

<pre>   PALETTE palette;
   ...
   /* Modify the first 16 entries. */
   change_first_16_colors(palette);
   /* Now update them waiting for vsync. */
   set_palette_range(palette, 0, 15, 1);</pre>
 <h2>SEE ALSO</h2>
<p><b>set_palette</b>(3alleg4), <b>get_palette_range</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
