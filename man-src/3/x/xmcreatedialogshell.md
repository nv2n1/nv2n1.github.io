---
title: "xmcreatedialogshell(3)"
name: "xmcreatedialogshell"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatedialogshell/"
description: "XmCreateDialogShell – The DialogShell widget creation function \"XmCreateDialogShell\" \"creation functions\" \"XmCreateDialogShell\""
---

<p><b>XmCreateDialogShell</b> – The DialogShell widget creation function &quot;XmCreateDialogShell&quot; &quot;creation functions&quot; &quot;XmCreateDialogShell&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DialogS.h&gt;
Widget XmCreateDialogShell(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateDialogShell</b> creates an instance of a DialogShell widget and returns the associated widget ID.</p>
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
<p>For a complete definition of DialogShell and its associated resources, see <b><a href="/docs/linux/man/3-xmdialogshell/">XmDialogShell</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DialogShell widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdialogshell/">XmDialogShell</a></b>(3).</p>
