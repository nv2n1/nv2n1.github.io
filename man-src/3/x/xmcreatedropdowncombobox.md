---
title: "xmcreatedropdowncombobox(3)"
name: "xmcreatedropdowncombobox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatedropdowncombobox/"
description: "XmCreateDropDownComboBox – The Drop-down ComboBox widget creation function"
---

<p><b>XmCreateDropDownComboBox</b> – The Drop-down ComboBox widget creation function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ComboBox.h&gt;
Widget XmCreateDropDownComboBox(
Widget parent,
String name,
ArgList arglist,
Cardinal arg_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateDropDownComboBox</b> creates an instance of a ComboBox widget of <b>XmNcomboBoxType</b> <b>XmDROP_DOWN_COMBO_BOX</b> and returns the associated widget ID.</p>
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
<p>For a complete definition of ComboBox and its associated resources, see <b><a href="/docs/linux/man/3-xmcombobox/">XmComboBox</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the ComboBox widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcombobox/">XmComboBox</a></b>(3).</p>
