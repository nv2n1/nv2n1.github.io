---
title: "tickit_rect_contains(3)"
name: "tickit_rect_contains"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_rect_contains/"
description: "tickit_rect_contains – test if one rectangle entirely contains another"
---

<p>tickit_rect_contains – test if one rectangle entirely contains another</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_rect_contains(const TickitRect *large, const TickitRect *small);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_rect_contains</b>() tests whether the rectangle given by <i>large</i> entirely contains the rectangle given by <i>small</i>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_rect_contains</b>() returns a boolean value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_rect_init_sized</b>(3), <b>tickit_rect_init_bounded</b>(3), <b>tickit_rect_intersects</b>(3), <b>tickit_rect</b>(7), <b>tickit</b>(7)</p>
