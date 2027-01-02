---
title: "tickit_rect_init_bounded(3)"
name: "tickit_rect_init_bounded"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_init_bounded/"
description: "tickit_rect_init_sized, tickit_rect_init_bounded – initialise a rectangle struct"
---

<p>tickit_rect_init_sized, tickit_rect_init_bounded – initialise a rectangle struct</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_rect_init_sized(TickitRect *rect, int top, int left,
    int lines, int cols);
void tickit_rect_init_bounded(TickitRect *rect, int top, int left,
    int bottom, int right);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_init_sized</b>() initialises a <b>TickitRect</b> structure to contain the given top left corner and size. It is equivalent to just initialising the four fields individually, but is included in the API for completeness.</p>
<p><b>tickit_rect_init_bounded</b>() initialises a <b>TickitRect</b> structure to contain the given top left and bottom right bounds.</p> <h2>RETURN VALUE</h2>
<p>Neither function returns a value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_bottom</b>(3), <b>tickit_rect_right</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
