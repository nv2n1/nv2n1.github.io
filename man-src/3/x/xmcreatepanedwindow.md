---
title: "xmcreatepanedwindow(3)"
name: "xmcreatepanedwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatepanedwindow/"
description: "XmCreatePanedWindow – The PanedWindow widget creation function \"XmCreatePanedWindow\" \"creation functions\" \"XmCreatePanedWindow\""
---

<p><b>XmCreatePanedWindow</b> – The PanedWindow widget creation function &quot;XmCreatePanedWindow&quot; &quot;creation functions&quot; &quot;XmCreatePanedWindow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/PanedW.h&gt;
Widget XmCreatePanedWindow(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreatePanedWindow</b> creates an instance of a PanedWindow widget and returns the associated widget ID.</p>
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
<p>For a complete definition of PanedWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmpanedwindow/">XmPanedWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the PanedWindow widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmpanedwindow/">XmPanedWindow</a></b>(3).</p>
