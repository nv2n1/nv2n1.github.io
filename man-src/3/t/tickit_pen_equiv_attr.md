---
title: "tickit_pen_equiv_attr(3)"
name: "tickit_pen_equiv_attr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_equiv_attr/"
description: "tickit_pen_equiv_attr – test if two pens have an equivalent attribute value"
---

<p>tickit_pen_equiv_attr – test if two pens have an equivalent attribute value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_pen_equiv_attr(TickitPen *a, TickitPen *b,
    TickitPenAttr attr);
bool tickit_pen_equiv(TickitPen *a, TickitPen *b)</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_equiv_attr</b>() tests whether two given pen instances have equivalent values for given attribute. It returns true if neither pen has the attribute defined, or if both have it defined to the same value.</p>
<p><b>tickit_pen_equiv</b>() tests whether two given pen instances have equivalent values for all attributes.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_equiv_attr</b>() and <b>tickit_pen_equiv</b>() return a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_int_attr</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_clear_attr</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
