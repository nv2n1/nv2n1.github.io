---
title: "xmcreateworkarea(3)"
name: "xmcreateworkarea"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateworkarea/"
description: "XmCreateWorkArea – A function that creates a RowColumn WorkArea \"XmCreateWorkArea\" \"creation functions\" \"XmCreateWorkArea\""
---

<p><b>XmCreateWorkArea</b> – A function that creates a RowColumn WorkArea &quot;XmCreateWorkArea&quot; &quot;creation functions&quot; &quot;XmCreateWorkArea&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateWorkArea(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateWorkArea</b> creates an instance of a RowColumn widget and returns the associated widget ID. The widget is created with <b>XmNrowColumnType</b> set to <b>XmWORK_AREA</b>.</p>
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
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateradiobox/">XmCreateRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplecheckbox/">XmCreateSimpleCheckBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleradiobox/">XmCreateSimpleRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplecheckbox/">XmVaCreateSimpleCheckBox</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleradiobox/">XmVaCreateSimpleRadioBox</a></b>(3).</p>
