---
title: "xmvacreatesimplecheckbox(3)"
name: "xmvacreatesimplecheckbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatesimplecheckbox/"
description: "XmVaCreateSimpleCheckBox – A RowColumn widget convenience creation function \"XmVaCreateSimpleCheckBox\" \"creation functions\" \"XmVaCreateSimpleCheckBox\""
---

<p><b>XmVaCreateSimpleCheckBox</b> – A RowColumn widget convenience creation function &quot;XmVaCreateSimpleCheckBox&quot; &quot;creation functions&quot; &quot;XmVaCreateSimpleCheckBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmVaCreateSimpleCheckBox(
Widget parent,
String name,
XtCallbackProc callback);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmVaCreateSimpleCheckBox</b> creates an instance of a RowColumn widget of type <b>XmWORK_AREA</b> and returns the associated widget ID. This routine uses the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>This routine creates a CheckBox and its ToggleButtonGadget children. A CheckBox is similar to a RadioBox, except that more than one button can be selected at a time. The name of each button is <b>button_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of buttons in the menu minus 1. Buttons are named and created in the order in which they are specified in the variable portion of the argument list.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies a callback procedure to be called when a button's value changes. This callback function is added to each button after creation as the button's <b>XmNvalueChangedCallback</b>. The callback function is called when a button's value changes, and the button number is returned in the <i>client_data</i> field.</dd>
</dl>
<p>The variable portion of the argument list consists of groups of arguments. The first argument in each group is a constant or a string and determines which arguments follow in that group. The last argument in the list must be NULL. The following list describes the possible first arguments in each group of <i>varargs</i>:</p>
<dl> 
<dt><b>XmVaCHECKBUTTON</b></dt> 
<dd>This is followed by four additional arguments. The set specifies one button in the CheckBox and some of its resource values. The following list describes the additional four arguments, in order.</dd>
</dl> <dl> 
<dt><i>label</i></dt> 
<dd>The label string, of type <b>XmString</b></dd> 
<dt><i>mnemonic</i></dt> 
<dd>The mnemonic, of type <b>KeySym</b>. This is ignored in this release.</dd> 
<dt><i>accelerator</i></dt> 
<dd>The accelerator, of type <b>String</b>. This is ignored in this release.</dd> 
<dt><i>accelerator_text</i></dt> 
<dd>The accelerator text, of type <b>XmString</b>. This is ignored in this release.</dd>
</dl> <dl> 
<dt><i>resource_name</i></dt> 
<dd>This is followed by one additional argument, the value of the resource, of type <b>XtArgVal</b>. The pair specifies a resource and its value for the RowColumn widget.</dd> 
<dt><b>XtVaTypedArg</b></dt> 
<dd>This is followed by four additional arguments. The set specifies a resource and its value for the RowColumn widget. A resource type conversion is performed if necessary. Following are the additional four arguments, in order:</dd>
</dl> <dl> 
<dt><i>name</i></dt> 
<dd>The resource name, of type <b>String</b></dd> 
<dt><i>type</i></dt> 
<dd>The type of the resource value supplied, of type <b>String</b></dd> 
<dt><i>value</i></dt> 
<dd>The resource value (or a pointer to the resource value, depending on the type and size of the value), of type <b>XtArgVal</b></dd> 
<dt><i>size</i></dt> 
<dd>The size of the resource value in bytes, of type <i>int</i></dd>
</dl> <dl> 
<dt><b>XtVaNestedList</b></dt> 
<dd>This is followed by one additional argument of type XtVarArgsList. This argument is a nested list of <i>varargs</i> returned by <b>XtVaCreateArgsList</b>.</dd>
</dl>
<p>For more information on variable-length argument lists, see the X Toolkit Intrinsics documentation.</p>
<p>A number of resources exist specifically for use with this and other simple menu creation routines. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateradiobox/">XmCreateRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplecheckbox/">XmCreateSimpleCheckBox</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleradiobox/">XmCreateSimpleRadioBox</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleradiobox/">XmVaCreateSimpleRadioBox</a></b>(3).</p>
