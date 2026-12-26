---
title: "xdrawstring16(3)"
name: "xdrawstring16"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawstring16/"
description: "XDrawString, XDrawString16 – draw text characters"
---

<p>XDrawString, XDrawString16 – draw text characters</p> <h2>SYNTAX</h2>
<p>int XDrawString(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst char *<i>string</i>, int <i>length</i>);</p>
<p>int XDrawString16(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst XChar2b *<i>string</i>, int <i>length</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the number of characters in the string argument.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which are relative to the origin of the specified drawable and define the origin of the first character.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Each character image, as defined by the font in the GC, is treated as an additional mask for a fill operation on the drawable. The drawable is modified only where the font character has a bit set to 1. For fonts defined with 2-byte matrix indexing and used with <b>XDrawString16</b>, each byte is used as a byte2 with a byte1 of zero.</p>
<p>Both functions use these GC components: function, plane-mask, fill-style, font, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask. They also use these GC mode-dependent components: foreground, background, tile, stipple, tile-stipple-x-origin, and tile-stipple-y-origin.</p>
<p><b>XDrawString</b> and <b>XDrawString16</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, and <b>BadMatch</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawimagestring/">XDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawtext/">XDrawText</a></b>(3), <b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
