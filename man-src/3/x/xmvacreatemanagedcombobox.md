---
title: "xmvacreatemanagedcombobox(3)"
name: "xmvacreatemanagedcombobox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatemanagedcombobox/"
description: "XmVaCreateComboBox, XmVaCreateManagedComboBox – A ComboBox widget convenience creation functions. \"XmVaCreateComboBox\" \"XmVaCreateManagedComboBox\" \"creation functions\""
---

<p><b>XmVaCreateComboBox</b>, <b>XmVaCreateManagedComboBox</b> – A ComboBox widget convenience creation functions. &quot;XmVaCreateComboBox&quot; &quot;XmVaCreateManagedComboBox&quot; &quot;creation functions&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
Widget XmVaCreateComboBox(
Widget parent,
String name,
...);
Widget XmVaCreateManagedComboBox(
Widget parent,
String name,
...);</code></pre><h2>DESCRIPTION</h2>
<p>These functions create an instance of a ComboBox widget and returns the associated widget ID. These routines use the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>The <b>XmVaCreateComboBox</b> function is a convenience routine that calls <b>XtCreateWidget</b>.</p>
<p>The <b>XmVaCreateManagedComboBox</b> function is a convenience routine that calls <b>XtCreateManagedWidget</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list to override the resource defaults.</dd>
</dl>
<p>For a complete definition of ComboBox and its associated resources, see <b><a href="/docs/linux/man/3-xmcombobox/">XmComboBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ComboBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcombobox/">XmComboBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatecombobox/">XmCreateComboBox</a></b>(3), <b><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a></b>(3), and <b><a href="/docs/linux/man/3-xtcreatemanagedwidget/">XtCreateManagedWidget</a></b>(3).</p>
