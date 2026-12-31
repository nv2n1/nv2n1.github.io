---
title: "xmcreatearrowbutton(3)"
name: "xmcreatearrowbutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatearrowbutton/"
description: "XmCreateArrowButton – The ArrowButton widget creation function \"XmCreateArrowButton\" \"creation functions\" \"XmCreateArrowButton\""
---

<p><b>XmCreateArrowButton</b> – The ArrowButton widget creation function &quot;XmCreateArrowButton&quot; &quot;creation functions&quot; &quot;XmCreateArrowButton&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ArrowB.h&gt;
Widget XmCreateArrowButton(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateArrowButton</b> creates an instance of an ArrowButton widget and returns the associated widget ID.</p>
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
<p>For a complete definition of ArrowButton and its associated resources, see <b><a href="/docs/linux/man/3-xmarrowbutton/">XmArrowButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ArrowButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmarrowbutton/">XmArrowButton</a></b>(3).</p>
