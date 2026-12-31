---
title: "xmgadget(3)"
name: "xmgadget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgadget/"
description: "XmGadget – The Gadget widget class \"XmGadget\" \"widget class\" \"Gadget\""
---

<p><b>XmGadget</b> – The Gadget widget class &quot;XmGadget&quot; &quot;widget class&quot; &quot;Gadget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Gadget is a widget class used as a supporting superclass for other gadget classes. It handles shadow-border drawing and highlighting, traversal activation and deactivation, and various callback lists needed by gadgets.</p>
<p>The color and pixmap resources defined by <b>XmManager</b> are directly used by gadgets. If <b>XtSetValues</b> is used to change one of the resources for a manager widget, all of the gadget children within the manager also change.</p> <h3>Classes</h3>
<p>Gadget inherits behavior and resources from <b>Object</b> and <b>RectObj</b>.</p>
<p>The class pointer is <b>xmGadgetClass</b>.</p>
<p>The class name is <b>XmGadget</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a .Xdefaults file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a .Xdefaults file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmGadget Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightOnEnter</td> <td style="border-right-style: solid;">XmCHighlightOnEnter</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightThickness</td> <td style="border-right-style: solid;">XmCHighlightThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmNCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmNONE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtoolTipString</td> <td style="border-right-style: solid;">XmCToolTipString</td> <td style="border-right-style: solid;">XmString</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNbackground</b></dt> 
<dd>Specifies the background color for the gadget.</dd> 
<dt><b>XmNbackgroundPixmap</b></dt> 
<dd>Specifies a pixmap for tiling the background. The first tile is placed at the upper left corner of the widget's window.</dd> 
<dt><b>XmNbottomShadowColor</b></dt> 
<dd>Contains the color to use to draw the bottom and right sides of the border shadow.</dd> 
<dt><b>XmNbottomShadowPixmap</b></dt> 
<dd>Specifies the pixmap to use to draw the bottom and right sides of the border shadow.</dd> 
<dt><b>XmNforeground</b></dt> 
<dd>Specifies the foreground drawing color used by Primitive widgets.</dd> 
<dt><b>XmNhelpCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when the help key sequence is pressed. The reason sent by the callback is <b>XmCR_HELP</b>.</dd> 
<dt><b>XmNhighlightColor</b></dt> 
<dd>Contains the color of the highlighting rectangle.</dd> 
<dt><b>XmNhighlightOnEnter</b></dt> 
<dd>Specifies if the highlighting rectangle is drawn when the cursor moves into the widget. If the shell's focus policy is <b>XmEXPLICIT</b>, this resource is ignored, and the widget is highlighted when it has the focus. If the shell's focus policy is <b>XmPOINTER</b> and if this resource is True, the highlighting rectangle is drawn when the the cursor moves into the widget. If the shell's focus policy is <b>XmPOINTER</b> and if this resource is False, the highlighting rectangle is not drawn when the the cursor moves into the widget. The default is False.</dd> 
<dt><b>XmNhighlightPixmap</b></dt> 
<dd>Specifies the pixmap used to draw the highlighting rectangle.</dd> 
<dt><b>XmNhighlightThickness</b></dt> 
<dd>Specifies the thickness of the highlighting rectangle.</dd> 
<dt><b>XmNlayoutDirection</b></dt> 
<dd>Specifies the direction in which components of the manager (including strings) are laid out. The values are of type <b>XmDirection</b>. If the widget's parent is a manager or shell, the value is inherited from the widget's parent. Otherwise, it is inherited from the closest ancestor vendor or menu shell.</dd> 
<dt><b>XmNnavigationType</b></dt> 
<dd>Determines whether the widget is a tab group.</dd>
</dl> <dl> 
<dt><b>XmNONE</b></dt> 
<dd>Indicates that the widget is not a tab group.</dd> 
<dt><b>XmTAB_GROUP</b></dt> 
<dd>Indicates that the widget is a tab group, unless the <b>XmNnavigationType</b> of another widget in the hierarchy is <b>XmEXCLUSIVE_TAB_GROUP</b>.</dd> 
<dt><b>XmSTICKY_TAB_GROUP</b></dt> 
<dd>Indicates that the widget is a tab group, even if the <b>XmNnavigationType</b> of another widget in the hierarchy is <b>XmEXCLUSIVE_TAB_GROUP</b>.</dd> 
<dt><b>XmEXCLUSIVE_TAB_GROUP</b></dt> 
<dd>Indicates that the widget is a tab group and that widgets in the hierarchy whose <b>XmNnavigationType</b> is <b>XmTAB_GROUP</b> are not tab groups.</dd> 
 
<dd>When a parent widget has an <b>XmNnavigationType</b> of <b>XmEXCLUSIVE_TAB_GROUP</b>, traversal of non-tab-group widgets within the group is based on the order of those widgets in their parent's <b>XmNchildren</b> list.</dd> 
 
<dd>When the <b>XmNnavigationType</b> of any widget in a hierarchy is <b>XmEXCLUSIVE_TAB_GROUP</b>, traversal of tab groups in the hierarchy proceeds to widgets in the order in which their <b>XmNnavigationType</b> resources were specified as <b>XmEXCLUSIVE_TAB_GROUP</b> or <b>XmSTICKY_TAB_GROUP</b>, whether by creating the widgets with that value, by calling <b>XtSetValues</b>, or by calling <b>XmAddTabGroup</b>.</dd>
</dl> <dl> 
<dt><b>XmNshadowThickness</b></dt> 
<dd>Specifies the size of the drawn border shadow.</dd> 
<dt><b>XmNtopShadowColor</b></dt> 
<dd>Contains the color to use to draw the top and left sides of the border shadow.</dd> 
<dt><b>XmNtopShadowPixmap</b></dt> 
<dd>Specifies the pixmap to use to draw the top and left sides of the border shadow.</dd> 
<dt><b>XmNtraversalOn</b></dt> 
<dd>Specifies traversal activation for this gadget.</dd> 
<dt><b>XmNunitType</b></dt> 
<dd>Provides the basic support for resolution independence. It defines the type of units a widget uses with sizing and positioning resources. If the widget's parent is a subclass of <b>XmManager</b> and if the <b>XmNunitType</b> resource is not explicitly set, it defaults to the unit type of the parent widget. If the widget's parent is not a subclass of <b>XmManager</b>, the resource has a default unit type of <b>XmPIXELS</b>.</dd> 
 
<dd>The unit type can also be specified in resource files, with the following format:</dd>
</dl>

<pre><i>&lt;floating value&gt;&lt;unit&gt;</i></pre>
<dl> 
 
<dd>where:</dd>
</dl> <dl> 
<dt><i>unit</i></dt> 
<dd>is &lt;&quot; &quot;, pixels, inches, centimeters, millimeters, points, font units&gt;</dd> 
<dt><i>pixels</i></dt> 
<dd>is &lt;<i>pix</i>, <i>pixel</i>, <i>pixels</i>&gt;</dd> 
<dt><i>inches</i></dt> 
<dd>is &lt;<i>in</i>, <i>inch</i>, <i>inches</i>&gt;</dd> 
<dt><i>centimeter</i></dt> 
<dd>is &lt;<i>cm</i>, <i>centimeter</i>, <i>centimeters</i>&gt;</dd> 
<dt><i>millimeters</i></dt> 
<dd>is &lt;<i>mm</i>, <i>millimeter</i>, <i>millimeters</i>&gt;</dd> 
<dt><b>points</b></dt> 
<dd>is &lt;<i>pt</i>, <i>point</i>, <i>points</i>&gt;</dd> 
<dt><b>font units</b></dt> 
<dd>is &lt;<i>fu</i>, <b>font_unit</b>, <b>font_units</b>&gt;</dd> 
<dt><i>float</i></dt> 
<dd>is {&quot;+&quot;|&quot;-&quot;}{{&lt;&quot;0&quot;-&quot;9&quot;&gt;*}.}&lt;&quot;0&quot;-&quot;9&quot;&gt;*</dd> 
 
<dd>Note that the type Dimension must always be positive.</dd>
<dd>For example,</dd></dl>

<pre>xmfonts*XmMainWindow.height: 10.4cm
*PostIn.width: 3inches</pre>
<dl> 
 
<dd><b>XmNunitType</b> can have the following values:</dd>
</dl> <dl> 
<dt><b>XmPIXELS</b></dt> 
<dd>All values provided to the widget are treated as normal pixel values.</dd> 
<dt><b>XmMILLIMETERS</b></dt> 
<dd>All values provided to the widget are treated as normal millimeter values.</dd> 
<dt><b>Xm100TH_MILLIMETERS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a millimeter.</dd> 
<dt><b>XmCENTIMETERS</b></dt> 
<dd>All values provided to the widget are treated as normal centimeter values.</dd> 
<dt><b>XmINCHES</b></dt> 
<dd>All values provided to the widget are treated as normal inch values.</dd> 
<dt><b>Xm1000TH_INCHES</b></dt> 
<dd>All values provided to the widget are treated as 1/1000 of an inch.</dd> 
<dt><b>XmPOINTS</b></dt> 
<dd>All values provided to the widget are treated as normal point values. A point is a unit used in text processing applications and is defined as 1/72 of an inch.</dd> 
<dt><b>Xm100TH_POINTS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a point. A point is a unit used in text processing applications and is defined as 1/72 inch.</dd> 
<dt><b>XmFONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as normal font units. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd> 
<dt><b>Xm100TH_FONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a font unit. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd>
</dl> <dl> 
<dt><b>XmNuserData</b></dt> 
<dd>Allows the application to attach any necessary specific data to the gadget. This is an internally unused resource.  </dd> 
<dt><b>XmNtoolTipString</b></dt> 
<dd>The XmString to display as the toolTip. If this resource is NULL, no tip will be displayed. ToolTips are described in <a href="/docs/linux/man/3-vendorshell/">VendorShell</a>(3)  </dd>
</dl> <h3>Inherited Resources</h3>
<p>Gadget inherits resources from the superclass described in the following table. For a complete description of each resource, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>RectObj Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>N/A</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Object Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to each callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
} XmAnyCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked. For this callback, <i>reason</i> is set to <b>XmCR_HELP</b>.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd>
</dl> <h3>Behavior</h3>
<p>Gadgets cannot have translations associated with them. Because of this, a Gadget's behavior is determined by the Manager widget into which the Gadget is placed. If focus is on a Gadget, events are passed to the Gadget by its Manager.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-object/">Object</a></b>(3), <b><a href="/docs/linux/man/3-rectobj/">RectObj</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
