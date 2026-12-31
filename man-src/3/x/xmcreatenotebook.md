---
title: "xmcreatenotebook(3)"
name: "xmcreatenotebook"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatenotebook/"
description: "XmCreateNotebook – The Notebook widget creation function \"XmCreateNotebook\" \"Notebook functions\" \"XmCreateNotebook\""
---

<p><b>XmCreateNotebook</b> – The Notebook widget creation function &quot;XmCreateNotebook&quot; &quot;Notebook functions&quot; &quot;XmCreateNotebook&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Notebook.h&gt;
void XmCreateNotebook(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateNotebook</b> creates an instance of a Notebook widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Notebook and its associated resources, see <b><a href="/docs/linux/man/3-xmnotebook/">XmNotebook</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Notebook widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmnotebook/">XmNotebook</a></b>(3).</p>
