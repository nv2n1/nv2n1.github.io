---
title: "xutf8drawstring(3)"
name: "xutf8drawstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8drawstring/"
description: "XmbDrawString, XwcDrawString, Xutf8DrawString – draw text using a single font set"
---

<p>XmbDrawString, XwcDrawString, Xutf8DrawString – draw text using a single font set</p> <h2>SYNTAX</h2>
<p>void XmbDrawString(Display *<i>display</i>, Drawable <i>d</i>, XFontSet <i>font_set</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>);</p>
<p>void XwcDrawString(Display *<i>display</i>, Drawable <i>d</i>, XFontSet <i>font_set</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst wchar_t *<i>string</i>, int <i>num_wchars</i>);</p>
<p>void Xutf8DrawString(Display *<i>display</i>, Drawable <i>d</i>, XFontSet <i>font_set</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst char *<i>string</i>, int <i>num_bytes</i>);</p> <h2>ARGUMENTS</h2>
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
<p>The <b>XmbDrawString</b>, <b>XwcDrawString</b> and <b>Xutf8DrawString</b> functions draw the specified text with the foreground pixel. When the <b>XFontSet</b> has missing charsets, each unavailable character is drawn with the default string returned by <b>XCreateFontSet</b>. The behavior for an invalid codepoint is undefined.</p>
<p>The function <b>Xutf8DrawString</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawimagestring/">XDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawstring/">XDrawString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawtext/">XDrawText</a></b>(3), <b><a href="/docs/linux/man/3-xmbdrawimagestring/">XmbDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xmbdrawtext/">XmbDrawText</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
