---
title: "xmvacreatemanagedext18list(3)"
name: "xmvacreatemanagedext18list"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedext18list/"
description: "XmVaCreateExt18List, XmVaCreateManagedExt18List – A Form widget convenience creation functions. \"XmVaCreateExt18List\" \"XmVaCreateManagedExt18List\" \"creation functions\""
---

<p><b>XmVaCreateExt18List</b>, <b>XmVaCreateManagedExt18List</b> – A Form widget convenience creation functions. &quot;XmVaCreateExt18List&quot; &quot;XmVaCreateManagedExt18List&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Ext18List.h&gt;
Widget XmVaCreateExt18List(
Widget parent,
String name,
...);
Widget XmVaCreateManagedExt18List(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Ext18List widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateExt18List</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedExt18List</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Form and its associated resources, see <b><a href="/docs/linux/man/3-xmext18list/">XmExt18List</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Ext18List widget ID.</p> <h2>RELATED</h2>
<p><b>XmCreateExt18List</b>(3), <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xmext18list/">XmExt18List</a></b>(3).</p>
