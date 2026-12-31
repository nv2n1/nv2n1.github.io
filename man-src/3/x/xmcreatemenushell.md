---
title: "xmcreatemenushell(3)"
name: "xmcreatemenushell"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatemenushell/"
description: "XmCreateMenuShell – The MenuShell widget creation function \"XmCreateMenuShell\" \"creation functions\" \"XmCreateMenuShell\""
---

<p><b>XmCreateMenuShell</b> – The MenuShell widget creation function &quot;XmCreateMenuShell&quot; &quot;creation functions&quot; &quot;XmCreateMenuShell&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MenuShell.h&gt;
Widget XmCreateMenuShell(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateMenuShell</b> creates an instance of a MenuShell widget and returns the associated widget ID.</p>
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
<p>For a complete definition of MenuShell and its associated resources, see <b><a href="/docs/linux/man/3-xmmenushell/">XmMenuShell</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the MenuShell widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmenushell/">XmMenuShell</a></b>(3).</p>
