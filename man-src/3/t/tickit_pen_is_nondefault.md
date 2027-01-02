---
title: "tickit_pen_is_nondefault(3)"
name: "tickit_pen_is_nondefault"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_is_nondefault/"
description: "tickit_pen_is_nonempty, tickit_pen_is_nondefault – test if a pen has attributes defined"
---

<p>tickit_pen_is_nonempty, tickit_pen_is_nondefault – test if a pen has attributes defined</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_pen_is_nonempty(TickitPen *pen);
bool tickit_pen_is_nondefault(TickitPen *pen);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_is_nonempty</b>() tests whether a pen instance has any attribute defined on it. It returns true even if those attributes take default values.</p>
<p><b>tickit_pen_is_nondefault</b>() tests whether a pen instance has any attribute with non-default values defined on it. It false if the pen has no defined attributes, or all of the defined attributes take only the default value for their type.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_is_nonempty</b>() and <b>tickit_pen_is_nondefault</b>() return a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_int_attr</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_clear</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
