---

title: "is_inside_bitmap(3)"
name: "is_inside_bitmap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_inside_bitmap/"
description: "is_inside_bitmap – Tells if a point is inside a bitmap. Allegro game programming library."
---

<p>is_inside_bitmap – Tells if a point is inside a bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int is_inside_bitmap(BITMAP *bmp, int x, int y, int clip);</code></pre><h2>DESCRIPTION</h2>
<p>Returns non-zero if point (x, y) lies inside the bitmap. If `clip' is non-zero, the function compares the coordinates with the clipping rectangle, that is it returns non-zero if the point lies inside the clipping rectangle or if clipping is disabled for the bitmap. If `clip' is zero, the function compares the coordinates with the actual dimensions of the bitmap.</p>

 <h2>SEE ALSO</h2>
<p><b>set_clip_rect</b>(3alleg4), <b>set_clip_state</b>(3alleg4), <b>getpixel</b>(3alleg4)</p>
