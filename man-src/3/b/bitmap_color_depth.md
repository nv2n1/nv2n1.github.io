---

title: "bitmap_color_depth(3)"
name: "bitmap_color_depth"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bitmap_color_depth/"
description: "bitmap_color_depth – Returns the color depth of the specified bitmap. Allegro game programming library."
---

<p>bitmap_color_depth – Returns the color depth of the specified bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int bitmap_color_depth(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the color depth of the specified bitmap (8, 15, 16, 24, or 32). Example:</p>

<pre>   switch (bitmap_color_depth(screen)) {
      case 8:
         /* Access screen using optimized 8-bit code. */
         break;
      default:
         /* Use generic slow functions. */
         break;
   }</pre>
 <h2>SEE ALSO</h2>
<p><b>set_color_depth</b>(3alleg4), <b>bitmap_mask_color</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exlights</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>extrans</b>(3alleg4), <b>exupdate</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
