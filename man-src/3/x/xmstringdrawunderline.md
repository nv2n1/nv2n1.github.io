---
title: "xmstringdrawunderline(3)"
name: "xmstringdrawunderline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringdrawunderline/"
description: "XmStringDrawUnderline – A compound string function that underlines a string drawn in an X Window \"XmStringDrawUnderline\" \"compound string functions\" \"XmStringDrawUnderline\""
---

<p><b>XmStringDrawUnderline</b> – A compound string function that underlines a string drawn in an X Window &quot;XmStringDrawUnderline&quot; &quot;compound string functions&quot; &quot;XmStringDrawUnderline&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmStringDrawUnderline(
Display * d,
Window w,
XmRenderTable rendertable,
XmString string,
GC gc,
Position x,
Position y,
Dimension width,
unsigned char alignment,
unsigned char layout_direction,
XRectangle * clip,
XmString underline);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringDrawUnderline</b> draws a compound string in an X Window. If the substring identified by <i>underline</i> can be matched in <i>string</i>, the substring will be underlined. Once a match has occurred, no further matches or underlining will be done. Only the first text component of <i>underline</i> is used for matching.</p>
<p>If a compound string segment uses a rendition that contains a font set, the graphic context passed to this routine will have the GC font member left in an undefined state. The underlying <b>XmbStringDraw</b> function called by this routine modifies the font ID field of the GC passed into it and does not attempt to restore the font ID to the incoming value. If the compound string segment is not drawn using a font set, the graphic context must contain a valid font member. Graphic contexts created by <b>XtGetGC</b> are not accepted by this routine; instead, use <b>XtAllocateGC</b> to create a graphic context.</p>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies the display.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>rendertable</i></dt> 
<dd>Specifies the render table.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string.</dd> 
<dt><i>gc</i></dt> 
<dd>Specifies the graphics context to use.</dd> 
<dt><i>x</i></dt> 
<dd>Specifies a coordinate of the rectangle that will contain the displayed compound string.</dd> 
<dt><i>y</i></dt> 
<dd>Specifies a coordinate of the rectangle that will contain the displayed compound string.</dd> 
<dt><i>width</i></dt> 
<dd>Specifies the width of the rectangle that will contain the displayed compound string.</dd> 
<dt><i>alignment</i></dt> 
<dd>Specifies how the string will be aligned within the specified rectangle. It is one of <b>XmALIGNMENT_BEGINNING</b>, <b>XmALIGNMENT_CENTER</b>, or <b>XmALIGNMENT_END</b>.</dd> 
<dt><i>layout_direction</i></dt> 
<dd>Controls the direction in which the segments of the compound string will be laid out. It also determines the meaning of the <i>alignment</i> parameter.</dd> 
<dt><i>clip</i></dt> 
<dd>Allows the application to restrict the area into which the compound string will be drawn. If it is NULL, clipping will be determined by the GC.</dd> 
<dt><i>underline</i></dt> 
<dd>Specifies the substring to be underlined.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3).</p>
