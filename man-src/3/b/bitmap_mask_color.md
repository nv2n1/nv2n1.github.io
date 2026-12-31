---

title: "bitmap_mask_color(3)"
name: "bitmap_mask_color"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bitmap_mask_color/"
description: "bitmap_mask_color – Returns the mask color of the specified bitmap. Allegro game programming library."
---

<p>bitmap_mask_color – Returns the mask color of the specified bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int bitmap_mask_color(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the mask color for the specified bitmap (the value which is skipped when drawing sprites). For 256-color bitmaps this is zero, and for truecolor bitmaps it is bright pink (maximum red and blue, zero green). A frequent use of this function is to clear a bitmap with the mask color so you can later use this bitmap with masked_blit() or draw_sprite() after drawing other stuff on it. Example:</p>

<pre>   /* Replace mask color with another color. */
   for (y = 0; y h; y++)
      for (x = 0; x w; x++)
         if (getpixel(bmp, x, y) == bitmap_mask_color(bmp))
            putpixel(bmp, x, y, another_color);</pre>
 <h2>SEE ALSO</h2>
<p><b>MASK_COLOR_8</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>bitmap_color_depth</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exmouse</b>(3alleg4), <b>expat</b>(3alleg4)</p>
