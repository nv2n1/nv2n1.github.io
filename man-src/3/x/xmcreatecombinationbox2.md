---
title: "xmcreatecombinationbox2(3)"
name: "xmcreatecombinationbox2"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatecombinationbox2/"
description: "XmCreateCombinationBox2 – The CombinationBox2 widget creation function \"XmCreateCombinationBox2\" \"creation functions\" \"XmCreateCombinationBox2\""
---

<p><b>XmCreateCombinationBox2</b> – The CombinationBox2 widget creation function &quot;XmCreateCombinationBox2&quot; &quot;creation functions&quot; &quot;XmCreateCombinationBox2&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ArrowB.h&gt;
Widget XmCreateCombinationBox2(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateCombinationBox2</b> creates an instance of an ArrowButton widget and returns the associated widget ID.</p>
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
<p>For a complete definition of ArrowButton and its associated resources, see <b>XmCombinationBox2</b>(3).</p> <h2>RETURN</h2>
<p>Returns the CombinationBox2 widget ID.</p> <h2>RELATED</h2>
<p><b>XmCombinationBox2</b>(3).</p>
