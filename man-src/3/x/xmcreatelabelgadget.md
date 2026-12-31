---
title: "xmcreatelabelgadget(3)"
name: "xmcreatelabelgadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatelabelgadget/"
description: "XmCreateLabelGadget – The LabelGadget creation function \"XmCreateLabelGadget\" \"creation functions\" \"XmCreateLabelGadget\""
---

<p><b>XmCreateLabelGadget</b> – The LabelGadget creation function &quot;XmCreateLabelGadget&quot; &quot;creation functions&quot; &quot;XmCreateLabelGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/LabelG.h&gt;
Widget XmCreateLabelGadget(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateLabelGadget</b> creates an instance of a LabelGadget widget and returns the associated widget ID.</p>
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
<p>For a complete definition of LabelGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmlabelgadget/">XmLabelGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the LabelGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlabelgadget/">XmLabelGadget</a></b>(3).</p>
