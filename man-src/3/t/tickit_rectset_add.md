---
title: "tickit_rectset_add(3)"
name: "tickit_rectset_add"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rectset_add/"
description: "tickit_rectset_add – add an area to a rectangle set"
---

<p>tickit_rectset_add – add an area to a rectangle set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_rectset_add(TickitRectSet *trs, const TickitRect *rect);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rectset_add</b>() ensures that the regions stored by the rectangle set includes the area given by <i>rect</i>. Since the rectangle set stores a set of non-overlapping regions, it may have to split the newly-added area into smaller pieces, to ensure the regions do not overlap. Since it merges neighbours where possible it can also result in fewer regions being stored.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rectset_add</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rectset_new</b>(3), <b>tickit_rectset</b>(7), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
