---
title: "xtmakegeometryrequest(3)"
name: "xtmakegeometryrequest"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtmakegeometryrequest/"
description: "XtMakeGeometryRequest, XtMakeResizeRequest – make geometry manager request"
---

<p>XtMakeGeometryRequest, XtMakeResizeRequest – make geometry manager request</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtGeometryResult XtMakeGeometryRequest(Widget <i>w</i>, XtWidgetGeometry *<i>request</i>, XtWidgetGeometry *<i>reply_return</i>);</p>
<p>XtGeometryResult XtMakeResizeRequest(Widget <i>w</i>, Dimension <i>width</i>, Dimension <i>height</i>, Dimension *<i>width_return</i>, Dimension *<i>height_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>reply_return</i></dt> 
<dd>Returns the allowed widget size or may be NULL if the requesting widget is not interested in handling <b>XtGeometryAlmost</b>.</dd> 
<dt><i>request</i></dt> 
<dd>Specifies the desired widget geometry (size, position, border width, and stacking order).</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget that is making the request.</dd> 
<dt><i>width_return</i></dt> 
<dd></dd> 
<dt><i>height_return</i></dt> 
<dd>Return the allowed widget width and height.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Depending on the condition, <b>XtMakeGeometryRequest</b> performs the following:</p>
<ul> <li>If the widget is unmanaged or the widget's parent is not realized, it makes the changes and returns <b>XtGeometryYes</b>.</li> <li>If the parent is not a subclass of <b>compositeWidgetClass</b> or the parent's geometry_manager is NULL, it issues an error.</li> <li>If the widget's being_destroyed field is <b>True</b>, it returns <b>XtGeometryNo</b>.</li> <li>If the widget x, y, width, height and border_width fields are all equal to the requested values, it returns <b>XtGeometryYes</b>; otherwise, it calls the parent's geometry_manager procedure with the given parameters.</li> <li>If the parent's geometry manager returns <b>XtGeometryYes</b> and if <b>XtCWQueryOnly</b> is not set in the request_mode and if the widget is realized, <b>XtMakeGeometryRequest</b> calls the <b>XConfigureWindow</b> Xlib function to reconfigure the widget's window (set its size, location, and stacking order as appropriate).</li> <li>If the geometry manager returns <b>XtGeometryDone</b>, the change has been approved and actually has been done. In this case, <b>XtMakeGeometryRequest</b> does no configuring and returns <b>XtGeometryYes</b>. <b>XtMakeGeometryRequest</b> never returns <b>XtGeometryDone</b>.</li>
</ul>
<p>Otherwise, <b>XtMakeGeometryRequest</b> returns the resulting value from the parent's geometry manager.</p>
<p>Children of primitive widgets are always unmanaged; thus, <b>XtMakeGeometryRequest</b> always returns <b>XtGeometryYes</b> when called by a child of a primitive widget.</p>
<p>The <b>XtMakeResizeRequest</b> function, a simple interface to <b>XtMakeGeometryRequest</b>, creates a <b>XtWidgetGeometry</b> structure and specifies that width and height should change. The geometry manager is free to modify any of the other window attributes (position or stacking order) to satisfy the resize request. If the return value is <b>XtGeometryAlmost</b>, width_return and height_return contain a compromise width and height. If these are acceptable, the widget should immediately make an <b>XtMakeResizeRequest</b> and request that the compromise width and height be applied. If the widget is not interested in <b>XtGeometryAlmost</b> replies, it can pass NULL for width_return and height_return.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtconfigurewidget/">XtConfigureWidget</a>(3), XtQueryGeometery(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
