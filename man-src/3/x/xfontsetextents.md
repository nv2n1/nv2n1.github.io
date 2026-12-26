---
title: "xfontsetextents(3)"
name: "xfontsetextents"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xfontsetextents/"
description: "XFontSetExtents – XFontSetExtents structure"
---

<p>XFontSetExtents – XFontSetExtents structure</p> <h2>STRUCTURES</h2>
<p>The <b>XFontSetExtents</b> structure contains:</p>

<pre>typedef struct {
        XRectangle max_ink_extent;      /* over all drawable characters */
        XRectangle max_logical_extent;  /* over all drawable characters */
} XFontSetExtents;
</pre>
<p>The <b>XRectangle</b> structures used to return font set metrics are the usual Xlib screen-oriented rectangles with x, y giving the upper left corner, and width and height always positive.</p>
<p>The max_ink_extent member gives the maximum extent, over all drawable characters, of the rectangles that bound the character glyph image drawn in the foreground color, relative to a constant origin. See <b>XmbTextExtents</b> and <b>XwcTextExtents</b> for detailed semantics.</p>
<p>The max_logical_extent member gives the maximum extent, over all drawable characters, of the rectangles that specify minimum spacing to other graphical features, relative to a constant origin. Other graphical features drawn by the client, for example, a border surrounding the text, should not intersect this rectangle. The max_logical_extent member should be used to compute minimum interline spacing and the minimum area that must be allowed in a text field to draw a given number of arbitrary characters.</p>
<p>Due to context-dependent rendering, appending a given character to a string may change the string's extent by an amount other than that character's individual extent.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreatefontset/">XCreateFontSet</a></b>(3), <b><a href="/docs/linux/man/3-xextentsoffontset/">XExtentsOfFontSet</a></b>(3), <b><a href="/docs/linux/man/3-xfontsoffontset/">XFontsOfFontSet</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
