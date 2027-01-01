---
title: "is_same_bitmap(3)"
name: "is_same_bitmap"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_same_bitmap/"
description: "is_same_bitmap – Tells if two bitmaps describe the same drawing surface. Allegro game programming library."
---

<p>is_same_bitmap – Tells if two bitmaps describe the same drawing surface. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int is_same_bitmap(BITMAP *bmp1, BITMAP *bmp2);</code></pre><h2>DESCRIPTION</h2>
<p>Returns TRUE if the two bitmaps describe the same drawing surface, ie. the pointers are equal, one is a sub-bitmap of the other, or they are both sub-bitmaps of a common parent.</p>
 <h2>SEE ALSO</h2>
<p><b>create_sub_bitmap</b>(3alleg4)</p>
