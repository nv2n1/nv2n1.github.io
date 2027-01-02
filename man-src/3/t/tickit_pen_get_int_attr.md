---
title: "tickit_pen_get_int_attr(3)"
name: "tickit_pen_get_int_attr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_get_int_attr/"
description: "tickit_pen_get_int_attr, tickit_pen_set_int_attr – manipulate an integer pen attribute"
---

<p>tickit_pen_get_int_attr, tickit_pen_set_int_attr – manipulate an integer pen attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_pen_get_int_attr(TickitPen *pen, TickitPenAttr attr);
void tickit_pen_set_int_attr(TickitPen *pen, TickitPenAttr attr, int val);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_get_int_attr</b>() returns the current value of the given integer attribute on the pen, or 0 if that attribute is not defined.</p>
<p><b>tickit_pen_set_int_attr</b>() provides a new value for the given integer attribute on the pen. It will invoke the <b>TICKIT_EV_CHANGE</b> event on the pen instance.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_get_int_attr</b>() returns an integer value. <b>tickit_pen_set_int_attr</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_has_attr</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_clear_attr</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
