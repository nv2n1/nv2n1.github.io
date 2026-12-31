---
title: "xmvacreatemanagedseparatorgadget(3)"
name: "xmvacreatemanagedseparatorgadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedseparatorgadget/"
description: "XmVaCreateManagedSeparatorGadget – A SeparatorGadget widget convenience creation functions. \"XmVaCreateToggleSeparatorGadget\" \"XmVaCreateManagedSeparatorGadget\" \"creation functions\" \"XmVaCreateSeparatorGadget\""
---

<p><b>XmVaCreateSeparatorGadget</b>, <b>XmVaCreateManagedSeparatorGadget</b> – A SeparatorGadget widget convenience creation functions. &quot;XmVaCreateToggleSeparatorGadget&quot; &quot;XmVaCreateManagedSeparatorGadget&quot; &quot;creation functions&quot; &quot;XmVaCreateSeparatorGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SeparatorG.h&gt;
Widget XmVaCreateSeparatorGadget(
Widget parent,
String name,
...);
Widget XmVaCreateManagedSeparatorGadget(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ToggleButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateSeparatorGadget</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateSeparatorGadget</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of SeparatorGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmseparatorgadget/">XmSeparatorGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the SeparatorGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmseparatorgadget/">XmSeparatorGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateseparatorgadget/">XmCreateSeparatorGadget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
