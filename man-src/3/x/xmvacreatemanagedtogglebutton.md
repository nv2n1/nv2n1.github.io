---
title: "xmvacreatemanagedtogglebutton(3)"
name: "xmvacreatemanagedtogglebutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedtogglebutton/"
description: "XmVaCreateToggleButton, XmVaCreateManagedToggleButton – A ToggleButton widget convenience creation functions. \"XmVaCreateToggleToggleButton\" \"XmVaCreateManagedToggleButton\" \"creation functions\" \"XmVaCreateToggleButton\""
---

<p><b>XmVaCreateToggleButton</b>, <b>XmVaCreateManagedToggleButton</b> – A ToggleButton widget convenience creation functions. &quot;XmVaCreateToggleToggleButton&quot; &quot;XmVaCreateManagedToggleButton&quot; &quot;creation functions&quot; &quot;XmVaCreateToggleButton&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleB.h&gt;
Widget XmVaCreateToggleButton(
Widget parent,
String name,
...);
Widget XmVaCreateManagedToggleButton(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateToggleButton</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateToggleButton</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ToggleButton and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ToggleButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatetogglebutton/">XmCreateToggleButton</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
