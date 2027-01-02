---
title: "tickit_rectset_translate(3)"
name: "tickit_rectset_translate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_translate/"
description: "tickit_rectset_translate – move all the rectangles in a rectangle set"
---

<p>tickit_rectset_translate – move all the rectangles in a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_rectset_translate(TickitRectSet *trs, int downward, int rightward);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_translate</b>() moves every rectangle in the rectangle set by the given offset. The number of rectangles in the set is not affected by this operation, and since the set has no concept of boundaries, no clipping will take place.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rectset_translate</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_new</b>(3), <b>tickit_rectset</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
