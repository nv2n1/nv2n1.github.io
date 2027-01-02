---
title: "tickit_pen_set_colour_attr_desc(3)"
name: "tickit_pen_set_colour_attr_desc"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_set_colour_attr_desc/"
description: "tickit_pen_get_colour_attr, tickit_pen_set_colour_attr, tickit_pen_set_colour_attr_desc – manipulate a colour pen attribute"
---

<p>tickit_pen_get_colour_attr, tickit_pen_set_colour_attr, tickit_pen_set_colour_attr_desc – manipulate a colour pen attribute</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
int tickit_pen_get_colour_attr(TickitPen *pen, TickitPenAttr attr);
void tickit_pen_set_colour_attr(TickitPen *pen, TickitPenAttr attr, int val);
bool tickit_pen_set_colour_attr_desc(TickitPen *pen, TickitPenAttr attr,
    const char *desc);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_get_colour_attr</b>() returns the current value of the given colour attribute on the pen as a palette index, or -1 if that attribute is not defined.</p>
<p><b>tickit_pen_set_colour_attr</b>() provides a new value for the given colour attribute on the pen as a palette index. If the pen previously stored a secondary RGB8 value for this attribute it will be cleared. It will invoke the <b>TICKIT_EV_CHANGE</b> event on the pen instance.</p>
<p><b>tickit_pen_set_colour_attr_desc</b>() provides a new value for the given colour attribute on the pen as a textual description string, converting it into a colour index. It will invoke the <b>TICKIT_EV_CHANGE</b> event on the pen instance. It recognises decimal integers and the names of the first eight VGA colours (black, red, green, yellow, blue, magenta, cyan and white, respectively). It also recognises the prefix of &quot;hi-&quot; before one of the eight VGA colour names, to indicate the high-brightness versions at colour indexes 8 to 15. If it recognises the given string it returns a true value, or false if not.</p>
<p>Additionally, the string may be followed by an RGB8 specification formed from a hash symbol and 6 hexadecimal characters. If present, the secondary RGB8 value will also be set. Optional space characters between the base colour name and the hash symbol will be ignored.</p>
<p>For example,</p>

<pre>  tickit_pen_set_colour_attr_desc(pen, TICKIT_PEN_FG, &quot;red #FF1515&quot;);
</pre>
<p>is eqiuvalent to setting the basic red colour along with the secondary RGB8 value of { .r = 0xFF, .g = 0x15, .b = 0x15}.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_get_colour_attr</b>() returns an integer value. <b>tickit_pen_set_colour_attr</b>() returns no value. <b>tickit_pen_set_colour_attr_desc</b>() returns a boolean indicating success.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen_has_attr</b>(3), <b>tickit_pen_set_bool_attr</b>(3), <b>tickit_pen_set_int_attr</b>(3), <b>tickit_pen_clear_attr</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
