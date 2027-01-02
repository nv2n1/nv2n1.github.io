---
title: "tickit_rectset_intersects(3)"
name: "tickit_rectset_intersects"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_intersects/"
description: "tickit_rectset_intersects – test if a region intersects with a rectangle set"
---

<p>tickit_rectset_intersects – test if a region intersects with a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_rectset_intersects(const TickitRectSet *trs, const TickitRect *rect);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_intersects</b>() tests whether the area given by <i>rect</i> intersects with one or more regions in the rectangle set.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rectset_intersects</b>() returns a true value if the the given area intersects with one or more regions, or false if it does not intersect with any.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_new</b>(3), <b>tickit_rectset</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
