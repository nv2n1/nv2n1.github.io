---
title: "xmcreatecascadebuttongadget(3)"
name: "xmcreatecascadebuttongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatecascadebuttongadget/"
description: "XmCreateCascadeButtonGadget – The CascadeButtonGadget creation function \"XmCreateCascadeButton\\%Gadget\" \"creation functions\" \"XmCreateCascadeButton\\%Gadget\""
---

<p><b>XmCreateCascadeButtonGadget</b> – The CascadeButtonGadget creation function &quot;XmCreateCascadeButton\%Gadget&quot; &quot;creation functions&quot; &quot;XmCreateCascadeButton\%Gadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CascadeBG.h&gt;
Widget XmCreateCascadeButtonGadget(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateCascadeButtonGadget</b> creates an instance of a CascadeButtonGadget and returns the associated widget ID.</p>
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
<p>For a complete definition of CascadeButtonGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the CascadeButtonGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3).</p>
