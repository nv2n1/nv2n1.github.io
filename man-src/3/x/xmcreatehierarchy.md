---
title: "xmcreatehierarchy(3)"
name: "xmcreatehierarchy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatehierarchy/"
description: "XmCreateHierarchy – The Hierarchy widget creation function \"XmCreateHierarchy\" \"creation functions\" \"XmCreateHierarchy\""
---

<p><b>XmCreateHierarchy</b> – The Hierarchy widget creation function &quot;XmCreateHierarchy&quot; &quot;creation functions&quot; &quot;XmCreateHierarchy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Hierarchy.h&gt;
Widget XmCreateHierarchy(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateHierarchy</b> creates an instance of a Hierarchy widget and returns the associated widget ID.</p>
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
<p>For a complete definition of Hierarchy and its associated resources, see <b><a href="/docs/linux/man/3-xmhierarchy/">XmHierarchy</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the Hierarchy widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmhierarchy/">XmHierarchy</a></b>(3).</p>
