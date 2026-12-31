---
title: "xmcreateform(3)"
name: "xmcreateform"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateform/"
description: "XmCreateForm – The Form widget creation function \"XmCreateForm\" \"creation functions\" \"XmCreateForm\""
---

<p><b>XmCreateForm</b> – The Form widget creation function &quot;XmCreateForm&quot; &quot;creation functions&quot; &quot;XmCreateForm&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Form.h&gt;
Widget XmCreateForm(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateForm</b> creates an instance of a Form widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Form and its associated resources, see <b><a href="/docs/linux/man/3-xmform/">XmForm</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Form widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmform/">XmForm</a></b>(3).</p>
