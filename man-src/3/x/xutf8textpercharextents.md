---
title: "xutf8textpercharextents(3)"
name: "xutf8textpercharextents"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8textpercharextents/"
description: "XmbTextPerCharExtents, XwcTextPerCharExtents, Xutf8TextPerCharExtents – obtain per-character information for a text string"
---

<p>XmbTextPerCharExtents, XwcTextPerCharExtents, Xutf8TextPerCharExtents – obtain per-character information for a text string</p> <h2>SYNTAX</h2>
<p>Status XmbTextPerCharExtents(XFontSet <i>font_set</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>, XRectangle *<i>ink_array_return</i>, XRectangle *<i>logical_array_return</i>, int <i>array_size</i>, int *<i>num_chars_return</i>, XRectangle *<i>overall_ink_return</i>, XRectangle *<i>overall_logical_return</i>);</p>
<p>Status XwcTextPerCharExtents(XFontSet <i>font_set</i>, _Xconst wchar_t *<i>string</i>, int <i>num_wchars</i>, XRectangle *<i>ink_array_return</i>, XRectangle *<i>logical_array_return</i>, int <i>array_size</i>, int *<i>num_chars_return</i>, XRectangle *<i>overall_ink_return</i>, XRectangle *<i>overall_logical_return</i>);</p>
<p>Status Xutf8TextPerCharExtents(XFontSet <i>font_set</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>, XRectangle *<i>ink_array_return</i>, XRectangle *<i>logical_array_return</i>, int <i>array_size</i>, int *<i>num_chars_return</i>, XRectangle *<i>overall_ink_return</i>, XRectangle *<i>overall_logical_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>array_size</i></dt> 
<dd>Specifies the size of ink_array_return and logical_array_return. The caller must pass in arrays of this size.</dd> 
<dt><i>font_set</i></dt> 
<dd>Specifies the font set.</dd> 
<dt><i>ink_array_return</i></dt> 
<dd>Returns the ink dimensions for each character.</dd> 
<dt><i>logical_array_return</i></dt> 
<dd>Returns the logical dimensions for each character.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes in the string argument.</dd> 
<dt><i>num_chars_return</i></dt> 
<dd>Returns the number of characters in the string argument.</dd> 
<dt><i>num_wchars</i></dt> 
<dd>Specifies the number of characters in the string argument.</dd> 
<dt><i>overall_ink_return</i></dt> 
<dd>Returns the overall ink extents of the entire string.</dd> 
<dt><i>overall_logical_return</i></dt> 
<dd>Returns the overall logical extents of the entire string.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbTextPerCharExtents</b>, <b>XwcTextPerCharExtents</b> and <b>Xutf8TextPerCharExtents</b> functions return the text dimensions of each character of the specified text, using the fonts loaded for the specified font set. Each successive element of ink_array_return and logical_array_return is set to the successive character's drawn metrics, relative to the drawing origin of the string and one rectangle for each character in the supplied text string. The number of elements of ink_array_return and logical_array_return that have been set is returned to num_chars_return.</p>
<p>Each element of ink_array_return is set to the bounding box of the corresponding character's drawn foreground color. Each element of logical_array_return is set to the bounding box that provides minimum spacing to other graphical features for the corresponding character. Other graphical features should not intersect any of the logical_array_return rectangles.</p>
<p>Note that an <b>XRectangle</b> represents the effective drawing dimensions of the character, regardless of the number of font glyphs that are used to draw the character or the direction in which the character is drawn. If multiple characters map to a single character glyph, the dimensions of all the <b>XRectangles</b> of those characters are the same.</p>
<p>When the <b>XFontSet</b> has missing charsets, metrics for each unavailable character are taken from the default string returned by <b>XCreateFontSet</b> so that the metrics represent the text as it will actually be drawn. The behavior for an invalid codepoint is undefined.</p>
<p>If the array_size is too small for the number of characters in the supplied text, the functions return zero and num_chars_return is set to the number of rectangles required. Otherwise, the functions return a nonzero value.</p>
<p>If the overall_ink_return or overall_logical_return argument is non-NULL, <b>XmbTextPerCharExtents</b>, <b>XwcTextPerCharExtents</b> and <b>Xutf8TextPerCharExtents</b> return the maximum extent of the string's metrics to overall_ink_return or overall_logical_return, as returned by <b>XmbTextExtents</b>, <b>XwcTextExtents</b> or <b>Xutf8TextExtents</b>.</p>
<p>The function <b>Xutf8TextPerCharExtents</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmbtextescapement/">XmbTextEscapement</a></b>(3), <b><a href="/docs/linux/man/3-xmbtextextents/">XmbTextExtents</a></b>(3) <i>Xlib - C Language X Interface</i></p>
