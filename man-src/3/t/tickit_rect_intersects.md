---
title: "tickit_rect_intersects(3)"
name: "tickit_rect_intersects"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_intersects/"
description: "tickit_rect_intersects – test if two rectangles intersect"
---

<p>tickit_rect_intersects – test if two rectangles intersect</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_rect_intersects(const TickitRect *a, const TickitRect *b);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_intersects</b>() tests whether the two given rectangles intersect at all. It returns true if there is a non-empty rectangular region in common covered by both rectangles. <b>tickit_rect_intersect</b>(3) can be used to obtain this intersection as well as performing the intersection test itself.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_contains</b>() returns a boolean value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect_contains</b>(3), <b>tickit_rect_intersect</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
