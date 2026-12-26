---
title: "xtconfigurewidget(3)"
name: "xtconfigurewidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtconfigurewidget/"
description: "XtConfigureWidget, XtMoveWidget, XtResizeWidget – move and resize widgets"
---

<p>XtConfigureWidget, XtMoveWidget, XtResizeWidget – move and resize widgets</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtConfigureWidget(Widget <i>w</i>, Position <i>x</i>, Position <i>y</i>, Dimension <i>width</i>, Dimension <i>height</i>, Dimension <i>border_width</i>);</p>
<p>void XtMoveWidget(Widget <i>w</i>, Position <i>x</i>, Position <i>y</i>);</p>
<p>void XtResizeWidget(Widget <i>w</i>, Dimension <i>width</i>, Dimension <i>height</i>, Dimension <i>border_width</i>);</p>
<p>void XtResizeWindow(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd></dd> 
<dt><i>border_width</i></dt> 
<dd>Specify the new widget size.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the new widget x and y coordinates.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtConfigureWidget</b> function returns immediately if the specified geometry fields are the same as the old values. Otherwise, <b>XtConfigureWidget</b> writes the new x, y, width, height, and border_width values into the widget and, if the widget is realized, makes an Xlib <b>XConfigureWindow</b> call on the widget's window.</p>
<p>If either the new width or height is different from its old value, <b>XtConfigureWidget</b> calls the widget's resize procedure to notify it of the size change; otherwise, it simply returns.</p>
<p>The <b>XtMoveWidget</b> function returns immediately if the specified geometry fields are the same as the old values. Otherwise, <b>XtMoveWidget</b> writes the new x and y values into the widget and, if the widget is realized, issues an Xlib <b>XMoveWindow</b> call on the widget's window.</p>
<p>The <b>XtResizeWidget</b> function returns immediately if the specified geometry fields are the same as the old values. Otherwise, <b>XtResizeWidget</b> writes the new width, height, and border_width values into the widget and, if the widget is realized, issues an <b>XConfigureWindow</b> call on the widget's window.</p>
<p>If the new width or height are different from the old values, <b>XtResizeWidget</b> calls the widget's resize procedure to notify it of the size change.</p>
<p>The <b>XtResizeWindow</b> function calls the <b>XConfigureWindow</b> Xlib function to make the window of the specified widget match its width, height, and border width. This request is done unconditionally because there is no way to tell if these values match the current values. Note that the widget's resize procedure is not called.</p>
<p>There are very few times to use <b>XtResizeWindow</b>; instead, you should use <b>XtResizeWidget</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtmakegeometryrequest/">XtMakeGeometryRequest</a>(3), <a href="/docs/linux/man/3-xtquerygeometry/">XtQueryGeometry</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
