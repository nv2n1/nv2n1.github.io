---
title: "tickit_pen_copy_attr(3)"
name: "tickit_pen_copy_attr"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_copy_attr/"
description: "tickit_pen_copy, tickit_pen_copy_attr – copy attributes from one pen to another"
---

<p>tickit_pen_copy, tickit_pen_copy_attr – copy attributes from one pen to another</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_pen_copy(TickitPen *dst, TickitPen *src,
    bool overwrite);
void tickit_pen_copy_attr(TickitPen *dst, TickitPen *src,
    TickitPenAttr attr);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_copy</b>() copies attributes that are defined on <i>src</i> into <i>dst</i>. If an attribute is already defined on <i>dst</i> then it will only be changed if <i>overwrite</i> is true; otherwise the existing value will be left alone. It will invoke the <b>TICKIT_EV_CHANGE</b> event on the <i>dst</i> pen instance if the value of at least one attribute has actually changed.</p>
<p><b>tickit_pen_copy_attr</b>() copies the value of a single attribute from <i>src</i> into <i>dst</i>, or clears it in <i>dst</i> if it is not present in <i>src</i>. It will invoke the <b>TICKIT_EV_CHANGE</b> event on the <i>dst</i> pen instance.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_copy</b>() and <b>tickit_pen_copy_attr</b>() return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_int_attr</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_clear</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
