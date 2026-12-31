---
title: "xmcreateerrordialog(3)"
name: "xmcreateerrordialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateerrordialog/"
description: "XmCreateErrorDialog – The MessageBox ErrorDialog convenience creation function \"XmCreateErrorDialog\" \"creation functions\" \"XmCreateErrorDialog\""
---

<p><b>XmCreateErrorDialog</b> – The MessageBox ErrorDialog convenience creation function &quot;XmCreateErrorDialog&quot; &quot;creation functions&quot; &quot;XmCreateErrorDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MessageB.h&gt;
Widget XmCreateErrorDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateErrorDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged MessageBox child of the DialogShell. An ErrorDialog warns the user of an invalid or potentially dangerous condition. It includes a symbol, a message, and three buttons. The default symbol is an octagon with a diagonal slash. The default button labels are <b>OK</b>, <b>Cancel</b>, and <b>Help</b>.</p>
<p>Use <b>XtManageChild</b> to pop up the ErrorDialog (passing the MessageBox as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateErrorDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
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
