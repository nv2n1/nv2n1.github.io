---
title: "xmcreateseparator(3)"
name: "xmcreateseparator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateseparator/"
description: "XmCreateSeparator – The Separator widget creation function \"XmCreateSeparator\" \"creation functions\" \"XmCreateSeparator\""
---

<p><b>XmCreateSeparator</b> – The Separator widget creation function &quot;XmCreateSeparator&quot; &quot;creation functions&quot; &quot;XmCreateSeparator&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Separator.h&gt;
Widget XmCreateSeparator(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSeparator</b> creates an instance of a Separator widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Separator and its associated resources, see <b><a href="/docs/linux/man/3-xmseparator/">XmSeparator</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Separator widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmseparator/">XmSeparator</a></b>(3).</p>
