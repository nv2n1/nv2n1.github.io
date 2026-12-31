---

title: "getpixel(3)"
name: "getpixel"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpixel/"
description: "getpixel – Reads a pixel from a bitmap. Allegro game programming library."
---

<p>getpixel – Reads a pixel from a bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int getpixel(BITMAP *bmp, int x, int y);</code></pre><h2>DESCRIPTION</h2>
<p>Reads a pixel from point (x, y) in the bitmap.</p> <h2>RETURN VALUE</h2>
<p>Returns -1 if the point lies outside the bitmap (ignoring the clipping rectangle), otherwise the value of the pixel in the color format of the bitmap.</p>
<p>Warning: -1 is also a valid value for pixels contained in 32-bit bitmaps with alpha channel (when R,G,B,A are all equal to 255) so you can't use the test against -1 as a predicate for such bitmaps. In this cases, the only reliable predicate is is_inside_bitmap().</p>
<p>To extract the individual color components, use the getr() / getg() / getb() / geta() family of functions.</p>
 <h2>SEE ALSO</h2>
<p><b>putpixel</b>(3alleg4), <b>_getpixel</b>(3alleg4), <b>is_inside_bitmap</b>(3alleg4), <b>getr</b>(3alleg4), <b>getg</b>(3alleg4), <b>getb</b>(3alleg4), <b>geta</b>(3alleg4), <b>ex12bit</b>(3alleg4), <b>exalpha</b>(3alleg4), <b>exflame</b>(3alleg4), <b>exlights</b>(3alleg4)</p>
