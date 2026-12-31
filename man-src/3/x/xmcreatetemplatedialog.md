---
title: "xmcreatetemplatedialog(3)"
name: "xmcreatetemplatedialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatetemplatedialog/"
description: "XmCreateTemplateDialog – A MessageBox TemplateDialog convenience creation function \"XmCreateTemplateDialog\" \"create functions\" \"XmCreateTemplateDialog\""
---

<p><b>XmCreateTemplateDialog</b> – A MessageBox TemplateDialog convenience creation function &quot;XmCreateTemplateDialog&quot; &quot;create functions&quot; &quot;XmCreateTemplateDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MessageB.h&gt;
Widget XmCreateTemplateDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateTemplateDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged MessageBox child of the DialogShell. The MessageBox widget's <b>XmNdialogType</b> resource is set to <b>XmDIALOG_TEMPLATE</b>. By default, the TemplateDialog widget contains only the separator child. You can build a customized dialog by adding children to the TemplateDialog.</p>
<p>You can create the standard MessageBox pushbuttons, <b>Cancel</b>, <b>Help</b>, and <b>OK</b>, by specifying the associated callback and label string resources. Setting <b>XmNsymbolPixmap</b> or <b>XmNmessageString</b> creates a symbol or message label.</p>
<p>Use <b>XtManageChild</b> to pop up the TemplateDialog (passing the MessageBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateTemplateDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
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
<p>For a complete definition of MessageBox and its associated resources, see <b><a href="/docs/linux/man/3-xmmessagebox/">XmMessageBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the MessageBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmessagebox/">XmMessageBox</a></b>(3).</p>
