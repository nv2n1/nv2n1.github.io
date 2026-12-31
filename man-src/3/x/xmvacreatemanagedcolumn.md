---
title: "xmvacreatemanagedcolumn(3)"
name: "xmvacreatemanagedcolumn"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedcolumn/"
description: "XmVaCreateColumn, XmVaCreateManagedColumn – A Column widget convenience creation functions. \"XmVaCreateColumn\" \"XmVaCreateManagedColumn\" \"creation functions\""
---

<p><b>XmVaCreateColumn</b>, <b>XmVaCreateManagedColumn</b> – A Column widget convenience creation functions. &quot;XmVaCreateColumn&quot; &quot;XmVaCreateManagedColumn&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Column.h&gt;
Widget XmVaCreateColumn(
Widget parent,
String name,
...);
Widget XmVaCreateManagedColumn(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Column widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateColumn</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedColumn</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Column and its associated resources, see <b><a href="/docs/linux/man/3-xmcolumn/">XmColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Column widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcolumn/">XmColumn</a></b>(3), <b>XmCreateColumn</b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
