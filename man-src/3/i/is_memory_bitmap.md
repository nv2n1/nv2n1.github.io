---

title: "is_memory_bitmap(3)"
name: "is_memory_bitmap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_memory_bitmap/"
description: "is_memory_bitmap – Tells if a bitmap is a memory bitmap. Allegro game programming library."
---

<p>is_memory_bitmap – Tells if a bitmap is a memory bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int is_memory_bitmap(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Returns TRUE if bmp is a memory bitmap, ie. it was created by calling create_bitmap() or loaded from a grabber datafile or image file. Memory bitmaps can be accessed directly via the line pointers in the bitmap structure, eg. bmp-&gt;line[y][x] = color.</p>
 <h2>SEE ALSO</h2>
<p><b>is_linear_bitmap</b>(3alleg4), <b>is_planar_bitmap</b>(3alleg4)</p>
