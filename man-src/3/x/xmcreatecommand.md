---
title: "xmcreatecommand(3)"
name: "xmcreatecommand"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatecommand/"
description: "XmCreateCommand – The Command widget creation function \"XmCreateCommand\" \"creation functions\" \"XmCreateCommand\""
---

<p><b>XmCreateCommand</b> – The Command widget creation function &quot;XmCreateCommand&quot; &quot;creation functions&quot; &quot;XmCreateCommand&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Command.h&gt;
Widget XmCreateCommand(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateCommand</b> creates an instance of a Command widget and returns the associated widget ID.</p>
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
