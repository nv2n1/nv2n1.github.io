---
title: "xtsetmappedwhenmanaged(3)"
name: "xtsetmappedwhenmanaged"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetmappedwhenmanaged/"
description: "XtMapWidget, XtSetMappedWhenManaged, XtUnmapWidget – map and unmap widgets"
---

<p>XtMapWidget, XtSetMappedWhenManaged, XtUnmapWidget – map and unmap widgets</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtMapWidget(Widget <i>w</i>);</p>
<p>void XtSetMappedWhenManaged(Widget <i>w</i>, Boolean <i>map_when_managed</i>);</p>
<p>void XtUnmapWidget(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>map_when_managed</i></dt> 
<dd>Specifies a Boolean value that indicates the new value of the map_when_managed field.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the widget is realized and managed and if the new value of map_when_managed is <b>True</b>, <b>XtSetMappedWhenManaged</b> maps the window. If the widget is realized and managed and if the new value of map_when_managed is <b>False</b>, it unmaps the window. <b>XtSetMappedWhenManaged</b> is a convenience function that is equivalent to (but slightly faster than) calling <b>XtSetValues</b> and setting the new value for the mappedWhenManaged resource. As an alternative to using <b>XtSetMappedWhenManaged</b> to control mapping, a client may set mapped_when_managed to <b>False</b> and use <b>XtMapWidget</b> and <b>XtUnmapWidget</b> explicitly.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtmanagechildren/">XtManageChildren</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
