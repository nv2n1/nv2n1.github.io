---
title: "xmcreatescrolledwindow(3)"
name: "xmcreatescrolledwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatescrolledwindow/"
description: "XmCreateScrolledWindow – The ScrolledWindow widget creation function \"XmCreateScrolledWindow\" \"creation functions\" \"XmCreateScrolledWindow\""
---

<p><b>XmCreateScrolledWindow</b> – The ScrolledWindow widget creation function &quot;XmCreateScrolledWindow&quot; &quot;creation functions&quot; &quot;XmCreateScrolledWindow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrolledW.h&gt;
Widget XmCreateScrolledWindow(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateScrolledWindow</b> creates an instance of a ScrolledWindow widget and returns the associated widget ID.</p>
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
<p>For a complete definition of ScrolledWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ScrolledWindow widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p>
