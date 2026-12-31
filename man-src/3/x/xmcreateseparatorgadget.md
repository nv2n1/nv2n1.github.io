---
title: "xmcreateseparatorgadget(3)"
name: "xmcreateseparatorgadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateseparatorgadget/"
description: "XmCreateSeparatorGadget – The SeparatorGadget creation function \"XmCreateSeparatorGadget\" \"creation functions\" \"XmCreateSeparatorGadget\""
---

<p><b>XmCreateSeparatorGadget</b> – The SeparatorGadget creation function &quot;XmCreateSeparatorGadget&quot; &quot;creation functions&quot; &quot;XmCreateSeparatorGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SeparatoG.h&gt;
Widget XmCreateSeparatorGadget(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSeparatorGadget</b> creates an instance of a SeparatorGadget widget and returns the associated widget ID.</p>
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
<p>For a complete definition of SeparatorGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmseparatorgadget/">XmSeparatorGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the SeparatorGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmseparatorgadget/">XmSeparatorGadget</a></b>(3).</p>
