---
title: "xdirectionaldependentdrawing(3)"
name: "xdirectionaldependentdrawing"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdirectionaldependentdrawing/"
description: "XFontsOfFontSet, XBaseFontNameListOfFontSet, XLocaleOfFontSet, XContextDependentDrawing, XContextualDrawing, XDirectionalDependentDrawing – obtain fontset information"
---

<p>XFontsOfFontSet, XBaseFontNameListOfFontSet, XLocaleOfFontSet, XContextDependentDrawing, XContextualDrawing, XDirectionalDependentDrawing – obtain fontset information</p> <h2>SYNTAX</h2>
<p>int XFontsOfFontSet(XFontSet <i>font_set</i>, XFontStruct ***<i>font_struct_list_return</i>, char ***<i>font_name_list_return</i>);</p>
<p>char *XBaseFontNameListOfFontSet(XFontSet <i>font_set</i>);</p>
<p>char *XLocaleOfFontSet(XFontSet <i>font_set</i>);</p>
<p>Bool XContextDependentDrawing(XFontSet <i>font_set</i>);</p>
<p>Bool XContextualDrawing(XFontSet <i>font_set</i>);</p>
<p>Bool XDirectionalDependentDrawing(XFontSet <i>font_set</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>font_set</i></dt> 
<dd>Specifies the font set.</dd> 
<dt><i>font_name_list_return</i></dt> 
<dd>Returns the list of font names.</dd> 
<dt><i>font_struct_list_return</i></dt> 
<dd>Returns the list of font structs.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XFontsOfFontSet</b> function returns a list of one or more <b>XFontStructs</b> and font names for the fonts used by the Xmb and Xwc layers for the given font set. A list of pointers to the <b>XFontStruct</b> structures is returned to font_struct_list_return. A list of pointers to null-terminated, fully specified font name strings in the locale of the font set is returned to font_name_list_return. The font_name_list order corresponds to the font_struct_list order. The number of <b>XFontStruct</b> structures and font names is returned as the value of the function.</p>
<p>Because it is not guaranteed that a given character will be imaged using a single font glyph, there is no provision for mapping a character or default string to the font properties, font ID, or direction hint for the font for the character. The client may access the <b>XFontStruct</b> list to obtain these values for all the fonts currently in use.</p>
<p>Xlib does not guarantee that fonts are loaded from the server at the creation of an <b>XFontSet</b>. Xlib may choose to cache font data, loading it only as needed to draw text or compute text dimensions. Therefore, existence of the per_char metrics in the <b>XFontStruct</b> structures in the <b>XFontStructSet</b> is undefined. Also, note that all properties in the <b>XFontStruct</b> structures are in the STRING encoding.</p>
<p>The <b>XFontStruct</b> and font name lists are owned by Xlib and should not be modified or freed by the client. They will be freed by a call to <b>XFreeFontSet</b> with the associated <b>XFontSet</b>. Until freed, their contents will not be modified by Xlib.</p>
<p>The <b>XBaseFontNameListOfFontSet</b> function returns the original base font name list supplied by the client when the <b>XFontSet</b> was created. A null-terminated string containing a list of comma-separated font names is returned as the value of the function. White space may appear immediately on either side of separating commas.</p>
<p>If <b>XCreateFontSet</b> obtained an XLFD name from the font properties for the font specified by a non-XLFD base name, the <b>XBaseFontNameListOfFontSet</b> function will return the XLFD name instead of the non-XLFD base name.</p>
<p>The base font name list is owned by Xlib and should not be modified or freed by the client. It will be freed by a call to <b>XFreeFontSet</b> with the associated <b>XFontSet</b>. Until freed, its contents will not be modified by Xlib.</p>
<p>The <b>XLocaleOfFontSet</b> function returns the name of the locale bound to the specified <b>XFontSet</b>, as a null-terminated string.</p>
<p>The returned locale name string is owned by Xlib and should not be modified or freed by the client. It may be freed by a call to <b>XFreeFontSet</b> with the associated <b>XFontSet</b>. Until freed, it will not be modified by Xlib.</p>
<p>The <b>XContextDependentDrawing</b> function returns <b>True</b> if the drawing functions implement implicit text directionality or if text drawn with the font_set might include context-dependent drawing; otherwise, it returns <b>False</b>.</p>
<p>The <b>XContextualDrawing</b> function returns <b>True</b> if text drawn with the font set might include context-dependent drawing; otherwise, it returns <b>False</b>.</p>
<p>The <b>XDirectionalDependentDrawing</b> function returns <b>True</b> if the drawing functions implement implicit text directionality; otherwise, it returns <b>False</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreatefontset/">XCreateFontSet</a></b>(3), <b>XCreateOM</b>(3), <b><a href="/docs/linux/man/3-xcreateoc/">XCreateOC</a></b>(3), <b><a href="/docs/linux/man/3-xextentsoffontset/">XExtentsOfFontSet</a></b>(3), <b><a href="/docs/linux/man/3-xfontsetextents/">XFontSetExtents</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
