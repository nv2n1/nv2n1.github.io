---
title: "xutf8drawtext(3)"
name: "xutf8drawtext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8drawtext/"
description: "XmbDrawText, XwcDrawText, Xutf8DrawText – draw text using multiple font sets"
---

<p>XmbDrawText, XwcDrawText, Xutf8DrawText – draw text using multiple font sets</p> <h2>SYNTAX</h2>
<p>void XmbDrawText(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, XmbTextItem *<i>items</i>, int <i>nitems</i>);</p>
<p>void XwcDrawText(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, XwcTextItem *<i>items</i>, int <i>nitems</i>);</p>
<p>void Xutf8DrawText(Display *<i>display</i>, Drawable <i>d</i>, GC <i>gc</i>, int <i>x</i>, int <i>y</i>, XmbTextItem *<i>items</i>, int <i>nitems</i>);</p> <h2>ARGUMENTS</h2>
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
<dd>Specify the x and y coordinates.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbDrawText</b>, <b>XwcDrawText</b> and <b>Xutf8DrawText</b> functions allow complex spacing and font set shifts between text strings. Each text item is processed in turn, with the origin of a text element advanced in the primary draw direction by the escapement of the previous text item. A text item delta specifies an additional escapement of the text item drawing origin in the primary draw direction. A font_set member other than <b>None</b> in an item causes the font set to be used for this and subsequent text items in the text_items list. Leading text items with a font_set member set to <b>None</b> will not be drawn.</p>
<p><b>XmbDrawText</b>, <b>XwcDrawText</b> and <b>Xutf8DrawText</b> do not perform any context-dependent rendering between text segments. Clients may compute the drawing metrics by passing each text segment to <b>XmbTextExtents</b>, <b>XwcTextExtents</b>, <b>Xutf8TextExtents</b> or <b>XmbTextPerCharExtents</b>, <b>XwcTextPerCharExtents</b>. <b>Xutf8TextPerCharExtents</b>. When the <b>XFontSet</b> has missing charsets, each unavailable character is drawn with the default string returned by <b>XCreateFontSet</b>. The behavior for an invalid codepoint is undefined.</p>
<p>The function <b>Xutf8DrawText</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>STRUCTURES</h2>
<p>The <b>XmbTextItem</b> structure contains:</p>
<pre>typedef struct {
        char *chars;    /* pointer to string */
        int nchars;     /* number of bytes */
        int delta;      /* pixel delta between strings */
        XFontSet font_set;      /* fonts, None means don't change */
} XmbTextItem;
</pre>
<p>The <b>XwcTextItem</b> structure contains:</p>
<pre>typedef struct {
        wchar_t *chars; /* pointer to wide char string */
        int nchars;     /* number of wide characters */
        int delta;      /* pixel delta between strings */
        XFontSet font_set;      /* fonts, None means don't change */
} XwcTextItem;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xdrawimagestring/">XDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawstring/">XDrawString</a></b>(3), <b><a href="/docs/linux/man/3-xdrawtext/">XDrawText</a></b>(3), <b><a href="/docs/linux/man/3-xmbdrawimagestring/">XmbDrawImageString</a></b>(3), <b><a href="/docs/linux/man/3-xmbdrawstring/">XmbDrawString</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
