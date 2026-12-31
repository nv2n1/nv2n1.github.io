---
title: "xmvacreatemanagedarrowbuttongadget(3)"
name: "xmvacreatemanagedarrowbuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedarrowbuttongadget/"
description: "XmVaCreateArrowButtonGadget, XmVaCreateManagedArrowButtonGadget – A ArrowButtonGadget widget convenience creation functions. \"XmVaCreateArrowButtonGadget\" \"XmVaCreateManagedArrowButtonGadget\" \"creation functions\""
---

<p><b>XmVaCreateArrowButtonGadget</b>, <b>XmVaCreateManagedArrowButtonGadget</b> – A ArrowButtonGadget widget convenience creation functions. &quot;XmVaCreateArrowButtonGadget&quot; &quot;XmVaCreateManagedArrowButtonGadget&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ArrowBG.h&gt;
Widget XmVaCreateArrowButtonGadget(
Widget parent,
String name,
...);
Widget XmVaCreateManagedArrowButtonGadget(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ArrowButtonGadget widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateArrowButtonGadget</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedArrowButtonGadget</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ArrowButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmarrowbuttongadget/">XmArrowButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ArrowButtonGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmarrowbuttongadget/">XmArrowButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatearrowbuttongadget/">XmCreateArrowButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
