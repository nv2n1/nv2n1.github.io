---
title: "xquerytextextents16(3)"
name: "xquerytextextents16"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xquerytextextents16/"
description: "XTextExtents, XTextExtents16, XQueryTextExtents, XQueryTextExtents16 – compute or query text extents"
---

<p>XTextExtents, XTextExtents16, XQueryTextExtents, XQueryTextExtents16 – compute or query text extents</p> <h2>SYNTAX</h2>
<p>int XTextExtents(XFontStruct *<i>font_struct</i>, _Xconst char *<i>string</i>, int <i>nchars</i>, int *<i>direction_return</i>, int *<i>font_ascent_return</i>, int *<i>font_descent_return</i>, XCharStruct *<i>overall_return</i>);</p>
<p>int XTextExtents16(XFontStruct *<i>font_struct</i>, _Xconst XChar2b *<i>string</i>, int <i>nchars</i>, int *<i>direction_return</i>, int *<i>font_ascent_return</i>, int *<i>font_descent_return</i>, XCharStruct *<i>overall_return</i>);</p>
<p>int XQueryTextExtents(Display *<i>display</i>, XID <i>font_ID</i>, _Xconst char *<i>string</i>, int <i>nchars</i>, int *<i>direction_return</i>, int *<i>font_ascent_return</i>, int *<i>font_descent_return</i>, XCharStruct *<i>overall_return</i>);</p>
<p>int XQueryTextExtents16(Display *<i>display</i>, XID <i>font_ID</i>, _Xconst XChar2b *<i>string</i>, int <i>nchars</i>, int *<i>direction_return</i>, int *<i>font_ascent_return</i>, int *<i>font_descent_return</i>, XCharStruct *<i>overall_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>direction_return</i></dt> 
<dd>Returns the value of the direction hint (<b>FontLeftToRight</b> or <b>FontRightToLeft</b>).</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>font_ID</i></dt> 
<dd>Specifies either the font ID or the <b>GContext</b> ID that contains the font.</dd> 
<dt><i>font_ascent_return</i></dt> 
<dd>Returns the font ascent.</dd> 
<dt><i>font_descent_return</i></dt> 
<dd>Returns the font descent.</dd> 
<dt><i>font_struct</i></dt> 
<dd>Specifies the <b>XFontStruct</b> structure.</dd> 
<dt><i>nchars</i></dt> 
<dd>Specifies the number of characters in the character string.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd> 
<dt><i>overall_return</i></dt> 
<dd>Returns the overall size in the specified <b>XCharStruct</b> structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XTextExtents</b> and <b>XTextExtents16</b> functions perform the size computation locally and, thereby, avoid the round-trip overhead of <b>XQueryTextExtents</b> and <b>XQueryTextExtents16</b>. Both functions return an <b>XCharStruct</b> structure, whose members are set to the values as follows.</p>
<p>The ascent member is set to the maximum of the ascent metrics of all characters in the string. The descent member is set to the maximum of the descent metrics. The width member is set to the sum of the character-width metrics of all characters in the string. For each character in the string, let W be the sum of the character-width metrics of all characters preceding it in the string. Let L be the left-side-bearing metric of the character plus W. Let R be the right-side-bearing metric of the character plus W. The lbearing member is set to the minimum L of all characters in the string. The rbearing member is set to the maximum R.</p>
<p>For fonts defined with linear indexing rather than 2-byte matrix indexing, each <b>XChar2b</b> structure is interpreted as a 16-bit number with byte1 as the most significant byte. If the font has no defined default character, undefined characters in the string are taken to have all zero metrics.</p>
<p>The <b>XQueryTextExtents</b> and <b>XQueryTextExtents16</b> functions return the bounding box of the specified 8-bit and 16-bit character string in the specified font or the font contained in the specified GC. These functions query the X server and, therefore, suffer the round-trip overhead that is avoided by <b>XTextExtents</b> and <b>XTextExtents16</b>. Both functions return a <b>XCharStruct</b> structure, whose members are set to the values as follows.</p>
<p>The ascent member is set to the maximum of the ascent metrics of all characters in the string. The descent member is set to the maximum of the descent metrics. The width member is set to the sum of the character-width metrics of all characters in the string. For each character in the string, let W be the sum of the character-width metrics of all characters preceding it in the string. Let L be the left-side-bearing metric of the character plus W. Let R be the right-side-bearing metric of the character plus W. The lbearing member is set to the minimum L of all characters in the string. The rbearing member is set to the maximum R.</p>
<p>For fonts defined with linear indexing rather than 2-byte matrix indexing, each <b>XChar2b</b> structure is interpreted as a 16-bit number with byte1 as the most significant byte. If the font has no defined default character, undefined characters in the string are taken to have all zero metrics.</p>
<p>Characters with all zero metrics are ignored. If the font has no defined default_char, the undefined characters in the string are also ignored.</p>
<p><b>XQueryTextExtents</b> and <b>XQueryTextExtents16</b> can generate <b>BadFont</b> and <b>BadGC</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadFont</b></dt> 
<dd>A value for a Font or GContext argument does not name a defined Font.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3), <b><a href="/docs/linux/man/3-xtextwidth/">XTextWidth</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
