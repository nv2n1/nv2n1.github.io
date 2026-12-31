---
title: "xmvacreatemanageddrawingarea(3)"
name: "xmvacreatemanageddrawingarea"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanageddrawingarea/"
description: "XmVaCreateDrawingArea, XmVaCreateManagedDrawingArea – A DrawingArea widget convenience creation functions. \"XmVaCreateDrawingArea\" \"XmVaCreateManagedDrawingArea\" \"creation functions\""
---

<p><b>XmVaCreateDrawingArea</b>, <b>XmVaCreateManagedDrawingArea</b> – A DrawingArea widget convenience creation functions. &quot;XmVaCreateDrawingArea&quot; &quot;XmVaCreateManagedDrawingArea&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DrawingA.h&gt;
Widget XmVaCreateDrawingArea(
Widget parent,
String name,
...);
Widget XmVaCreateManagedDrawingArea(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a DrawingArea widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateDrawingArea</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedDrawingArea</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of DrawingArea and its associated resources, see <b><a href="/docs/linux/man/3-xmdrawingarea/">XmDrawingArea</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DrawingArea widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdrawingarea/">XmDrawingArea</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatedrawingarea/">XmCreateDrawingArea</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
