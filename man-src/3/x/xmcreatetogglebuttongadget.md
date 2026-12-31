---
title: "xmcreatetogglebuttongadget(3)"
name: "xmcreatetogglebuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatetogglebuttongadget/"
description: "XmCreateToggleButtonGadget – The ToggleButtonGadget creation function \"XmCreateToggleButton\\%Gadget\" \"creation functions\" \"XmCreateToggleButton\\%Gadget\""
---

<p><b>XmCreateToggleButtonGadget</b> – The ToggleButtonGadget creation function &quot;XmCreateToggleButton\%Gadget&quot; &quot;creation functions&quot; &quot;XmCreateToggleButton\%Gadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ToggleBG.h&gt;
Widget XmCreateToggleButtonGadget(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateToggleButtonGadget</b> creates an instance of a ToggleButtonGadget and returns the associated widget ID.</p>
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
<p>For a complete definition of ToggleButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmtogglebuttongadget/">XmToggleButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ToggleButtonGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtogglebuttongadget/">XmToggleButtonGadget</a></b>(3).</p>
