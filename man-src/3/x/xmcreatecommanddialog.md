---
title: "xmcreatecommanddialog(3)"
name: "xmcreatecommanddialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatecommanddialog/"
description: "XmCreateCommandDialog – The Command CommandDialog convenience creation function \"XmCreateCommandDialog\" \"creation functions\" \"XmCreateCommandDialog\""
---

<p><b>XmCreateCommandDialog</b> – The Command CommandDialog convenience creation function &quot;XmCreateCommandDialog&quot; &quot;creation functions&quot; &quot;XmCreateCommandDialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Command.h&gt;
Widget XmCreateCommandDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateCommandDialog</b> is a convenience function that creates a DialogShell and an unmanaged Command child of the DialogShell. A CommandDialog is used for entering commands for processing.</p>
<p>Use <b>XtManageChild</b> to pop up the CommandDialog (passing the Command as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateCommandDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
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
<p>For a complete definition of Command and its associated resources, see <b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Command widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcommand/">XmCommand</a></b>(3).</p>
