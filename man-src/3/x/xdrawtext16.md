---
title: "xdrawtext16(3)"
name: "xdrawtext16"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdrawtext16/"
description: "XDrawText, XDrawText16, XTextItem, XTextItem16 – draw polytext text and text drawing structures"
---

<p>XDrawText, XDrawText16, XTextItem, XTextItem16 – draw polytext text and text drawing structures</p> <h2>SYNTAX</h2>
<p>int XDrawText(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, XTextItem *<i>items</i>, int <i>nitems</i>);</p>
<p>int XDrawText16(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, XTextItem16 *<i>items</i>, int <i>nitems</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the GC.</dd> 
<dt><i>items</i></dt> 
<dd>Specifies an array of text items.</dd> 
<dt><i>nitems</i></dt> 
<dd>Specifies the number of text items in the array.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which are relative to the origin of the specified drawable and define the origin of the first character.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XDrawText16</b> function is similar to <b>XDrawText</b> except that it uses 2-byte or 16-bit characters. Both functions allow complex spacing and font shifts between counted strings.</p>
<p>Each text item is processed in turn. A font member other than <b>None</b> in an item causes the font to be stored in the GC and used for subsequent text. A text element delta specifies an additional change in the position along the x axis before the string is drawn. The delta is always added to the character origin and is not dependent on any characteristics of the font. Each character image, as defined by the font in the GC, is treated as an additional mask for a fill operation on the drawable. The drawable is modified only where the font character has a bit set to 1. If a text item generates a <b>BadFont</b> error, the previous text items may have been drawn.</p>
<p>For fonts defined with linear indexing rather than 2-byte matrix indexing, each <b>XChar2b</b> structure is interpreted as a 16-bit number with byte1 as the most significant byte.</p>
<p>Both functions use these GC components: function, plane-mask, fill-style, font, subwindow-mode, clip-x-origin, clip-y-origin, and clip-mask. They also use these GC mode-dependent components: foreground, background, tile, stipple, tile-stipple-x-origin, and tile-stipple-y-origin.</p>
<p><b>XDrawText</b> and <b>XDrawText16</b> can generate <b>BadDrawable</b>, <b>BadFont</b>, <b>BadGC</b>, and <b>BadMatch</b> errors.</p> <h2>STRUCTURES</h2>
<p>The <b>XTextItem</b> and <b>XTextItem16</b> structures contain:</p>

<pre>typedef struct {
        char *chars;    /* pointer to string */
        int nchars;     /* number of characters */
        int delta;      /* delta between strings */
        Font font;      /* Font to print it in, None don't change */
} XTextItem;
</pre>

<pre>typedef struct {
        XChar2b *chars; /* pointer to two-byte characters */
        int nchars;     /* number of characters */
        int delta;      /* delta between strings */
        Font font;      /* font to print it in, None don't change */
} XTextItem16;
</pre>
<p>If the font member is not <b>None</b>, the font is changed before printing and also is stored in the GC. If an error was generated during text drawing, the previous items may have been drawn. The baseline of the characters are drawn starting at the x and y coordinates that you pass in the text drawing functions.</p>
<p>For example, consider the background rectangle drawn by <b>XDrawImageString</b>. If you want the upper-left corner of the background rectangle to be at pixel coordinate (x,y), pass the (x,y + ascent) as the baseline origin coordinates to the text functions. The ascent is the font ascent, as given in the <b>XFontStruct</b> structure. If you want the lower-left corner of the background rectangle to be at pixel coordinate (x,y), pass the (x,y - descent + 1) as the baseline origin coordinates to the text functions. The descent is the font descent, as given in the <b>XFontStruct</b> structure.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadFont</b></dt> 
<dd>A value for a Font or GContext argument does not name a defined Font.</dd> 
<dt><b>BadGC</b></dt> 
<dd>A value for a GContext argument does not name a defined GContext.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawimagestring/">XDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawstring/">XDrawString</a></b>(3), <b><a href="/docs/linux/man/3-xloadfont/">XLoadFont</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
