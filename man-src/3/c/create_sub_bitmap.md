---

title: "create_sub_bitmap(3)"
name: "create_sub_bitmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_sub_bitmap/"
description: "create_sub_bitmap – Creates a memory sub bitmap. Allegro game programming library."
---

<p>create_sub_bitmap – Creates a memory sub bitmap. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *create_sub_bitmap(BITMAP *parent, int x, y, width, height);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a sub-bitmap, ie. a bitmap sharing drawing memory with a pre-existing bitmap, but possibly with a different size and clipping settings. When creating a sub-bitmap of the mode-X screen, the x position must be a multiple of four. The sub-bitmap width and height can extend beyond the right and bottom edges of the parent (they will be clipped), but the origin point must lie within the parent region.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the created sub bitmap, or NULL if the sub bitmap could not be created. Remember to free the sub bitmap before freeing the parent bitmap to avoid memory leaks and potential crashes accessing memory which has been freed.</p>
 <h2>SEE ALSO</h2>
<p><b>create_bitmap</b>(3alleg4), <b>create_bitmap_ex</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>is_sub_bitmap</b>(3alleg4), <b>clear_bitmap</b>(3alleg4), <b>clear_to_color</b>(3alleg4), <b>expat</b>(3alleg4), <b>exscroll</b>(3alleg4), <b>exswitch</b>(3alleg4)</p>
