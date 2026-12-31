---
title: "xmcreatedropdown(3)"
name: "xmcreatedropdown"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatedropdown/"
description: "XmCreateDropDown – The default DropDown widget creation function"
---

<p><b>XmCreateDropDown</b> – The default DropDown widget creation function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DropDown.h&gt;
Widget XmCreateDropDown(
Widget parent,
String name,
ArgList arglist,
Cardinal arg_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateDropDown</b> creates an instance of a DropDown widget and returns the associated widget ID.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list.</dd> 
<dt><b>arg_count</b></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>).</dd>
</dl>
<p>For a complete definition of DropDown and its associated resources, see <b><a href="/docs/linux/man/3-xmdropdown/">XmDropDown</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DropDown widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropdown/">XmDropDown</a></b>(3).</p>
