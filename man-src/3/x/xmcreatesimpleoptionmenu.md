---
title: "xmcreatesimpleoptionmenu(3)"
name: "xmcreatesimpleoptionmenu"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatesimpleoptionmenu/"
description: "XmCreateSimpleOptionMenu – A RowColumn widget convenience creation function \"XmCreateSimpleOptionMenu\" \"creation functions\" \"XmCreateSimpleOptionMenu\""
---

<p><b>XmCreateSimpleOptionMenu</b> – A RowColumn widget convenience creation function &quot;XmCreateSimpleOptionMenu&quot; &quot;creation functions&quot; &quot;XmCreateSimpleOptionMenu&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateSimpleOptionMenu(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateSimpleOptionMenu</b> creates an instance of a RowColumn widget of type <b>XmMENU_OPTION</b> and returns the associated widget ID.</p>
<p>This routine creates an OptionMenu and its submenu containing PushButtonGadget or CascadeButtonGadget children. The name of each button is <b>button_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of buttons in the menu minus 1. The name of each separator is <b>separator_</b><i>n</i>, where <i>n</i> is an integer from 0 (zero) to the number of separators in the menu minus 1. Buttons and separators are named and created in the order they are specified in the RowColumn simple menu creation resources supplied in the argument list.</p>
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
<p>The user can specify resources in a resource file for the automatically created widgets and gadgets of an OptionMenu. These widgets (or gadgets) and the associated OptionMenu areas are</p>
<dl> 
<dt>Option Menu Label Gadget</dt> 
<dd><b>OptionLabel</b></dd> 
<dt>Option Menu Cascade Button</dt> 
<dd><b>OptionButton</b></dd>
</dl>
<p>A number of resources exist specifically for use with this and other simple menu creation routines. The only button types allowed in the <b>XmNbuttonType</b> resource are <b>XmPUSHBUTTON</b>, <b>XmCASCADEBUTTON</b>, <b>XmSEPARATOR</b>, and <b>XmDOUBLE_SEPARATOR</b>. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreateoptionmenu/">XmCreateOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreaterowcolumn/">XmCreateRowColumn</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleoptionmenu/">XmVaCreateSimpleOptionMenu</a></b>(3).</p>
