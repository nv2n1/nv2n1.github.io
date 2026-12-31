---
title: "xmcreateformdialog(3)"
name: "xmcreateformdialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateformdialog/"
description: "XmCreateFormDialog – A Form FormDialog convenience creation function \"XmCreateFormDialog\" \"creation functions\" \"XmCreateFormDialog\""
---

<p><b>XmCreateFormDialog</b> – A Form FormDialog convenience creation function &quot;XmCreateFormDialog&quot; &quot;creation functions&quot; &quot;XmCreateFormDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Form.h&gt;
Widget XmCreateFormDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateFormDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged Form child of the DialogShell. A FormDialog is used for interactions not supported by the standard dialog set. This function does not automatically create any labels, buttons, or other dialog components. Such components should be added by the application after the FormDialog is created.</p>
<p>Use <b>XtManageChild</b> to pop up the FormDialog (passing the Form as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateFormDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of Form and its associated resources, see <b><a href="/docs/linux/man/3-xmform/">XmForm</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Form widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmform/">XmForm</a></b>(3).</p>
