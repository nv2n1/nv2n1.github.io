---
title: "tickit_pen_clear_attr(3)"
name: "tickit_pen_clear_attr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_clear_attr/"
description: "tickit_pen_clear, tickit_pen_clear_attr – remove pen attributes"
---

<p>tickit_pen_clear, tickit_pen_clear_attr – remove pen attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_pen_clear(TickitPen *pen);
void tickit_pen_clear_attr(TickitPen *pen, TickitPenAttr attr);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_clear</b>() removes all the attributes from the pen instance.</p>
<p><b>tickit_pen_clear_attr</b>() removes the given attribute from the pen instance. After calling this function, <b>tickit_pen_has_attr</b>(3) will return false for this attribute.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_has_attr</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_int_attr</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
