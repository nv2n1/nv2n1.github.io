---
title: "xmvacreatemanagedcolorselector(3)"
name: "xmvacreatemanagedcolorselector"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedcolorselector/"
description: "XmVaCreateColorSelector, XmVaCreateManagedColorSelector – A ColorSelector widget convenience creation functions. \"XmVaCreateColorSelector\" \"XmVaCreateManagedColorSelector\" \"creation functions\""
---

<p><b>XmVaCreateColorSelector</b>, <b>XmVaCreateManagedColorSelector</b> – A ColorSelector widget convenience creation functions. &quot;XmVaCreateColorSelector&quot; &quot;XmVaCreateManagedColorSelector&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ColorS.h&gt;
Widget XmVaCreateColorSelector(
Widget parent,
String name,
...);
Widget XmVaCreateManagedColorSelector(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ColorSelector widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateColorSelector</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreatemanagedColorSelector</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ColorSelector and its associated resources, see <b><a href="/docs/linux/man/3-xmcolorselector/">XmColorSelector</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ColorSelector widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcolorselector/">XmColorSelector</a></b>(3), <b>XmCreateColorSelector</b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
