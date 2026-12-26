---
title: "xclearwindow(3)"
name: "xclearwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xclearwindow/"
description: "XClearArea, XClearWindow – clear area or window"
---

<p>XClearArea, XClearWindow – clear area or window</p> <h2>SYNTAX</h2>
<p>int XClearArea(Display *<i>display</i>, Window <i>w</i>, int <i>x</i>, int <i>y</i>, unsigned <i>width</i>, unsigned <i>height</i>, Bool <i>exposures</i>);</p>
<p>int XClearWindow(Display *<i>display</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>exposures</i></dt> 
<dd>Specifies a Boolean value that indicates if <b>Expose</b> events are to be generated.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which are the dimensions of the rectangle.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the x and y coordinates, which are relative to the origin of the window and specify the upper-left corner of the rectangle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XClearArea</b> function paints a rectangular area in the specified window according to the specified dimensions with the window's background pixel or pixmap. The subwindow-mode effectively is <b>ClipByChildren</b>. If width is zero, it is replaced with the current width of the window minus x. If height is zero, it is replaced with the current height of the window minus y. If the window has a defined background tile, the rectangle clipped by any children is filled with this tile. If the window has background <b>None</b>, the contents of the window are not changed. In either case, if exposures is <b>True</b>, one or more <b>Expose</b> events are generated for regions of the rectangle that are either visible or are being retained in a backing store. If you specify a window whose class is <b>InputOnly</b>, a <b>BadMatch</b> error results.</p>
<p><b>XClearArea</b> can generate <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XClearWindow</b> function clears the entire area in the specified window and is equivalent to <b>XClearArea</b> (display, w, 0, 0, 0, 0, <b>False</b>). If the window has a defined background tile, the rectangle is tiled with a plane-mask of all ones and <b>GXcopy</b> function. If the window has background <b>None</b>, the contents of the window are not changed. If you specify a window whose class is <b>InputOnly</b>, a <b>BadMatch</b> error results.</p>
<p><b>XClearWindow</b> can generate <b>BadMatch</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcopyarea/">XCopyArea</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
