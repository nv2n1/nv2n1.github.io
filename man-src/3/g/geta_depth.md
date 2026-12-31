---

title: "geta_depth(3)"
name: "geta_depth"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geta_depth/"
description: "getr_depth, getg_depth, getb_depth, geta_depth – Extract a color component from a color in a specified pixel format. Allegro game programming library."
---

<p>getr_depth, getg_depth, getb_depth, geta_depth – Extract a color component from a color in a specified pixel format. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int getr_depth(int color_depth, int c);
int getg_depth(int color_depth, int c);
int getb_depth(int color_depth, int c);
int geta_depth(int color_depth, int c);</code></pre><h2>DESCRIPTION</h2>
<p>Given a color in the format being used by the specified color depth, these functions extract one of the red, green, blue, or alpha components (ranging 0-255). The alpha part is only meaningful for 32-bit pixels. Example:</p>

<pre>   int r, g, b, color_value, bpp;
   
   bpp = bitmap_color_depth(bitmap);
   color_value = getpixel(bitmap, 100, 100);
   r = getr_depth(bpp, color_value);
   g = getg_depth(bpp, color_value);
   b = getb_depth(bpp, color_value);</pre>
 <h2>SEE ALSO</h2>
<p><b>getr</b>(3alleg4), <b>getr8</b>(3alleg4), <b>geta32</b>(3alleg4), <b>makecol</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>exlights</b>(3alleg4)</p>
