---
title: "xmcreatemessagedialog(3)"
name: "xmcreatemessagedialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatemessagedialog/"
description: "XmCreateMessageDialog – The MessageBox MessageDialog convenience creation function \"XmCreateMessageDialog\" \"creation functions\" \"XmCreateMessageDialog\""
---

<p><b>XmCreateMessageDialog</b> – The MessageBox MessageDialog convenience creation function &quot;XmCreateMessageDialog&quot; &quot;creation functions&quot; &quot;XmCreateMessageDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MessageB.h&gt;
Widget XmCreateMessageDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateMessageDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged MessageBox child of the DialogShell. A MessageDialog is used for common interaction tasks, which include giving information, asking questions, and reporting errors. It includes a symbol, a message, and three buttons. By default, there is no symbol. The default button labels are <b>OK</b>, <b>Cancel</b>, and <b>Help</b>.</p>
<p>Use <b>XtManageChild</b> to pop up the MessageDialog (passing the MessageBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateMessageDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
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
