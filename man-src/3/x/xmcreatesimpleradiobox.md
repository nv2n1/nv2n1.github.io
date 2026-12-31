---
title: "xmcreatesimpleradiobox(3)"
name: "xmcreatesimpleradiobox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatesimpleradiobox/"
description: "XmCreateSimpleRadioBox – A RowColumn widget convenience creation function \"XmCreateSimpleRadioBox\" \"creation functions\" \"XmCreateSimpleRadioBox\""
---

<p><b>XmCreateSimpleRadioBox</b> – A RowColumn widget convenience creation function &quot;XmCreateSimpleRadioBox&quot; &quot;creation functions&quot; &quot;XmCreateSimpleRadioBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateSimpleRadioBox(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSimpleRadioBox</b> creates an instance of a RowColumn widget of type <b>XmWORK_AREA</b> and returns the associated widget ID.</p>
<p>This routine creates a RadioBox and its ToggleButtonGadget children. The name of each button is <b>button_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of buttons in the menu minus 1. Buttons are named and created in the order they are specified in the RowColumn simple menu creation resources supplied in the argument list.</p>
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
<p>A number of resources exist specifically for use with this and other simple menu creation routines. The only button type allowed in the <b>XmNbuttonType</b> resource is <b>XmRADIOBUTTON</b>. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateradiobox/">XmCreateRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplecheckbox/">XmCreateSimpleCheckBox</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleradiobox/">XmVaCreateSimpleRadioBox</a></b>(3).</p>
