---
title: "xmwidgetgetdisplayrect(3)"
name: "xmwidgetgetdisplayrect"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmwidgetgetdisplayrect/"
description: "XmWidgetGetDisplayRect – Retrieves display rectangle information for a widget \"XmWidgetGetDisplayRect\""
---

<p><b>XmWidgetGetDisplayRect</b> – Retrieves display rectangle information for a widget &quot;XmWidgetGetDisplayRect&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmWidgetGetDisplayRect(
Widget widget,
XRectangle *displayrect);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmWidgetGetDisplayRect</b> returns the width, height and the x and y-coordinates of the upper left corner of the display rectangle of the specified widget. The display rectangle is the smallest rectangle that encloses either a string or a pixmap.</p>
<p>If the widget contains a string, the return values specify the x and y-coordinates of the upper left corner of the display rectangle relative to the origin of the widget and the width and height in pixels.</p>
<p>In the case of a pixmap, the return values specify the x and y-coordinates of the upper left corner of the pixmap relative to the origin, and the width and height of the pixmap in pixels.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget ID</dd> 
<dt><i>displayrect</i></dt> 
<dd>Specifies a pointer to an XRectangle structure in which the x and y-coordinates, width and height of the display rectangle are returned</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if the specified widget has an associated display rectangle; otherwise, returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmwidgetgetbaselines/">XmWidgetGetBaselines</a></b>(3).</p>
