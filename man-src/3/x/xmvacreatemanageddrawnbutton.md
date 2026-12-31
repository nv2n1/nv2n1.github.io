---
title: "xmvacreatemanageddrawnbutton(3)"
name: "xmvacreatemanageddrawnbutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanageddrawnbutton/"
description: "XmVaCreateDrawnButton, XmVaCreateManagedDrawnButton – A DrawnButton widget convenience creation functions. \"XmVaCreateDrawnButton\" \"XmVaCreateManagedDrawnButton\" \"creation functions\""
---

<p><b>XmVaCreateDrawnButton</b>, <b>XmVaCreateManagedDrawnButton</b> – A DrawnButton widget convenience creation functions. &quot;XmVaCreateDrawnButton&quot; &quot;XmVaCreateManagedDrawnButton&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DrawnB.h&gt;
Widget XmVaCreateDrawnButton(
Widget parent,
String name,
...);
Widget XmVaCreateManagedDrawnButton(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a DrawnButton widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateDrawnButton</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedDrawnButton</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of DrawnButton and its associated resources, see <b><a href="/docs/linux/man/3-xmdrawnbutton/">XmDrawnButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DrawnButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdrawnbutton/">XmDrawnButton</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatedrawnbutton/">XmCreateDrawnButton</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
