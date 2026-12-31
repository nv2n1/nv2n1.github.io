---
title: "xmcreateoptionmenu(3)"
name: "xmcreateoptionmenu"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreateoptionmenu/"
description: "XmCreateOptionMenu – A RowColumn widget convenience creation function \"XmCreateOptionMenu\" \"creation functions\" \"XmCreateOptionMenu\""
---

<p><b>XmCreateOptionMenu</b> – A RowColumn widget convenience creation function &quot;XmCreateOptionMenu&quot; &quot;creation functions&quot; &quot;XmCreateOptionMenu&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateOptionMenu(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateOptionMenu</b> creates an instance of a RowColumn widget of type <b>XmMENU_OPTION</b> and returns the associated widget ID.</p>
<p>It is provided as a convenience function for creating a RowColumn widget configured to operate as an OptionMenu and is not implemented as a separate widget class.</p>
<p>The OptionMenu widget is a specialized RowColumn manager composed of a label, a selection area, and a single Pulldown menu pane. When an application creates an OptionMenu widget, it supplies the label string and the Pulldown menu pane. In order for the operation to be successful, there must be a valid <b>XmNsubMenuId</b> resource set when this function is called. The LabelGadget and the selection area (a CascadeButtonGadget) are created by the OptionMenu.</p>
<p>The OptionMenu's Pulldown menu pane must not contain any ToggleButtons or ToggleButtonGadgets. The results of including CascadeButtons or CascadeButtonGadgets in the OptionMenu's Pulldown menu pane are undefined.</p>
<p>An OptionMenu is laid out with the label displayed on one side of the widget and the selection area on the other side when <b>XmNorientation</b> is <b>XmHORIZONTAL</b>. The layout of the label with respect to the selection area depends on the <b>XmNlayoutDirection</b> resource in the horizontal orientation. If the value is <b>XmVERTICAL</b>, the label is above the selection area. The selection area has a dual purpose; it displays the label of the last item selected from the associated Pulldown menu pane, and it provides the means for posting the Pulldown menu pane.</p>
<p>The OptionMenu typically does not display any 3-D visuals around itself or the internal LabelGadget. By default, the internal CascadeButtonGadget has a visible 3-D shadow. The application may change this by getting the CascadeButtonGadget ID using <b>XmOptionButtonGadget</b>, and then calling <b>XtSetValues</b> using the standard visual-related resources.</p>
<p>The Pulldown menu pane is posted when the mouse pointer is moved over the selection area and a mouse button that is defined by OptionMenu's RowColumn parent is pressed. The Pulldown menu pane is posted and positioned so that the last selected item is directly over the selection area. The mouse is then used to arm the desired menu item. When the mouse button is released, the armed menu item is selected and the label within the selection area is changed to match that of the selected item. By default, <b>BSelect</b> is used to interact with an OptionMenu. The default can be changed with the RowColumn resource <b>XmNmenuPost</b>.</p>
<p>The OptionMenu also operates with the keyboard interface mechanism. If the application has established a mnemonic with the OptionMenu, pressing <b>&lt;Alt&gt;</b> with the mnemonic causes the Pulldown menu pane to be posted with traversal enabled. The standard traversal keys can then be used to move within the menu pane. Pressing <b>&lt;Return&gt;</b> or typing a mnemonic or accelerator for one of the menu items selects that item.</p>
<p>An application may use the <b>XmNmenuHistory</b> resource to indicate which item in the Pulldown menu pane should be treated as the current choice and have its label displayed in the selection area. By default, the first selectable item in the Pulldown menu pane is used.</p>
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
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatepulldownmenu/">XmCreatePulldownMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimpleoptionmenu/">XmCreateSimpleOptionMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmlabelgadget/">XmLabelGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmoptionbuttongadget/">XmOptionButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmoptionlabelgadget/">XmOptionLabelGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimpleoptionmenu/">XmVaCreateSimpleOptionMenu</a></b>(3).</p>
