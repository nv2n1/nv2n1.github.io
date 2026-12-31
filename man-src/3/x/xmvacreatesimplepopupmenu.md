---
title: "xmvacreatesimplepopupmenu(3)"
name: "xmvacreatesimplepopupmenu"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmvacreatesimplepopupmenu/"
description: "XmVaCreateSimplePopupMenu – A RowColumn widget convenience creation function \"XmVaCreateSimplePopup\\%Menu\" \"creation functions\" \"XmVaCreateSimplePopup\\%Menu\""
---

<p><b>XmVaCreateSimplePopupMenu</b> – A RowColumn widget convenience creation function &quot;XmVaCreateSimplePopup\%Menu&quot; &quot;creation functions&quot; &quot;XmVaCreateSimplePopup\%Menu&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmVaCreateSimplePopupMenu(
Widget parent,
String name,
XtCallbackProc callback);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmVaCreateSimplePopupMenu</b> creates an instance of a RowColumn widget of type <b>XmMENU_POPUP</b> and returns the associated widget ID. This routine uses the ANSI C variable-length argument list (<i>varargs</i>) calling convention.</p>
<p>This routine creates a Popup menu pane and its button children. The name of each button is <b>button_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of buttons in the menu minus 1. The name of each separator is <b>separator_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of separators in the menu minus 1. The name of each title is <b>label_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of titles in the menu minus 1. Buttons, separators, and titles are named and created in the order in which they are specified in the variable portion of the argument list.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the widget ID of the parent of the MenuShell</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies a callback procedure to be called when a button is activated or when its value changes. This callback function is added to each button after creation. For a CascadeButtonGadget or a PushButtonGadget, the callback is added as the button's <b>XmNactivateCallback</b>, and it is called when the button is activated. For a ToggleButtonGadget, the callback is added as the button's <b>XmNvalueChangedCallback</b>, and it is called when the button's value changes. The button number is returned in the <i>client_data</i> field.</dd>
</dl>
<p>The variable portion of the argument list consists of groups of arguments. The first argument in each group is a constant or a string and determines which arguments follow in that group. The last argument in the list must be NULL. The following list describes the possible first arguments in each group of <i>varargs</i>.</p>
<dl> 
<dt><b>XmVaCASCADEBUTTON</b></dt> 
<dd>This is followed by two additional arguments. The set specifies one button in the PopupMenu and some of its resource values. The button created is a CascadeButtonGadget. Following are the additional two arguments, in order:</dd>
</dl> <dl> 
<dt><i>label</i></dt> 
<dd>The label string, of type <b>XmString</b></dd> 
<dt><i>mnemonic</i></dt> 
<dd>The mnemonic, of type <b>KeySym</b></dd>
</dl> <dl> 
<dt><b>XmVaPUSHBUTTON</b></dt> 
<dd>This is followed by four additional arguments. The set specifies one button in the PopupMenu and some of its resource values. The button created is a PushButtonGadget. Following are the additional four arguments, in order:</dd>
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
<dt><b>XmVaRADIOBUTTON</b></dt> 
<dd>This is followed by four additional arguments. The set specifies one button in the PopupMenu and some of its resource values. The button created is a ToggleButtonGadget. Following are the additional four arguments, in order:</dd>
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
<dt><b>XmVaCHECKBUTTON</b></dt> 
<dd>This is followed by four additional arguments. The set specifies one button in the PopupMenu and some of its resource values. The button created is a ToggleButtonGadget. Following are the additional four arguments, in order:</dd>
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
<dt><b>XmVaTITLE</b></dt> 
<dd>This is followed by one additional argument. The pair specifies a title LabelGadget in the PopupMenu. Following is the additional argument:</dd>
</dl> <dl> 
<dt><i>title</i></dt> 
<dd>The title string, of type <b>XmString</b></dd>
</dl> <dl> 
<dt><b>XmVaSEPARATOR</b></dt> 
<dd>This is followed by no additional arguments. It specifies one separator in the PopupMenu.</dd> 
<dt><b>XmVaDOUBLE_SEPARATOR</b></dt> 
<dd>This is followed by no additional arguments. It specifies one separator in the PopupMenu. The separator type is <b>XmDOUBLE_LINE</b>.</dd> 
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
<dd>This is followed by one additional argument of type <b>XtVarArgsList</b>. This argument is a nested list of <i>varargs</i> returned by <b>XtVaCreateArgsList</b>.</dd>
</dl>
<p>For more information on variable-length argument lists, see the X Toolkit Intrinsics documentation.</p>
<p>A number of resources exist specifically for use with this and other simple menu creation routines. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreatepopupmenu/">XmCreatePopupMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplepopupmenu/">XmCreateSimplePopupMenu</a></b>(3), and <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>
