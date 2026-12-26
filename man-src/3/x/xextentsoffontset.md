---
title: "xextentsoffontset(3)"
name: "xextentsoffontset"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xextentsoffontset/"
description: "XExtentsOfFontSet – obtain the maximum extents structure for a font set"
---

<p>XExtentsOfFontSet – obtain the maximum extents structure for a font set</p> <h2>SYNTAX</h2>
<p>XFontSetExtents *XExtentsOfFontSet(XFontSet <i>font_set</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>font_set</i></dt> 
<dd>Specifies the font set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XExtentsOfFontSet</b> function returns an <b>XFontSetExtents</b> structure for the fonts used by the Xmb and Xwc layers for the given font set.</p>
<p>The <b>XFontSetExtents</b> structure is owned by Xlib and should not be modified or freed by the client. It will be freed by a call to <b>XFreeFontSet</b> with the associated <b>XFontSet</b>. Until freed, its contents will not be modified by Xlib.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreatefontset/">XCreateFontSet</a></b>(3), <b><a href="/docs/linux/man/3-xfontsoffontset/">XFontsOfFontSet</a></b>(3), <b><a href="/docs/linux/man/3-xfontsetextents/">XFontSetExtents</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
