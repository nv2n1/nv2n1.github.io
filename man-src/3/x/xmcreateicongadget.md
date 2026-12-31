---
title: "xmcreateicongadget(3)"
name: "xmcreateicongadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateicongadget/"
description: "XmCreateIconGadget – The IconGadget widget creation function \"XmCreateIconGadget\" \"creation functions\" \"XmCreateIconGadget\""
---

<p><b>XmCreateIconGadget</b> – The IconGadget widget creation function &quot;XmCreateIconGadget&quot; &quot;creation functions&quot; &quot;XmCreateIconGadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/IconG.h&gt;
Widget XmCreateIconGadget(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateIconGadget</b> creates an instance of an IconGadget widget and returns the associated widget ID.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl>
<p>For a complete definition of IconGadget and its associated resources, see <b><a href="/docs/linux/man/3-xmicongadget/">XmIconGadget</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the IconGadget widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmicongadget/">XmIconGadget</a></b>(3).</p>
