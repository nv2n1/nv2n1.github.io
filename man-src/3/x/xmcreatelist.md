---
title: "xmcreatelist(3)"
name: "xmcreatelist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatelist/"
description: "XmCreateList – The List widget creation function \"XmCreateList\" \"creation functions\" \"XmCreateList\""
---

<p><b>XmCreateList</b> – The List widget creation function &quot;XmCreateList&quot; &quot;creation functions&quot; &quot;XmCreateList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;
Widget XmCreateList(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateList</b> creates an instance of a List widget and returns the associated widget ID.</p>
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
<p>For a complete definition of List and its associated resources, see <b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the List widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmlist/">XmList</a></b>(3).</p>
