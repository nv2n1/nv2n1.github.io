---
title: "xmvacreatemanageddatafield(3)"
name: "xmvacreatemanageddatafield"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanageddatafield/"
description: "XmVaCreateDataField, XmVaCreateManagedDataField – A DataField widget convenience creation functions. \"XmVaCreateDataField\" \"XmVaCreateManagedDataField\" \"creation functions\""
---

<p><b>XmVaCreateDataField</b>, <b>XmVaCreateManagedDataField</b> – A DataField widget convenience creation functions. &quot;XmVaCreateDataField&quot; &quot;XmVaCreateManagedDataField&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DataF.h&gt;
Widget XmVaCreateDataField(
Widget parent,
String name,
...);
Widget XmVaCreateManagedDataField(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a DataField widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateDataField</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedDataField</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of DataField and its associated resources, see <b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the DataField widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdatafield/">XmDataField</a></b>(3), <b>XmCreateDataField</b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
