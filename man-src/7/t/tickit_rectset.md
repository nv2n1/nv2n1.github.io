---
title: "tickit_rectset(7)"
name: "tickit_rectset"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_rectset/"
description: "TickitRectSet – store a collection of rectangular areas"
---

<p>TickitRectSet – store a collection of rectangular areas</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct TickitRectSet;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>TickitRectSet</b> instance stores a collection of rectangular areas as non-overlapping regions. Mutation operations allow areas to be added or subtracted. Query operations allow testing for area containment, intersection, or iterating the stored regions.</p> <h2>FUNCTIONS</h2>
<p>A new <b>TickitRectSet</b> instance is created using the <b>tickit_rectset_new</b>(3) function, and destroyed using <b>tickit_rectset_destroy</b>(3).</p>
<p>Rectangular areas can be added using <b>tickit_rectset_add</b>(3) and subtracted using <b>tickit_rectset_subtract</b>(3). The <b>TickitRectSet</b> can be emptied of regions entirely by using <b>tickit_rectset_clear</b>(3). The entire set of regions can be uniformly moved using <b>tickit_rectset_translate</b>(3).</p>
<p>The stored regions can be queried by using <b>tickit_rectset_rects</b>(3) and <b>tickit_rectset_get_rects</b>(3). An area can be tested to see if it is entirely contained in the set using <b>tickit_rectset_contains</b>(3), or that it intersects at all using <b>tickit_rectset_intersects</b>(3).</p>
