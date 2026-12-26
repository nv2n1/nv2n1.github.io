---
title: "xtextwidth16(3)"
name: "xtextwidth16"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtextwidth16/"
description: "XTextWidth, XTextWidth16 – compute text width"
---

<p>XTextWidth, XTextWidth16 – compute text width</p> <h2>SYNTAX</h2>
<p>int XTextWidth(XFontStruct *<i>font_struct</i>, _Xconst char *<i>string</i>, int <i>count</i>);</p>
<p>int XTextWidth16(XFontStruct *<i>font_struct</i>, _Xconst XChar2b *<i>string</i>, int <i>count</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>Specifies the character count in the specified string.</dd> 
<dt><i>font_struct</i></dt> 
<dd>Specifies the font used for the width computation.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XTextWidth</b> and <b>XTextWidth16</b> functions return the width of the specified 8-bit or 2-byte character strings.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3), <b><a href="/docs/linux/man/3-xtextextents/">XTextExtents</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
