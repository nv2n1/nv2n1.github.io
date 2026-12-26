---
title: "tk_setminimumrequestsize(3)"
name: "tk_setminimumrequestsize"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setminimumrequestsize/"
description: "Tk_GeometryRequest, Tk_SetMinimumRequestSize, Tk_SetInternalBorder, Tk_SetInternalBorderEx – specify desired geometry or internal border for a window"
---

<p>Tk_GeometryRequest, Tk_SetMinimumRequestSize, Tk_SetInternalBorder, Tk_SetInternalBorderEx – specify desired geometry or internal border for a window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_GeometryRequest(tkwin, reqWidth, reqHeight)
Tk_SetMinimumRequestSize(tkwin, minWidth, minHeight)
Tk_SetInternalBorder(tkwin, width)
Tk_SetInternalBorderEx(tkwin, left, right, top, bottom)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window for which geometry is being requested.</dd> 
<dt>int <i>reqWidth</i> (in)</dt> 
<dd>Desired width for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>reqHeight</i> (in)</dt> 
<dd>Desired height for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>minWidth</i> (in)</dt> 
<dd>Desired minimum requested width for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>minHeight</i> (in)</dt> 
<dd>Desired minimum requested height for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Space to leave for internal border for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>left</i> (in)</dt> 
<dd>Space to leave for left side of internal border for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>right</i> (in)</dt> 
<dd>Space to leave for right side of internal border for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>top</i> (in)</dt> 
<dd>Space to leave for top side of internal border for <i>tkwin</i>, in pixel units.</dd> 
<dt>int <i>bottom</i> (in)</dt> 
<dd>Space to leave for bottom side of internal border for <i>tkwin</i>, in pixel units.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GeometryRequest</b> is called by widget code to indicate its preference for the dimensions of a particular window. The arguments to <b>Tk_GeometryRequest</b> are made available to the geometry manager for the window, which then decides on the actual geometry for the window. Although geometry managers generally try to satisfy requests made to <b>Tk_GeometryRequest</b>, there is no guarantee that this will always be possible. Widget code should not assume that a geometry request will be satisfied until it receives a <b>ConfigureNotify</b> event indicating that the geometry change has occurred. Widget code should never call procedures like <b>Tk_ResizeWindow</b> directly. Instead, it should invoke <b>Tk_GeometryRequest</b> and leave the final geometry decisions to the geometry manager.</p>
<p>If <i>tkwin</i> is a top-level window, then the geometry information will be passed to the window manager using the standard ICCCM protocol.</p>
<p><b>Tk_SetInternalBorder</b> is called by widget code to indicate that the widget has an internal border. This means that the widget draws a decorative border inside the window instead of using the standard X borders, which are external to the window's area. For example, internal borders are used to draw 3-D effects. <i>Width</i> specifies the width of the border in pixels. Geometry managers will use this information to avoid placing any children of <i>tkwin</i> overlapping the outermost <i>width</i> pixels of <i>tkwin</i>'s area.</p>
<p><b>Tk_SetInternalBorderEx</b> works like <b>Tk_SetInternalBorder</b> but lets you specify different widths for different sides of the window.</p>
<p><b>Tk_SetMinimumRequestSize</b> is called by widget code to indicate that a geometry manager should request at least this size for the widget. This allows a widget to have some control over its size when a propagating geometry manager is used inside it.</p>
<p>The information specified in calls to <b>Tk_GeometryRequest</b>, <b>Tk_SetMinimumRequestSize</b>, <b>Tk_SetInternalBorder</b> and <b>Tk_SetInternalBorderEx</b> can be retrieved using the macros <b>Tk_ReqWidth</b>, <b>Tk_ReqHeight</b>, <b>Tk_MinReqWidth</b>, <b>Tk_MinReqHeight</b>, <b>Tk_MinReqWidth</b>, <b>Tk_InternalBorderLeft</b>, <b>Tk_InternalBorderRight</b>, <b>Tk_InternalBorderTop</b> and <b>Tk_InternalBorderBottom</b>. See the <b>Tk_WindowId</b> manual entry for details.</p> <h2>KEYWORDS</h2>
<p>geometry, request</p>
