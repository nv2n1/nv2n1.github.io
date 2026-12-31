---
title: "xmvacreatemanagedicongadget(3)"
name: "xmvacreatemanagedicongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedicongadget/"
description: "XmVaCreateIconGadget, XmVaCreateManagedIconGadget – A IconGadget widget convenience creation functions. \"XmVaCreateIconGadget\" \"XmVaCreateManagedIconGadget\" \"creation functions\""
---

<p><b>XmVaCreateIconGadget</b>, <b>XmVaCreateManagedIconGadget</b> – A IconGadget widget convenience creation functions. &quot;XmVaCreateIconGadget&quot; &quot;XmVaCreateManagedIconGadget&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/IconG.h&gt;
Widget XmVaCreateIconGadget(
Widget parent,
String name,
...);
Widget XmVaCreateManagedIconGadget(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a IconGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateIconGadget</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedIconGadget</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of IconGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmicongadget/">XmIconGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the IconGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmicongadget/">XmIconGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateicongadget/">XmCreateIconGadget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
