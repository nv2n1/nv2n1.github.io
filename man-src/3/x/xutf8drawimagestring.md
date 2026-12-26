---
title: "xutf8drawimagestring(3)"
name: "xutf8drawimagestring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8drawimagestring/"
description: "XmbDrawImageString, XwcDrawImageString, Xutf8DrawImageString – draw image text using a single font set"
---

<p>XmbDrawImageString, XwcDrawImageString, Xutf8DrawImageString – draw image text using a single font set</p> <h2>SYNTAX</h2>
<p>void XmbDrawImageString(Display *<i>display</i>, Drawable <i>d</i>, XFontSet <i>font_set</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>);</p>
<p>void XwcDrawImageString(Display *<i>display</i>, Drawable <i>d</i>, XFontSet <i>font_set</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst wchar_t *<i>string</i>, int <i>num_wchars</i>);</p>
<p>void Xutf8DrawImageString(Display *<i>display</i>, Drawable <i>d</i>, XFontSet <i>font_set</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>font_set</i></dt> 
<dd>Specifies the font set.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes in the string argument.</dd> 
<dt><i>num_wchars</i></dt> 
<dd>Specifies the number of characters in the string argument.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbDrawImageString</b>, <b>XwcDrawImageString</b> and <b>Xutf8DrawImageString</b> functions fill a destination rectangle with the background pixel defined in the GC and then paint the text with the foreground pixel. The filled rectangle is the rectangle returned to overall_logical_return by <b>XmbTextExtents</b>, <b>XwcTextExtents</b> or <b>Xutf8TextExtents</b> for the same text and <b>XFontSet</b>.</p>
<p>When the <b>XFontSet</b> has missing charsets, each unavailable character is drawn with the default string returned by <b>XCreateFontSet</b>. The behavior for an invalid codepoint is undefined.</p>
<p>The function <b>Xutf8TextExtents</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawimagestring/">XDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawstring/">XDrawString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawtext/">XDrawText</a></b>(3), <b><a href="/docs/linux/man/3-xmbdrawstring/">XmbDrawString</a></b>(3), <b><a href="/docs/linux/man/3-xmbdrawtext/">XmbDrawText</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
