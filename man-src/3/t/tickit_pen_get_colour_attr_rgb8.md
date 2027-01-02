---
title: "tickit_pen_get_colour_attr_rgb8(3)"
name: "tickit_pen_get_colour_attr_rgb8"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_get_colour_attr_rgb8/"
description: "tickit_pen_get_colour_attr_rgb8, tickit_pen_set_colour_attr_rgb8, tickit_pen_has_attr_rgb8 – manipulate a secondary RGB8 colour pen colour attribute"
---

<p>tickit_pen_get_colour_attr_rgb8, tickit_pen_set_colour_attr_rgb8, tickit_pen_has_attr_rgb8 – manipulate a secondary RGB8 colour pen colour attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct {
    uint8_t r;
    uint8_t g;
    uint8_t b;
} TickitPenRGB8;
TickitPenRGB8 tickit_pen_get_colour_attr_rgb8(const TickitPen *pen,
    TickitPenAttr attr);
void tickit_pen_set_colour_attr_rgb8(TickitPen *pen,
    TickitPenAttr attr, TickitPenRGB8 value);
bool tickit_pen_has_attr_rgb8(const TickitPen *pen,
    TickitPenAttr attr);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_get_colour_attr_rgb8</b>() returns the current secondary RGB8 value of the given colour attribute. If the attribute is not defined or does not have a secondary RGB8 value, the return value is not specified.</p>
<p><b>tickit_pen_set_colour_attr_rgb8</b>() provides a new value for the secondary RGB8 value of the given colour attribute on the pen. This will only be stored if the pen already has a (primary) index value set for the corresponding attribute. It will invoke the <b>TICKIT_EV_CHANGE</b> event on the pen instance if it successfully stores the value.</p>
<p><b>tickit_pen_has_colour_attr_rgb8</b>() returns true if the pen instance currently stores a secondary RGB8 value for the given colour attribute.</p> <h2>NOTES</h2>
<p>A pen instance will only store a secondary RGB8 value if a primary index value is already set. Additionally, calling <b>tickit_pen_set_colour_attr</b>(3) will clear an associated secondary RGB8 value. This design aims to encourage that any use of an RGB8 colour also has an index as well, to support the majority of terminals which do not in fact understand RGB8 values. It is recommended that applications wishing to make use of these values should set both at the same time, in sequence.</p>

<pre>
  tickit_pen_set_colour_attr(pen, index);
  tickit_pen_set_colour_attr_rgb8(pen,
      (TickitPenRGB8){.r = red, .g = green, .b = blue});
</pre> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_get_colour_attr_rgb8</b>() returns a three-field colour value structure. <b>tickit_pen_set_colour_attr_rgb8</b>() returns no value. <b>tickit_pen_has_colour_attr_rgb8</b>() returns a boolean.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_clear_attr</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
