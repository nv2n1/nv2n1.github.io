---
title: "tickit_pen(7)"
name: "tickit_pen"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_pen/"
description: "TickitPen – store a collection of terminal rendering attributes"
---

<p>TickitPen – store a collection of terminal rendering attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct TickitPen;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>TickitPen</b> instance stores a collection of terminal rendering attributes. For each known attribute, a pen instance may store a value for this attribute. A pen instance is used in the <b>tickit_term_chpen</b>(3) and <b>tickit_term_setpen</b>(3) functions.</p> <h2>FUNCTIONS</h2>
<p>A new <b>TickitPen</b> instance is created using the <b>tickit_pen_new</b>(3) function. A pen instance stores a reference count to make it easier for applications to manage the lifetime of pens. A new pen starts with a count of one, and it can be adjusted using <b>tickit_pen_ref</b>(3) and <b>tickit_pen_unref</b>(3). When the count reaches zero the instance is destroyed.</p> <h2>ATTRIBUTES</h2>
<p>The <b>TickitPenAttr</b> enumeration lists the attributes known by a pen. Each attribute has a type, as given by the <b>TickitPenAttrType</b> enumeration. The <b>tickit_penattr_type</b>(3) function gives the type of a given attribute. The <b>tickit_penattr_name</b>(3) function gives the name of a given attribute, which is also given below in parentheses. The <b>tickit_penattr_lookup</b>(3) function looks up an attribute constant from a string containing the name.</p>
<dl> 
<dt><b>TICKIT_PEN_FG</b> (&quot;fg&quot;), <b>TICKIT_PEN_BG</b> (&quot;bg&quot;)</dt> 
<dd>foreground and background colours. These are of type <b>TICKIT_PENTYPE_COLOUR</b>. This gives an integer from 0 to 255 to use as the colour index. It may also be set to the value -1, which sets the terminal's default, which may be a colour distinct from any of the others. Some terminals may not support more than 8 or 16 colours, however. When setting a pen colour on a terminal, it may be converted to one that is supported by the terminal <b>tickit_term_setpen</b>(3) or <b>tickit_term_chpen</b>(3) functions.</dd>
</dl>
<p>These colour attributes also support a secondary RGB8 (24-bit) specification, which some terminal drivers may prefer over the indexed version.</p>
<dl> 
<dt><b>TICKIT_PEN_BOLD</b> (&quot;b&quot;), <b>TICKIT_PEN_ITALIC</b> (&quot;i&quot;), <b>TICKIT_PEN_REVERSE</b> (&quot;rv&quot;), <b>TICKIT_PEN_STRIKE</b> (&quot;strike&quot;), <b>TICKIT_PEN_BLINK</b> (&quot;blink&quot;)</dt> 
<dd>boolean rendering attributes. These are of type <b>TICKIT_PENTYPE_BOOL</b>. They are either true or false. Most terminals should support at least bold, underline, reverse and blink, though italic and strikethrough are less commonly supported. Applications are advised not to use these two alone to distinguish significant parts of the user interface.</dd> 
<dt><b>TICKIT_PEN_UNDER</b> (&quot;u&quot;)</dt> 
<dd>underline. This is of type <b>TICKIT_PENTYPE_INT</b>. Its value is one of the values from the <b>TickitPenUnderline</b> enumeration. Most terminals should support the single underline value, however other values are less commonly supported, and may be drawn instead as a single underline. Applications are advised not to make use of underline style alone to distinguish significant parts of the user interface.</dd>
<dd>Valid values are:</dd></dl> <dl> 
<dt><b>TICKIT_PEN_UNDER_NONE</b><b></b></dt> 
<dd>No underline.</dd> 
<dt><b>TICKIT_PEN_UNDER_SINGLE</b><b></b></dt> 
<dd>Single underline.</dd> 
<dt><b>TICKIT_PEN_UNDER_DOUBLE</b><b></b></dt> 
<dd>Double underline.</dd> 
<dt><b>TICKIT_PEN_UNDER_WAVY</b><b></b></dt> 
<dd>Single wavy underline, sometimes called &quot;undercurl&quot;.</dd>
<dd>For backward-compatibility this attribute will also behave like a boolean-typed attribute. When set to any value other than none, it appears true as a boolean. Setting it to true as a booelan will set its value to single.</dd></dl>
<dl> 
<dt><b>TICKIT_PEN_ALTFONT</b> (&quot;af&quot;)</dt> 
<dd>alternate font index. This is of type <b>TICKIT_PENTYPE_INT</b>. It is a value 0 to 9, which selects from the terminal's available fonts. Few terminals actually support this in practice.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>The values of attributes are set or queried on a pen instance by using functions depending on the type of the attribute. Boolean attributes use <b>tickit_pen_set_bool_attr</b>(3) and <b>tickit_pen_get_bool_attr</b>(3). Integer attributes use <b>tickit_pen_set_int_attr</b>(3) and <b>tickit_pen_get_int_attr</b>(3). Colour attributes use <b>tickit_pen_set_colour_attr</b>(3), <b>tickit_pen_set_colour_attr_desc</b>(3) and <b>tickit_pen_get_colour_attr</b>(3). The RGB8 secondary field for colours can be set with <b>tickit_pen_set_colour_attr_rgb8</b>(3), and queried with <b>tickit_pen_has_colour_attr_rgb8</b>(3) and <b>tickit_pen_get_colour_attr_rgb8</b>(3).</p>
<p>To test if an attribute has a value set, use <b>tickit_pen_has_attr</b>(3), and to remove the attribute entirely use <b>tickit_pen_clear_attr</b>(3). To test if a pen has any attributes set at all, use <b>tickit_pen_is_nonempty</b>(3), and to test if it has any attributes set to a non-default value use <b>tickit_pen_is_nondefault</b>(3). To remove all the attributes use <b>tickit_pen_clear</b>(3). To copy the value of one attribute from a pen into another pen use <b>tickit_pen_copy_attr</b>(3), to copy the entire pen use <b>tickit_pen_copy</b>(3), and to compare two pens for equality use <b>tickit_pen_equiv_attr</b>(3).</p> <h2>EVENTS</h2>
<p>A pen instance stores a list of event handlers. Each event handler is associated with one event type and stores a function pointer, and an arbitrary pointer containing user data. Event handlers may be installed using <b>tickit_pen_bind_event</b>(3) and removed using <b>tickit_pen_unbind_event_id</b>(3).</p>
<p>The event types recognised are:</p>
<dl> 
<dt><b>TICKIT_PEN_ON_DESTROY</b></dt> 
<dd>The pen instance is being destroyed.</dd> 
<dt><b>TICKIT_PEN_ON_CHANGE</b></dt> 
<dd>The stored attributes on the pen have changed. The <i>info</i> pointer will be <b>NULL</b>.</dd>
</dl>
