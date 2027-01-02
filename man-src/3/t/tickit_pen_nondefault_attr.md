---
title: "tickit_pen_nondefault_attr(3)"
name: "tickit_pen_nondefault_attr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_nondefault_attr/"
description: "tickit_pen_has_attr – test if a pen has a given attribute"
---

<p>tickit_pen_has_attr – test if a pen has a given attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_pen_has_attr(TickitPen *pen, TickitPenAttr attr);
bool tickit_pen_nondefault_attr(TickitPen *pen, TickitPenAttr attr);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_has_attr</b>() tests whether a pen instance has a given attribute defined on it. It returns true if the corresponding <b>tickit_pen_set_*_attr</b>() function has been called since construction, or the last time it was cleared. This is true even if the attribute has been set to its default value.</p>
<p><b>tickit_pen_nondefault_attr</b>() tests whether a pen instance has a given attribute defined with a non-default value. It returns true if the attribute is set to a value that is not the default, or false if the attribute is absent, or set to the default value for that attribute type.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_has_attr</b>() and <b>tickit_pen_nondefault_attr</b>() return a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_int_attr</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_clear_attr</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
