---
title: "tickit_rectset_contains(3)"
name: "tickit_rectset_contains"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_contains/"
description: "tickit_rectset_contains – test if an area is contained by a rectangle set"
---

<p>tickit_rectset_contains – test if an area is contained by a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_rectset_contains(const TickitRectSet *trs, const TickitRect *rect);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_contains</b>() tests whether the area given by <i>rect</i> is entirely contained by one or more regions in the rectangle set.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rectset_contains</b>() returns a true value if the given area is entirely covered by one or more regions, or false if at least some portion of it remains uncovered.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_new</b>(3), <b>tickit_rectset</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
