---

title: "makeacol_depth(3)"
name: "makeacol_depth"
section: "3"
letter: "m"
url: "/docs/linux/man/3-makeacol_depth/"
description: "makeacol, makeacol_depth – Converts RGBA colors into display dependent pixel formats. Allegro game programming library."
---

<p>makeacol, makeacol_depth – Converts RGBA colors into display dependent pixel formats. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int makeacol(int r, int g, int b, int a);
int makeacol_depth(int color_depth, int r, int g, int b, int a);</code></pre><h2>DESCRIPTION</h2>
<p>Convert RGBA colors into display dependent pixel formats. In anything less than a 32-bit mode, these are the same as calling makecol() or makecol_depth(), but by using these routines it is possible to create 32-bit color values that contain a true 8 bit alpha channel along with the red, green, and blue components. You should only use RGBA format colors as the input to draw_trans_sprite() or draw_trans_rle_sprite() after calling set_alpha_blender(), rather than drawing them directly to the screen.</p> <h2>RETURN VALUE</h2>
<p>Returns the requested RGBA quadruplet.</p>
 <h2>SEE ALSO</h2>
<p><b>makecol</b>(3alleg4), <b>makecol_depth</b>(3alleg4), <b>set_alpha_blender</b>(3alleg4), <b>set_write_alpha_blender</b>(3alleg4), <b>exrotscl</b>(3alleg4)</p>
