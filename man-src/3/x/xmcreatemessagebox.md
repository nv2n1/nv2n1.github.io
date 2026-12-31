---
title: "xmcreatemessagebox(3)"
name: "xmcreatemessagebox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatemessagebox/"
description: "XmCreateMessageBox – The MessageBox widget creation function \"XmCreateMessageBox\" \"creation functions\" \"XmCreateMessageBox\""
---

<p><b>XmCreateMessageBox</b> – The MessageBox widget creation function &quot;XmCreateMessageBox&quot; &quot;creation functions&quot; &quot;XmCreateMessageBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MessageB.h&gt;
Widget XmCreateMessageBox(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateMessageBox</b> creates an unmanaged MessageBox. A MessageBox is used for common interaction tasks, which include giving information, asking questions, and reporting errors. It includes an optional symbol, a message, and three buttons.</p>
<p>By default, there is no symbol. The default button labels are <b>OK</b>, <b>Cancel</b>, and <b>Help</b>.</p>
<p>If the parent of the MessageBox is a DialogShell, use <b>XtManageChild</b> to pop up the MessageBox (passing the MessageBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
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
