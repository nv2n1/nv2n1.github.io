---
title: "set_palette(3)"
name: "set_palette"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_palette/"
description: "set_palette – Sets the entire palette of 256 colors. Allegro game programming library."
---

<p>set_palette – Sets the entire palette of 256 colors. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void set_palette(const PALETTE p);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the entire palette of 256 colors. You should provide an array of 256 RGB structures. Unlike set_color(), there is no need to call vsync() before this function. Example:</p>

<pre>   BITMAP *bmp;
   PALETTE palette;
   ...
   bmp = load_bitmap(filename, palette);
   if (!bmp)
      abort_on_error(&quot;Couldn't load bitmap!&quot;);
   set_palette(palette);</pre>
 <h2>SEE ALSO</h2>
<p><b>set_gfx_mode</b>(3alleg4), <b>set_palette_range</b>(3alleg4), <b>set_color</b>(3alleg4), <b>get_palette</b>(3alleg4), <b>select_palette</b>(3alleg4), <b>palette_color</b>(3alleg4)</p>
