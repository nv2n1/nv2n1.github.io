---
title: "xmcreatedrawingarea(3)"
name: "xmcreatedrawingarea"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatedrawingarea/"
description: "XmCreateDrawingArea – The DrawingArea widget creation function \"XmCreateDrawingArea\" \"creation functions\" \"XmCreateDrawingArea\""
---

<p><b>XmCreateDrawingArea</b> – The DrawingArea widget creation function &quot;XmCreateDrawingArea&quot; &quot;creation functions&quot; &quot;XmCreateDrawingArea&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DrawingA.h&gt;
Widget XmCreateDrawingArea(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateDrawingArea</b> creates an instance of a DrawingArea widget and returns the associated widget ID.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of DrawingArea and its associated resources, see <b><a href="/docs/linux/man/3-xmdrawingarea/">XmDrawingArea</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DrawingArea widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdrawingarea/">XmDrawingArea</a></b>(3).</p>
