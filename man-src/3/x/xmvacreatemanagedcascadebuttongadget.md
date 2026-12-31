---
title: "xmvacreatemanagedcascadebuttongadget(3)"
name: "xmvacreatemanagedcascadebuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedcascadebuttongadget/"
description: "XmVaCreateManagedCascadeButtonGadget – A CascadeButtonGadget widget convenience creation functions. \"XmVaCreateCascadeButtonGadget\" \"XmVaCreateManagedCascadeButtonGadget\" \"creation functions\""
---

<p><b>XmVaCreateCascadeButtonGadget</b>, <b>XmVaCreateManagedCascadeButtonGadget</b> – A CascadeButtonGadget widget convenience creation functions. &quot;XmVaCreateCascadeButtonGadget&quot; &quot;XmVaCreateManagedCascadeButtonGadget&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CascadeBG.h&gt;
Widget XmVaCreateCascadeButtonGadget(
Widget parent,
String name,
...);
Widget XmVaCreateManagedCascadeButtonGadget(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a CascadeButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateCascadeButtonGadget</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedCascadeButtonGadget</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of CascadeButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the CascadeButtonGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatecascadebuttongadget/">XmCreateCascadeButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
