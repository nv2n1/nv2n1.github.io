---
title: "xutf8textescapement(3)"
name: "xutf8textescapement"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8textescapement/"
description: "XmbTextEscapement, XwcTextEscapement, Xutf8TextEscapement – obtain the escapement of text"
---

<p>XmbTextEscapement, XwcTextEscapement, Xutf8TextEscapement – obtain the escapement of text</p> <h2>SYNTAX</h2>
<p>int XmbTextEscapement(XFontSet <i>font_set</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>);</p>
<p>int XwcTextEscapement(XFontSet <i>font_set</i>, _Xconst wchar_t *<i>string</i>, int <i>num_wchars</i>);</p>
<p>int Xutf8TextEscapement(XFontSet <i>font_set</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>font_set</i></dt> 
<dd>Specifies the font set.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes in the string argument.</dd> 
<dt><i>num_wchars</i></dt> 
<dd>Specifies the number of characters in the string argument.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbTextEscapement</b>, <b>XwcTextEscapement</b> and <b>Xutf8TextEscapement</b> functions return the escapement in pixels of the specified string as a value, using the fonts loaded for the specified font set. The escapement is the distance in pixels in the primary draw direction from the drawing origin to the origin of the next character to be drawn, assuming that the rendering of the next character is not dependent on the supplied string.</p>
<p>Regardless of the character rendering order, the escapement is always positive.</p>
<p>The function <b>Xutf8TextEscapement</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmbtextextents/">XmbTextExtents</a></b>(3), <b><a href="/docs/linux/man/3-xmbtextpercharextents/">XmbTextPerCharExtents</a></b>(3) <i>Xlib - C Language X Interface</i></p>
