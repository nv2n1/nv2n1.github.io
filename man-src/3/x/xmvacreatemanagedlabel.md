---
title: "xmvacreatemanagedlabel(3)"
name: "xmvacreatemanagedlabel"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedlabel/"
description: "XmVaCreateLabel, XmVaCreateManagedLabel – A Label widget convenience creation functions. \"XmVaCreateLabel\" \"XmVaCreateManagedLabel\" \"creation functions\""
---

<p><b>XmVaCreateLabel</b>, <b>XmVaCreateManagedLabel</b> – A Label widget convenience creation functions. &quot;XmVaCreateLabel&quot; &quot;XmVaCreateManagedLabel&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Label.h&gt;
Widget XmVaCreateLabel(
Widget parent,
String name,
...);
Widget XmVaCreateManagedLabel(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a Label widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateLabel</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedLabel</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Label and its associated resources, see <b><a href="/docs/linux/man/3-xmlabel/">XmLabel</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Label widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlabel/">XmLabel</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatelabel/">XmCreateLabel</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
