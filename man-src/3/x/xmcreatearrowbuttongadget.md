---
title: "xmcreatearrowbuttongadget(3)"
name: "xmcreatearrowbuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatearrowbuttongadget/"
description: "XmCreateArrowButtonGadget – The ArrowButtonGadget creation function \"XmCreateArrowButton\\%Gadget\" \"creation functions\" \"XmCreateArrowButton\\%Gadget\""
---

<p><b>XmCreateArrowButtonGadget</b> – The ArrowButtonGadget creation function &quot;XmCreateArrowButton\%Gadget&quot; &quot;creation functions&quot; &quot;XmCreateArrowButton\%Gadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ArrowBG.h&gt;
Widget XmCreateArrowButtonGadget(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateArrowButtonGadget</b> creates an instance of an ArrowButtonGadget widget and returns the associated widget ID.</p>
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
<p>For a complete definition of ArrowButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmarrowbuttongadget/">XmArrowButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ArrowButtonGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmarrowbuttongadget/">XmArrowButtonGadget</a></b>(3).</p>
