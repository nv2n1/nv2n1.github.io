---
title: "xmcreatecascadebutton(3)"
name: "xmcreatecascadebutton"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatecascadebutton/"
description: "XmCreateCascadeButton – The CascadeButton widget creation function \"XmCreateCascadeButton\" \"creation functions\" \"XmCreateCascadeButton\""
---

<p><b>XmCreateCascadeButton</b> – The CascadeButton widget creation function &quot;XmCreateCascadeButton&quot; &quot;creation functions&quot; &quot;XmCreateCascadeButton&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CascadeB.h&gt;
Widget XmCreateCascadeButton(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateCascadeButton</b> creates an instance of a CascadeButton widget and returns the associated widget ID.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID. The parent must be a RowColumn widget.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of CascadeButton and its associated resources, see <b><a href="/docs/linux/man/3-xmcascadebutton/">XmCascadeButton</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the CascadeButton widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebutton/">XmCascadeButton</a></b>(3).</p>
