---
title: "tickit_rectset_subtract(3)"
name: "tickit_rectset_subtract"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_subtract/"
description: "tickit_rectset_subtract – subtract a region from a rectangle set"
---

<p>tickit_rectset_subtract – subtract a region from a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_rectset_subtract(TickitRectSet *trs, const TickitRect *rect);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_subtract</b>() ensures that the regions stored by the rectangle set do not include the area given by <i>rect</i>. To do this, it may have to split one or more of the existing regions into smaller fragments, and so may result in more regions being stored.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rectset_subtract</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_new</b>(3), <b>tickit_rectset</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
