---
title: "xmvacreatemanageddropdown(3)"
name: "xmvacreatemanageddropdown"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanageddropdown/"
description: "XmVaCreateDropDown, XmVaCreateManagedDropDown – A DropDown widget convenience creation functions. \"XmVaCreateDropDown\" \"XmVaCreateManagedDropDown\" \"creation functions\" \"XmVaCreateDropDown\""
---

<p><b>XmVaCreateDropDown</b>, <b>XmVaCreateManagedDropDown</b> – A DropDown widget convenience creation functions. &quot;XmVaCreateDropDown&quot; &quot;XmVaCreateManagedDropDown&quot; &quot;creation functions&quot; &quot;XmVaCreateDropDown&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DropDown.h&gt;
Widget XmVaCreateDropDown(
Widget parent,
String name,
...);
Widget XmVaCreateManagedDropDown(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a DropDown widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateDropDown</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedDropDown</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of DropDown and its associated resources, see <b><a href="/docs/linux/man/3-xmdropdown/">XmDropDown</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DropDown widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropdown/">XmDropDown</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatedropdown/">XmCreateDropDown</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
