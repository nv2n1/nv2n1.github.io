---
title: "xmcreatescale(3)"
name: "xmcreatescale"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatescale/"
description: "XmCreateScale – The Scale widget creation function \"XmCreateScale\" \"creation functions\" \"XmCreateScale\""
---

<p><b>XmCreateScale</b> – The Scale widget creation function &quot;XmCreateScale&quot; &quot;creation functions&quot; &quot;XmCreateScale&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Scale.h&gt;
Widget XmCreateScale(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateScale</b> creates an instance of a Scale widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Scale and its associated resources, see <b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Scale widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscale/">XmScale</a></b>(3).</p>
