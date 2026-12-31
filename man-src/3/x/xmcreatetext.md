---
title: "xmcreatetext(3)"
name: "xmcreatetext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatetext/"
description: "XmCreateText – The Text widget creation function \"XmCreateText\" \"creation functions\" \"XmCreateText\""
---

<p><b>XmCreateText</b> – The Text widget creation function &quot;XmCreateText&quot; &quot;creation functions&quot; &quot;XmCreateText&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;
Widget XmCreateText(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateText</b> creates an instance of a Text widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Text and its associated resources, see <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Text widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3).</p>
