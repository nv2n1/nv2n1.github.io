---
title: "xmcreateframe(3)"
name: "xmcreateframe"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateframe/"
description: "XmCreateFrame – The Frame widget creation function \"XmCreateFrame\" \"creation functions\" \"XmCreateFrame\""
---

<p><b>XmCreateFrame</b> – The Frame widget creation function &quot;XmCreateFrame&quot; &quot;creation functions&quot; &quot;XmCreateFrame&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Frame.h&gt;
Widget XmCreateFrame(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateFrame</b> creates an instance of a Frame widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Frame and its associated resources, see <b><a href="/docs/linux/man/3-xmframe/">XmFrame</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Frame widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmframe/">XmFrame</a></b>(3).</p>
