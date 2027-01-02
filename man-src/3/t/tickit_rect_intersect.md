---
title: "tickit_rect_intersect(3)"
name: "tickit_rect_intersect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_intersect/"
description: "tickit_rect_intersect – obtain the intersection of two rectangles"
---

<p>tickit_rect_intersect – obtain the intersection of two rectangles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_rect_intersect(TickitRect *dst,
     const TickitRect *a, const TickitRect *b);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_intersect</b>() tests if the two rectangles given by <i>a</i> and <i>b</i> intersect and if so, initialises the rectangle structure given by <i>dst</i> to contain it. It returns true if it did this. If the two given rectangles do not intersect then it returns false and does not modify the structure given by <i>dst</i>.</p>
<p><i>dst</i> may be equal to either <i>a</i> or <i>b</i>, or it may refer to a distinct rectangle structure. The two source rectangles are read before the result is written.</p>
<p>To simply test if two given rectangles intersect without obtaining the actual intersection region, use <b>tickit_rect_intersects</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_intersect</b>() returns true if the rectangles intersect, and false if not.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect_intersects</b>(3), <b>tickit_rect_add</b>(3), <b>tickit_rect_subtract</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
