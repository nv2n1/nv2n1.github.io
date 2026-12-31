---
title: "xmvacreatemanagedscale(3)"
name: "xmvacreatemanagedscale"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedscale/"
description: "XmVaCreateScale, XmVaCreateManagedScale – A Scale widget convenience creation functions. \"XmVaCreateToggleScale\" \"XmVaCreateManagedScale\" \"creation functions\" \"XmVaCreateScale\""
---

<p><b>XmVaCreateScale</b>, <b>XmVaCreateManagedScale</b> – A Scale widget convenience creation functions. &quot;XmVaCreateToggleScale&quot; &quot;XmVaCreateManagedScale&quot; &quot;creation functions&quot; &quot;XmVaCreateScale&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Scale.h&gt;
Widget XmVaCreateScale(
Widget parent,
String name,
...);
Widget XmVaCreateManagedScale(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateScale</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateScale</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of Scale and its associated resources, see <b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Scale widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatescale/">XmCreateScale</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
