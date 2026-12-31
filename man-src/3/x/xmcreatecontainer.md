---
title: "xmcreatecontainer(3)"
name: "xmcreatecontainer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatecontainer/"
description: "XmCreateContainer – The Container widget creation function \"XmCreateContainer\" \"creation functions\" \"XmCreateContainer\""
---

<p><b>XmCreateContainer</b> – The Container widget creation function &quot;XmCreateContainer&quot; &quot;creation functions&quot; &quot;XmCreateContainer&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;
Widget XmCreateContainer(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateContainer</b> creates an instance of a Container widget and returns the associated widget ID.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl>
<p>For a complete definition of Container and its associated resources, see <b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p> <h2>RETURN</h2>
<p>This function returns the Container widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcontainer/">XmContainer</a></b>(3).</p>
