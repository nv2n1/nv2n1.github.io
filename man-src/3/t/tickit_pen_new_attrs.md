---
title: "tickit_pen_new_attrs(3)"
name: "tickit_pen_new_attrs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_new_attrs/"
description: "tickit_pen_new – create a new pen instance"
---

<p>tickit_pen_new – create a new pen instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitPen *tickit_pen_new(void);
TickitPen *tickit_pen_new_attrs(...);
TickitPen *tickit_pen_clone(const TickitPen *orig);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_new</b>() creates a new <b>TickitPen</b> instance. It initially has no attributes set.</p>
<p><b>tickit_pen_new_attrs</b>() creates a new <b>TickitPen</b> instance and populates it with a given list of attribute values. The attributes are given as pairs; first a <b>TickitPenAttr</b> then an integer giving its value, terminated by a final 0 or -1.</p>
<p>Two additional attribute types are recognised here, <b>TICKIT_PEN_FG_DESC</b> and <b>TICKIT_PEN_BG_DESC</b>. These will expect to receive a string argument value, which will be parsed as for <b>tickit_pen_set_colour_attr_desc</b>(3).</p>
<p><b>tickit_pen_clone</b>() creates a new <b>TickitPen</b> instance. It initially has the same attributes values set as the one given by <i>orig</i>.</p>
<p>The reference count of a newly-constructed pen instance will be one. This can be incremented or decremented using <b>tickit_pen_ref</b>(3) and <b>tickit_pen_unref</b>(3). When its reference count reaches zero it is destroyed.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_pen_new</b>(), <b>tickit_pen_new_attrs</b>() and <b>tickit_pen_clone</b>() return a pointer to the new instance. On failure, <b>NULL</b> is returned with <i>errno</i> set to indicate the failure.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_ref</b>(3), <b>tickit_pen_unref</b>(3), <b>tickit_pen_bind_event</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
