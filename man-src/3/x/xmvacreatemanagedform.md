---
title: "xmvacreatemanagedform(3)"
name: "xmvacreatemanagedform"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedform/"
description: "XmVaCreateForm, XmVaCreateManagedForm – A Form widget convenience creation functions. \"XmVaCreateForm\" \"XmVaCreateManagedForm\" \"creation functions\" \"XmVaCreateForm\""
---

<p><b>XmVaCreateForm</b>, <b>XmVaCreateManagedForm</b> – A Form widget convenience creation functions. &quot;XmVaCreateForm&quot; &quot;XmVaCreateManagedForm&quot; &quot;creation functions&quot; &quot;XmVaCreateForm&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Form.h&gt;
Widget XmVaCreateForm(
Widget parent,
String name,
...);
Widget XmVaCreateManagedForm(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Form widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateForm</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedForm</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Form and its associated resources, see <b><a href="/docs/linux/man/3-xmform/">XmForm</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Form widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmform/">XmForm</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateform/">XmCreateForm</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
