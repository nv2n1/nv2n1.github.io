---
title: "xmcreateradiobox(3)"
name: "xmcreateradiobox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateradiobox/"
description: "XmCreateRadioBox – A RowColumn widget convenience creation function \"XmCreateRadioBox\" \"creation functions\" \"XmCreateRadioBox\""
---

<p><b>XmCreateRadioBox</b> – A RowColumn widget convenience creation function &quot;XmCreateRadioBox&quot; &quot;creation functions&quot; &quot;XmCreateRadioBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateRadioBox(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateRadioBox</b> creates an instance of a RowColumn widget of type <b>XmWORK_AREA</b> and returns the associated widget ID. Typically, this is a composite widget that contains multiple ToggleButtonGadgets. The RadioBox arbitrates and ensures that at most one ToggleButtonGadget is on at any time.</p>
<p>Unless the application supplies other values in the <i>arglist</i>, this function provides initial values for several RowColumn resources. It initializes <b>XmNpacking</b> to <b>XmPACK_COLUMN</b>, <b>XmNradioBehavior</b> to True, <b>XmNisHomogeneous</b> to True, and <b>XmNentryClass</b> to <b>XmToggleButtonGadgetClass</b>.</p>
<p>In a RadioBox, the ToggleButton or ToggleButtonGadget resource <b>XmNindicatorType</b> defaults to <b>XmONE_OF_MANY</b>, and the ToggleButton or ToggleButtonGadget resource<b>XmNvisibleWhenOff</b> defaults to True.</p>
<p>This routine is provided as a convenience function for creating RowColumn widgets.</p>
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
<p><b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplecheckbox/">XmCreateSimpleCheckBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleradiobox/">XmCreateSimpleRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateworkarea/">XmCreateWorkArea</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatesimplecheckbox/">XmVaCreateSimpleCheckBox</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleradiobox/">XmVaCreateSimpleRadioBox</a></b>(3).</p>
