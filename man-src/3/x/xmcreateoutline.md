---
title: "xmcreateoutline(3)"
name: "xmcreateoutline"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateoutline/"
description: "XmCreateOutline – The Outline widget creation function \"XmCreateOutline\" \"creation functions\" \"XmCreateOutline\""
---

<p><b>XmCreateOutline</b> – The Outline widget creation function &quot;XmCreateOutline&quot; &quot;creation functions&quot; &quot;XmCreateOutline&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Outline.h&gt;
Widget XmCreateOutline(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateOutline</b> creates an instance of a Outline widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Outline and its associated resources, see <b><a href="/docs/linux/man/3-xmoutline/">XmOutline</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Outline widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmoutline/">XmOutline</a></b>(3).</p>
