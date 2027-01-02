---
title: "tickit_rect_add(3)"
name: "tickit_rect_add"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_add/"
description: "tickit_rect_add – obtain the union sum of two rectangles"
---

<p>tickit_rect_add – obtain the union sum of two rectangles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_rect_add(TickitRect dst[3],
    const TickitRect *a, const TickitRect *b);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_add</b>() initialises the rectangle structures given by <i>dst</i> (which must be an array capable of containing at least three rectangle structures) with a set of non-overlapping rectangles covering the same area as the two given by <i>a</i> and <i>b</i>. Depending on the geometry of the given rectangles it may create one, two, or three resultant rectangles. It returns the number of rectangular regions initialised into the result array.</p>
<p>If the original rectangles do not touch then the result will contain just those two. If they touch then the result will contain the one to three non-overlapping horizontal stripes that cover the same area, in order of increasing line number.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_add</b>() returns the number of rectangles written to <i>dst</i>.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect_intersect</b>(3), <b>tickit_rect_subtract</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
