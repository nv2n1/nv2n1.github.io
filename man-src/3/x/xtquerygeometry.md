---
title: "xtquerygeometry(3)"
name: "xtquerygeometry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtquerygeometry/"
description: "XtQueryGeometry – query the preferred geometry of a child widget"
---

<p>XtQueryGeometry – query the preferred geometry of a child widget</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtGeometryResult XtQueryGeometry(Widget <i>w</i>, XtWidgetGeometry *<i>intended</i>, XtWidgetGeometry *<i>preferred_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>intended</i></dt> 
<dd>Specifies any changes the parent plans to make to the child's geometry or NULL.</dd> 
<dt><i>preferred_return</i></dt> 
<dd>Returns the child widget's preferred geometry.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>To discover a child's preferred geometry, the child's parent sets any changes that it intends to make to the child's geometry in the corresponding fields of the intended structure, sets the corresponding bits in intended.request_mode, and calls <b>XtQueryGeometry</b>.</p>
<p><b>XtQueryGeometry</b> clears all bits in the preferred_return-&gt;request_mode and checks the query_geometry field of the specified widget's class record. If query_geometry is not NULL, <b>XtQueryGeometry</b> calls the query_geometry procedure and passes as arguments the specified widget, intended, and preferred_return structures. If the intended argument is NULL, <b>XtQueryGeometry</b> replaces it with a pointer to an <b>XtWidgetGeometry</b> structure with request_mode=0 before calling query_geometry.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtconfigurewidget/">XtConfigureWidget</a>(3), <a href="/docs/linux/man/3-xtmakegeometryrequest/">XtMakeGeometryRequest</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
