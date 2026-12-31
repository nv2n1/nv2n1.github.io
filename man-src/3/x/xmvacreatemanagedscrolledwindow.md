---
title: "xmvacreatemanagedscrolledwindow(3)"
name: "xmvacreatemanagedscrolledwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedscrolledwindow/"
description: "XmVaCreateManagedScrolledWindow – A ScrolledWindow widget convenience creation functions. \"XmVaCreateToggleScrolledWindow\" \"XmVaCreateManagedScrolledWindow\" \"creation functions\" \"XmVaCreateScrolledWindow\""
---

<p><b>XmVaCreateScrolledWindow</b>, <b>XmVaCreateManagedScrolledWindow</b> – A ScrolledWindow widget convenience creation functions. &quot;XmVaCreateToggleScrolledWindow&quot; &quot;XmVaCreateManagedScrolledWindow&quot; &quot;creation functions&quot; &quot;XmVaCreateScrolledWindow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrolledW.h&gt;
Widget XmVaCreateScrolledWindow(
Widget parent,
String name,
...);
Widget XmVaCreateManagedScrolledWindow(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateScrolledWindow</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateScrolledWindow</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ScrolledWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ScrolledWindow widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatescrolledwindow/">XmCreateScrolledWindow</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
