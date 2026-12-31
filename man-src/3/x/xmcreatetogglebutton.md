---
title: "xmcreatetogglebutton(3)"
name: "xmcreatetogglebutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatetogglebutton/"
description: "XmCreateToggleButton – The ToggleButton widget creation function \"XmCreateToggleButton\" \"creation functions\" \"XmCreateToggleButton\""
---

<p><b>XmCreateToggleButton</b> – The ToggleButton widget creation function &quot;XmCreateToggleButton&quot; &quot;creation functions&quot; &quot;XmCreateToggleButton&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleB.h&gt;
Widget XmCreateToggleButton(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateToggleButton</b> creates an instance of a ToggleButton widget and returns the associated widget ID.</p>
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
<p>For a complete definition of ToggleButton and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ToggleButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebutton/">XmToggleButton</a></b>(3).</p>
