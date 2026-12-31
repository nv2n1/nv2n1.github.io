---
title: "xmscrolledwindowsetareas(3)"
name: "xmscrolledwindowsetareas"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscrolledwindowsetareas/"
description: "XmScrolledWindowSetAreas – A ScrolledWindow function that adds or changes a window work region and a horizontal or vertical ScrollBar widget to the ScrolledWindow widget \"XmScrolledWindowSetAreas\" \"ScrolledWindow..."
---

<p><b>XmScrolledWindowSetAreas</b> – A ScrolledWindow function that adds or changes a window work region and a horizontal or vertical ScrollBar widget to the ScrolledWindow widget &quot;XmScrolledWindowSetAreas&quot; &quot;ScrolledWindow functions&quot; &quot;XmScrolledWindowSetAreas&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrolledW.h&gt;
void XmScrolledWindowSetAreas(
Widget widget,
Widget horizontal_scrollbar,
Widget vertical_scrollbar,
Widget work_region);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmScrolledWindowSetAreas</b> adds or changes a window work region and a horizontal or vertical ScrollBar widget to the ScrolledWindow widget for the application. Each widget is optional and may be passed as NULL. This function is obsolete and exists for compatibility with other releases. Use the <b>XmNscrolledWindowChildType</b> resource of <b>XmScrolledWindow</b> instead.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ScrolledWindow widget ID.</dd> 
<dt><i>horizontal_scrollbar</i></dt> 
<dd>Specifies the ScrollBar widget ID for the horizontal ScrollBar to be associated with the ScrolledWindow widget. Set this ID only after creating an instance of the ScrolledWindow widget. The resource name associated with this argument is <b>XmNhorizontalScrollBar</b>.</dd> 
<dt><i>vertical_scrollbar</i></dt> 
<dd>Specifies the ScrollBar widget ID for the vertical ScrollBar to be associated with the ScrolledWindow widget. Set this ID only after creating an instance of the ScrolledWindow widget. The resource name associated with this argument is <b>XmNverticalScrollBar</b>.</dd> 
<dt><i>work_region</i></dt> 
<dd>Specifies the widget ID for the work window to be associated with the ScrolledWindow widget. Set this ID only after creating an instance of the ScrolledWindow widget. The attribute name associated with this argument is <b>XmNworkWindow</b>.</dd>
</dl>
<p>For a complete definition of ScrolledWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p>
