---
title: "tickit_rectset_get_rects(3)"
name: "tickit_rectset_get_rects"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_get_rects/"
description: "tickit_rectset_rects, tickit_rectset_get_rects – obtain the regions from a rectangle set"
---

<p>tickit_rectset_rects, tickit_rectset_get_rects – obtain the regions from a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
size_t tickit_rectset_rects(const TickitRectSet *trs);
size_t tickit_rectset_get_rect(const TickitRectSet *trs,
    size_t i, TickitRect *rect);
size_t tickit_rectset_get_rects(const TickitRectSet *trs,
    TickitRect rects[], size_t n);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_rects</b>() returns the number of rectangular regions stored by the rectangle set.</p>
<p><b>tickit_rectset_get_rect</b>() copies the region representing the rectangle at index <i>i</i> into the variable pointed to by <i>rect</i>, and returns 1. If <i>i</i> is an invalid index for this set then 0 is returned instead.</p>
<p><b>tickit_rectset_get_rects</b>() copies at most <i>n</i> regions into the array given by <i>rects</i>, and returns the number of regions it copied (which may be fewer than the total stored, if the array was of insufficient size).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rectset_rects</b>() returns an integer giving the number of stored regions. <b>tickit_rectset_get_rect</b>() and <b>tickit_rectset_get_rects</b>() return the number of regions copied.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_new</b>(3), <b>tickit_rectset</b>(7), <b>tickit</b>(7)</p>
