---
title: "tickit_rect_bottom(3)"
name: "tickit_rect_bottom"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_bottom/"
description: "tickit_rect_bottom, tickit_rect_right – return the bottom right corner of a rectangle"
---

<p>tickit_rect_bottom, tickit_rect_right – return the bottom right corner of a rectangle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_rect_bottom(const TickitRect *rect);
int tickit_rect_right(const TickitRect *rect);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_bottom</b>() returns the lower extent of the rectangle; returning the first line past the bottom.</p>
<p><b>tickit_rect_right</b>() returns the righthand extent of the rectangle; returning the first column past the righthand edge.</p>
<p>These functions may be static inline.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_bottom</b>() returns a line number as an integer. <b>tickit_rect_right</b>() returns a column number as an integer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
