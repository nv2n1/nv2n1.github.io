---
title: "xutf8textextents(3)"
name: "xutf8textextents"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8textextents/"
description: "XmbTextExtents, XwcTextExtents, Xutf8TextExtents – compute text extents"
---

<p>XmbTextExtents, XwcTextExtents, Xutf8TextExtents – compute text extents</p> <h2>SYNTAX</h2>
<p>int XmbTextExtents(XFontSet <i>font_set</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>, XRectangle *<i>overall_ink_return</i>, XRectangle *<i>overall_logical_return</i>);</p>
<p>int XwcTextExtents(XFontSet <i>font_set</i>, _Xconst wchar_t *<i>string</i>, int <i>num_wchars</i>, XRectangle *<i>overall_ink_return</i>, XRectangle *<i>overall_logical_return</i>);</p>
<p>int Xutf8TextExtents(XFontSet <i>font_set</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>, XRectangle *<i>overall_ink_return</i>, XRectangle *<i>overall_logical_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>font_set</i></dt> 
<dd>Specifies the font set.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes in the string argument.</dd> 
<dt><i>num_wchars</i></dt> 
<dd>Specifies the number of characters in the string argument.</dd> 
<dt><i>overall_ink_return</i></dt> 
<dd>Returns the overall ink dimensions.</dd> 
<dt><i>overall_logical_return</i></dt> 
<dd>Returns the overall logical dimensions.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbTextExtents</b>, <b>XwcTextExtents</b> and <b>Xutf8TextExtents</b> functions set the components of the specified overall_ink_return and overall_logical_return arguments to the overall bounding box of the string's image and a logical bounding box for spacing purposes, respectively. They return the value returned by <b>XmbTextEscapement</b>, <b>XwcTextEscapement</b> or <b>Xutf8TextEscapement</b>. These metrics are relative to the drawing origin of the string, using the fonts loaded for the specified font set.</p>
<p>If the overall_ink_return argument is non-NULL, it is set to the bounding box of the string's character ink. The overall_ink_return for a nondescending, horizontally drawn Latin character is conventionally entirely above the baseline; that is, overall_ink_return.height &lt;= -overall_ink_return.y. The overall_ink_return for a nonkerned character is entirely at, and to the right of, the origin; that is, overall_ink_return.x &gt;= 0. A character consisting of a single pixel at the origin would set overall_ink_return fields y = 0, x = 0, width = 1, and height = 1.</p>
<p>If the overall_logical_return argument is non-NULL, it is set to the bounding box that provides minimum spacing to other graphical features for the string. Other graphical features, for example, a border surrounding the text, should not intersect this rectangle.</p>
<p>When the <b>XFontSet</b> has missing charsets, metrics for each unavailable character are taken from the default string returned by <b>XCreateFontSet</b> so that the metrics represent the text as it will actually be drawn. The behavior for an invalid codepoint is undefined.</p>
<p>The function <b>Xutf8TextExtents</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmbtextescapement/">XmbTextEscapement</a></b>(3), <b><a href="/docs/linux/man/3-xmbtextpercharextents/">XmbTextPerCharExtents</a></b>(3) <i>Xlib - C Language X Interface</i></p>
