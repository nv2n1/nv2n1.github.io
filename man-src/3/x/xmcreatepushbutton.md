---
title: "xmcreatepushbutton(3)"
name: "xmcreatepushbutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatepushbutton/"
description: "XmCreatePushButton – The PushButton widget creation function \"XmCreatePushButton\" \"creation functions\" \"XmCreatePushButton\""
---

<p><b>XmCreatePushButton</b> – The PushButton widget creation function &quot;XmCreatePushButton&quot; &quot;creation functions&quot; &quot;XmCreatePushButton&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/PushB.h&gt;
Widget XmCreatePushButton(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreatePushButton</b> creates an instance of a PushButton widget and returns the associated widget ID.</p>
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
<p>For a complete definition of PushButton and its associated resources, see <b><a href="/docs/linux/man/3-xmpushbutton/">XmPushButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the PushButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmpushbutton/">XmPushButton</a></b>(3).</p>
