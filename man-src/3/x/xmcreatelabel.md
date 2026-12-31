---
title: "xmcreatelabel(3)"
name: "xmcreatelabel"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatelabel/"
description: "XmCreateLabel – The Label widget creation function \"XmCreateLabel\" \"creation functions\" \"XmCreateLabel\""
---

<p><b>XmCreateLabel</b> – The Label widget creation function &quot;XmCreateLabel&quot; &quot;creation functions&quot; &quot;XmCreateLabel&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Label.h&gt;
Widget XmCreateLabel(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateLabel</b> creates an instance of a Label widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Label and its associated resources, see <b><a href="/docs/linux/man/3-xmlabel/">XmLabel</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Label widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlabel/">XmLabel</a></b>(3).</p>
