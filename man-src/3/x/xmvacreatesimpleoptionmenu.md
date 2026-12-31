---
title: "xmvacreatesimpleoptionmenu(3)"
name: "xmvacreatesimpleoptionmenu"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatesimpleoptionmenu/"
description: "XmVaCreateSimpleOptionMenu – A RowColumn widget convenience creation function \"XmVaCreateSimpleOption\\%Menu\" \"creation functions\" \"XmVaCreateSimpleOption\\%Menu\""
---

<p><b>XmVaCreateSimpleOptionMenu</b> – A RowColumn widget convenience creation function &quot;XmVaCreateSimpleOption\%Menu&quot; &quot;creation functions&quot; &quot;XmVaCreateSimpleOption\%Menu&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmVaCreateSimpleOptionMenu(
Widget parent,
String name,
XmString option_label,
KeySym option_mnemonic,
int button_set,
XtCallbackProc callback);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmVaCreateSimpleOptionMenu</b> creates an instance of a RowColumn widget of type <b>XmMENU_OPTION</b> and returns the associated widget ID. This routine uses the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>This routine creates an OptionMenu and its Pulldown submenu containing PushButtonGadget or CascadeButtonGadget children. The name of each button is <b>button_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of buttons in the menu minus 1. The name of each separator is <b>separator_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of separators in the menu minus 1. Buttons and separators are named and created in the order in which they are specified in the variable portion of the argument list.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>option_label</i></dt> 
<dd>Specifies the label string to be used on the left side of the OptionMenu.</dd> 
<dt><i>option_mnemonic</i></dt> 
<dd>Specifies a keysym for a key that, when pressed by the user, posts the associated Pulldown menu pane.</dd> 
<dt><i>button_set</i></dt> 
<dd>Specifies which PushButtonGadget is initially set. The value is the integer <i>n</i> that corresponds to the <i>n</i>th PushButtonGadget specified in the variable portion of the argument list. Only a PushButtonGadget can be set, and only PushButtonGadgets are counted in determining the integer <i>n</i>. The first PushButtonGadget is number 0 (zero).</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies a callback procedure to be called when a button is activated. This callback function is added to each button after creation as the button's <b>XmNactivateCallback</b>. The callback function is called when a button is activated, and the button number is returned in the <i>client_data</i> field.</dd>
</dl>
<p>The variable portion of the argument list consists of groups of arguments. The first argument in each group is a constant or a string and determines which arguments follow in that group. The last argument in the list must be NULL. Following are the possible first arguments in each group of <i>varargs</i>:</p>
<dl> 
<dt><b>XmVaPUSHBUTTON</b></dt> 
<dd>This is followed by four additional arguments. The set specifies one button in the OptionMenu's Pulldown submenu and some of its resource values. The button created is a PushButtonGadget. Following are the additional four arguments, in order:</dd>
</dl> <dl> 
<dt><i>label</i></dt> 
<dd>The label string, of type <b>XmString</b></dd> 
<dt><i>mnemonic</i></dt> 
<dd>The mnemonic, of type <b>KeySym</b></dd> 
<dt><i>accelerator</i></dt> 
<dd>The accelerator, of type <b>String</b></dd> 
<dt><i>accelerator_text</i></dt> 
<dd>The accelerator text, of type <b>XmString</b></dd>
</dl> <dl> 
<dt><b>XmVaSEPARATOR</b></dt> 
<dd>This is followed by no additional arguments. It specifies one separator in the OptionMenu's Pulldown submenu.</dd> 
<dt><b>XmVaDOUBLE_SEPARATOR</b></dt> 
<dd>This is followed by no additional arguments. It specifies one separator in the OptionMenu's Pulldown submenu. The separator type is <b>XmDOUBLE_LINE</b>.</dd> 
<dt><i>resource_name</i></dt> 
<dd>This is followed by one additional argument, the value of the resource, of type <b>XtArgVal</b>. The pair specifies a resource and its value for the Pulldown submenu.</dd> 
<dt><b>XtVaTypedArg</b></dt> 
<dd>This is followed by four additional arguments. The set specifies a resource and its value for the Pulldown submenu. A resource type conversion is performed if necessary. Following are the additional four arguments, in order:</dd>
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
<dd>This is followed by one additional argument of type <b>XtVarArgsList</b>. This argument is a nested list of <i>varargs</i> returned by <b>XtVaCreateArgsList</b>.</dd>
</dl>
<p>The user can specify resources in a resource file for the automatically created widgets and gadgets of an OptionMenu. The following list identifies the names of these widgets (or gadgets) and the associated OptionMenu areas:</p>
<dl> 
<dt>Option Menu Label Gadget</dt> 
<dd><b>OptionLabel</b></dd> 
<dt>Option Menu Cascade Button</dt> 
<dd><b>OptionButton</b></dd>
</dl>
<p>For more information on variable-length argument lists, see the X Toolkit Intrinsics documentation.</p>
<p>A number of resources exist specifically for use with this and other simple menu creation routines. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateoptionmenu/">XmCreateOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleoptionmenu/">XmCreateSimpleOptionMenu</a></b>(3), and <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>
