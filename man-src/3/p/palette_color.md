---
title: "palette_color(3)"
name: "palette_color"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palette_color/"
description: "palette_color – Maps palette indexes into the current pixel format colors. Allegro game programming library."
---

<p>palette_color – Maps palette indexes into the current pixel format colors. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int palette_color[256];</code></pre><h2>DESCRIPTION</h2>
<p>Table mapping palette index colors (0-255) into whatever pixel format is being used by the current display mode. In a 256-color mode this just maps onto the array index. In truecolor modes it looks up the specified entry in the current palette, and converts that RGB value into the appropriate packed pixel format. Example:</p>

<pre>   set_color_depth(32);
   ...
   set_palette(desktop_palette);
   /* Put a pixel with the color 2 (green) of the palette */
   putpixel(screen, 100, 100, palette_color[2]);</pre>
 <h2>SEE ALSO</h2>
<p><b>set_palette</b>(3alleg4), <b>makecol</b>(3alleg4), <b>set_color_depth</b>(3alleg4)</p>
