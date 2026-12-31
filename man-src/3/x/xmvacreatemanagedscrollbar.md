---
title: "xmvacreatemanagedscrollbar(3)"
name: "xmvacreatemanagedscrollbar"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedscrollbar/"
description: "XmVaCreateScrollBar, XmVaCreateManagedScrollBar – A ScrollBar widget convenience creation functions. \"XmVaCreateToggleScrollBar\" \"XmVaCreateManagedScrollBar\" \"creation functions\" \"XmVaCreateScrollBar\""
---

<p><b>XmVaCreateScrollBar</b>, <b>XmVaCreateManagedScrollBar</b> – A ScrollBar widget convenience creation functions. &quot;XmVaCreateToggleScrollBar&quot; &quot;XmVaCreateManagedScrollBar&quot; &quot;creation functions&quot; &quot;XmVaCreateScrollBar&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrollBar.h&gt;
Widget XmVaCreateScrollBar(
Widget parent,
String name,
...);
Widget XmVaCreateManagedScrollBar(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateScrollBar</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateScrollBar</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ScrollBar and its associated resources, see <b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ScrollBar widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrollbar/">XmScrollBar</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatescrollbar/">XmCreateScrollBar</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
