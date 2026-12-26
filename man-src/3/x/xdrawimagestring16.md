---
title: "xdrawimagestring16(3)"
name: "xdrawimagestring16"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawimagestring16/"
description: "XDrawImageString, XDrawImageString16 – draw image text"
---

<p>XDrawImageString, XDrawImageString16 – draw image text</p> <h2>SYNTAX</h2>
<p>int XDrawImageString(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst char *<i>string</i>, int <i>length</i>);</p>
<p>int XDrawImageString16(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, _Xconst XChar2b *<i>string</i>, int <i>length</i>);</p> <h2>ARGUMENTS</h2>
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
<p>The <b>XDrawImageString16</b> function is similar to <b>XDrawImageString</b> except that it uses 2-byte or 16-bit characters. Both functions also use both the foreground and background pixels of the GC in the destination.</p>
<p>The effect is first to fill a destination rectangle with the background pixel defined in the GC and then to paint the text with the foreground pixel. The upper-left corner of the filled rectangle is at:</p>

<pre>[x, y - font-ascent]
</pre>
<p>The width is:</p>

<pre>overall-width
</pre>
<p>The height is:</p>

<pre>font-ascent + font-descent
</pre>
<p>The overall-width, font-ascent, and font-descent are as would be returned by <b>XQueryTextExtents</b> using gc and string. The function and fill-style defined in the GC are ignored for these functions. The effective function is <b>GXcopy</b>, and the effective fill-style is <b>FillSolid</b>.</p>
<p>For fonts defined with 2-byte matrix indexing and used with <b>XDrawImageString</b>, each byte is used as a byte2 with a byte1 of zero.</p>
<p>Both functions use these GC components: plane-mask, foreground, background, font, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask.</p>
<p><b>XDrawImageString</b> and <b>XDrawImageString16</b> can generate <b>BadDrawable</b>, <b>BadGC</b>, and <b>BadMatch</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd>
</dl> <h2>NOTES</h2>
<p>Unlike XDrawString and XDrawString16, these functions send no more than 255 characters at a time to the server. When the total number of characters to be sent is larger than 255, these functions split the string into chunks up to 255 characters. After sending each chunk, these functions query the server to determine the actual text extent.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawstring/">XDrawString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawtext/">XDrawText</a></b>(3), <b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3), <b><a href="/docs/linux/man/3-xtextextents/">XTextExtents</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
