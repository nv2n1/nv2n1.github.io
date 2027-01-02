---
title: "tickit_rect_subtract(3)"
name: "tickit_rect_subtract"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_subtract/"
description: "tickit_rect_subtract – obtain the difference of two rectangles"
---

<p>tickit_rect_subtract – obtain the difference of two rectangles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_rect_subtract(TickitRect dst[4],
    const TickitRect *orig, const TickitRect *hole);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_subtract</b>() initialises the rectangle structures given by <i>dst</i> (which must be an array capable of containing at least four rectangle structures) with a set of non-overlapping rectangles covering the same area as that given by <i>orig</i> without covering <i>hole</i>. Depending on the geometry of the given rectangles it will create from zero to four resultant rectangles. It returns the number of rectangular regions initialised into the result array.</p>
<p>If <i>hole</i> completely covers <i>orig</i> then the result will contain no rectangles. If they do not intersect then just <i>orig</i> will be returned. Otherwise, the result will contain non-overlapping horizontal stripes of <i>orig</i> without <i>hole</i>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_subtract</b>() returns the number of rectangles written to <i>dst</i>.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect_intersect</b>(3), <b>tickit_rect_add</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
