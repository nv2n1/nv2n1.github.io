---
title: "xmprimitive(3)"
name: "xmprimitive"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmprimitive/"
description: "XmPrimitive – The Primitive widget class \"XmPrimitive\" \"widget class\" \"Primitive\""
---

<p><b>XmPrimitive</b> – The Primitive widget class &quot;XmPrimitive&quot; &quot;widget class&quot; &quot;Primitive&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Primitive is a widget class used as a supporting superclass for other widget classes. It handles border drawing and highlighting, traversal activation and deactivation, and various callback lists needed by Primitive widgets. Primitive and all its subclasses hold the <b>XmQTcareParentVisual</b> trait.</p> <h3>Data Transfer Behavior</h3>
<p>Primitive has no widget class conversion or destination procedure. Subclasses and the <b>XmNconvertCallback</b> procedures are responsible for any conversion of selections. Subclasses and the subclass <b>XmNdestinationCallback</b> procedures are responsible for any data transfers to the widget.</p> <h3>Classes</h3>
<p>Primitive inherits behavior, resources, and traits from <b>Core</b>.</p>
<p>The class pointer is <b>xmPrimitiveWidgetClass</b>.</p>
<p>The class name is <b>XmPrimitive</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmPrimitive Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNconvertCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightOnEnter</td> <td style="border-right-style: solid;">XmCHighlightOnEnter</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightThickness</td> <td style="border-right-style: solid;">XmCHighlightThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmNONE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpopupHandlerCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtoolTipString</td> <td style="border-right-style: solid;">XmCToolTipString</td> <td style="border-right-style: solid;">XmString</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNbottomShadowColor</b></dt> 
<dd>Specifies the color to use to draw the bottom and right sides of the border shadow. This color is used if the <b>XmNtopShadowPixmap</b> resource is unspecified.</dd> 
<dt><b>XmNbottomShadowPixmap</b></dt> 
<dd>Specifies the pixmap to use to draw the bottom and right sides of the border shadow.</dd> 
<dt><b>XmNconvertCallback</b></dt> 
<dd>Specifies a list of callbacks called when the widget is asked to convert a selection. The type of the structure whose address is passed to these callbacks is <b>XmConvertCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNforeground</b></dt> 
<dd>Specifies the foreground drawing color used by Primitive widgets.</dd> 
<dt><b>XmNhelpCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when the help key is pressed. The reason sent by the callback is <b>XmCR_HELP</b>.</dd> 
<dt><b>XmNhighlightColor</b></dt> 
<dd>Specifies the color of the highlighting rectangle. This color is used if the highlight pixmap resource is <b>XmUNSPECIFIED_PIXMAP</b>.</dd> 
<dt><b>XmNhighlightOnEnter</b></dt> 
<dd>Specifies if the highlighting rectangle is drawn when the cursor moves into the widget. If the shell's focus policy is <b>XmEXPLICIT</b>, this resource is ignored, and the widget is highlighted when it has the focus. If the shell's focus policy is <b>XmPOINTER</b> and if this resource is True, the highlighting rectangle is drawn when the cursor moves into the widget. If the shell's focus policy is <b>XmPOINTER</b> and if this resource is False, the highlighting rectangle is not drawn when the the cursor moves into the widget. The default is False.</dd> 
<dt><b>XmNhighlightPixmap</b></dt> 
<dd>Specifies the pixmap used to draw the highlighting rectangle.</dd> 
<dt><b>XmNhighlightThickness</b></dt> 
<dd>Specifies the thickness of the highlighting rectangle.</dd> 
<dt><b>XmNlayoutDirection</b></dt> 
<dd>Specifies the direction in which components of the primitive (including strings) are laid out. The values are of type <b>XmDirection</b>. If the widget's parent is a primitive or shell, the value is inherited from the widget's parent. Otherwise, it is inherited from the closest ancestor vendor or menu shell. Refer to the <b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3) reference page for the possible direction values.</dd> 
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
<dt><b>XmNpopupHandlerCallback</b></dt> 
<dd>Allows the application to control which popup menu will be automatically posted. The reason can either be <b>XmCR_POST</b> or <b>XmCR_REPOST:</b></dd>
</dl> <dl> 
<dt><b>XmCR_POST</b></dt> 
<dd>Indicates that this is a regular posting request.</dd> 
<dt><b>XmCR_REPOST</b></dt> 
<dd>Indicates that the menu was just unposted and that this callback was invoked on a replay.</dd>
</dl> <dl> 
 
<dd>This callback uses the <b>XmPopupHandlerCallbackStruct</b> structure to pass information.</dd> 
<dt><b>XmNshadowThickness</b></dt> 
<dd>Specifies the size of the drawn border shadow.</dd> 
<dt><b>XmNtoolTipString</b></dt> 
<dd>The XmString to display as the toolTip. If this resource is NULL, no tip will be displayed. ToolTips are described in <a href="/docs/linux/man/3-vendorshell/">VendorShell</a>(3)  </dd> 
<dt><b>XmNtopShadowColor</b></dt> 
<dd>Specifies the color to use to draw the top and left sides of the border shadow. This color is used if the <b>XmNtopShadowPixmap</b> resource is unspecified. If a default top shadow pixmap exists, it will need to be removed for the <b>XmNtopShadowColor</b> to take effect.</dd> 
<dt><b>XmNtopShadowPixmap</b></dt> 
<dd>Specifies the pixmap to use to draw the top and left sides of the border shadow. A Primitive top shadow pixmap is created in two situations. In either of these situations, a default 50-foreground top shadow pixmap is created.</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>If the Primitive top shadow color is the same as the Core background pixel color.</dd> 
<dt> •</dt> 
<dd>If the depth of the screen is only one.</dd>
</dl> <dl> 
 
<dd>For example, if a widget with the same top shadow and background color is created, a default shadow pixmap is generated. Such a pixmap needs to be removed for the <b>XmNtopShadowColor</b> resource to take effect.</dd> 
<dt><b>XmNtraversalOn</b></dt> 
<dd>Specifies if traversal is activated for this widget. In CascadeButton and CascadeButtonGadget, this resource is forced to True unless the parent is an OptionMenu.</dd> 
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
<dd>All values provided to the widget are treated as 1/100 of a point. A point is a unit used in text processing applications and is defined as 1/72 of an inch.</dd> 
<dt><b>XmFONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as normal font units. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd> 
<dt><b>Xm100TH_FONT_UNITS</b></dt> 
<dd>All values provided to the widget are treated as 1/100 of a font unit. A font unit has horizontal and vertical components. These are the values of the <b>XmScreen</b> resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd>
</dl> <dl> 
<dt><b>XmNuserData</b></dt> 
<dd>Allows the application to attach any necessary specific data to the widget. It is an internally unused resource.  </dd>
</dl> <h3>Dynamic Color Defaults</h3>
<p>The foreground, background, top shadow, bottom shadow, and highlight color resources are dynamically defaulted. If no color data is specified, the colors are automatically generated. On a single-plane system, a black and white color scheme is generated. Otherwise, four colors are generated, which display the correct shading for the 3-D visuals. If the background is the only color specified for a widget, the top shadow and bottom shadow colors are generated to give the 3-D appearance. Foreground and highlight colors are generated to provide sufficient contrast with the background color.</p>
<p>Colors are generated only at creation. Resetting the background through <b>XtSetValues</b> does not regenerate the other colors. <b>XmChangeColor</b> can be used to recalculate all associated colors based on a new background color.</p> <h3>Inherited Resources</h3>
<p>Primitive inherits behavior and resources from the superclass described in the following table. For a complete description of each resource, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen *</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to each callback for <b>XmNhelpCallback</b>:</p>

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
</dl>
<p>A pointer to the following callback structure is passed to the <b>XmNconvertCallback</b> procedures:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Atom <i>selection</i>;
        Atom <i>target</i>;
        XtPointer <i>source_data</i>;
        XtPointer location_data;
        int <i>flags</i>;
        XtPointer <i>parm</i>;
        int <i>parm_format</i>;
        unsigned long <i>parm_length</i>;
        Atom <i>parm_type</i>;
        int <i>status</i>;
        XtPointer <i>value</i>;
        Atom <i>type</i>;
        int <i>format</i>;
        unsigned long <i>length</i>;
} XmConvertCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>selection</i></dt> 
<dd>Indicates the selection for which conversion is being requested. Possible values are <b>CLIPBOARD</b>, <b>PRIMARY</b>, <b>SECONDARY</b>, and <b>_MOTIF_DROP</b>.</dd> 
<dt><i>target</i></dt> 
<dd>Indicates the conversion target.</dd> 
<dt><i>source_data</i></dt> 
<dd>Contains information about the selection source. When the selection is <b>_MOTIF_DROP</b>, <i>source_data</i> is the DragContext. Otherwise, it is NULL.</dd> 
<dt><b>location_data</b></dt> 
<dd>Contains information about the location of data to be converted. If the value is NULL, the data to be transferred consists of the widget's current selection. Otherwise, the type and interpretation of the value are specific to the widget class.</dd> 
<dt><i>flags</i></dt> 
<dd>Indicates the status of the conversion. Following are the possible values:</dd>
</dl> <dl> 
<dt><b>XmCONVERTING_NONE</b></dt> 
<dd>This flag is currently unused.</dd> 
<dt><b>XmCONVERTING_PARTIAL</b></dt> 
<dd>The target widget was able to be converted, but some data was lost.</dd> 
<dt><b>XmCONVERTING_SAME</b></dt> 
<dd>The conversion target is the source of the data to be transferred.</dd> 
<dt><b>XmCONVERTING_TRANSACT</b></dt> 
<dd>This flag is currently unused.</dd>
</dl> <dl> 
<dt><i>parm</i></dt> 
<dd>Contains parameter data for this target. If no parameter data exists, the value is NULL.</dd> 
 
<dd>When <i>selection</i> is <b>CLIPBOARD</b> and <i>target</i> is <b>_MOTIF_CLIPBOARD_TARGETS</b> or <b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b>, the value is the requested operation (<b>XmCOPY</b>, <b>XmMOVE</b>, or <b>XmLINK</b>).</dd> 
<dt><i>parm_format</i></dt> 
<dd>Specifies whether the data in <i>parm</i> should be viewed as a list of <i>char</i>, <i>short</i>, or <i>long</i> quantities. Possible values are 0 (when <i>parm</i> is NULL), 8 (when the data in <i>parm</i> should be viewed as a list of <i>char</i>s), 16 (when the data in <i>parm</i> should be viewed as a list of <i>short</i>s), or 32 (when the data in <i>parm</i> should be viewed as a list of <i>long</i>s). Note that <i>parm_format</i> symbolizes a data type, not the number of bits in each list element. For example, on some machines, a <i>parm_format</i> of 32 means that the data in <i>parm</i> should be viewed as a list of 64-bit quantities, not 32-bit quantities.</dd> 
<dt><i>parm_length</i></dt> 
<dd>Specifies the number of elements of data in <i>parm</i>, where each element has the size specified by <i>parm_format</i>. When <i>parm</i> is NULL, the value is 0.</dd> 
<dt><i>parm_type</i></dt> 
<dd>Specifies the parameter type of <i>parm</i>.</dd> 
<dt><i>status</i></dt> 
<dd>An IN/OUT member that specifies the status of the conversion. The initial value is <b>XmCONVERT_DEFAULT</b>. The callback procedure can set this member to one of the following values:</dd>
</dl> <dl> 
<dt><b>XmCONVERT_DEFAULT</b></dt> 
<dd>This value means that the widget class conversion procedure, if any, is called after the callback procedures return. If the widget class conversion procedure produces any data, it overwrites the data provided by the callback procedures in the <i>value</i> member.</dd> 
<dt><b>XmCONVERT_MERGE</b></dt> 
<dd>This value means that the widget class conversion procedure, if any, is called after the callback procedures return. If the widget class conversion procedure produces any data, it appends its data to the data provided by the callback procedures in the <i>value</i> member. This value is intended for use with targets that result in lists of data, such as <b>TARGETS</b>.</dd> 
<dt><b>XmCONVERT_DONE</b></dt> 
<dd>This value means that the callback procedure has successfully finished the conversion. The widget class conversion procedure, if any, is not called after the callback procedures return.</dd> 
<dt><b>XmCONVERT_REFUSE</b></dt> 
<dd>This value means that the callback procedure has terminated the conversion process without completing the requested conversion. The widget class conversion procedure, if any, is not called after the callback procedures return.</dd>
</dl> <dl> 
<dt><i>value</i></dt> 
<dd>An IN/OUT parameter that contains any data that the callback procedure produces as a result of the conversion. The initial value is NULL. If the callback procedure sets this member, it must ensure that the <i>type</i>, <i>format</i>, and <i>length</i> members correspond to the data in <i>value</i>. The callback procedure is responsible for allocating memory when it sets this member. The toolkit frees this memory when it is no longer needed.</dd> 
<dt><i>type</i></dt> 
<dd>An IN/OUT parameter that indicates the type of the data in the <i>value</i> member. The initial value is <b>INTEGER</b>.</dd> 
<dt><i>format</i></dt> 
<dd>An IN/OUT parameter that specifies whether the data in <i>value</i> should be viewed as a list of <i>char</i>, <i>short</i>, or <i>long</i> quantities. The initial value is 8. The callback procedure can set this member to 8 (for a list of <i>char</i>), 16 (for a list of <i>short</i>), or 32 (for a list of <i>long</i>).</dd> 
<dt><i>length</i></dt> 
<dd>An IN/OUT member that specifies the number of elements of data in <i>value</i>, where each element has the size symbolized by <i>format</i>. The initial value is 0.</dd>
</dl>
<p>A pointer to the following structure is passed to each callback for <b>XmNpopupHandlerCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
        Widget <i>menuToPost</i>;
        Boolean <i>postIt</i>;
        Widget <i>target</i>;
} XmPopupHandlerCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the handler.</dd> 
<dt><i>menuToPost</i></dt> 
<dd>Specifies the popup menu that the menu system believes should be posted. The application may modify this field.</dd> 
<dt><i>postIt</i></dt> 
<dd>Indicates whether the posting process should continue. The application may modify this field.</dd> 
<dt><i>target</i></dt> 
<dd>Specifies the most specific widget or gadget that the menu system found from the event that matches the event.</dd>
</dl> <h3>Translations</h3>
<p>The <b>XmPrimitive</b> translations are listed below.</p>
<p>Note that for buttons in menus, altering translations in <b>#override</b> or <b>#augment</b> mode is undefined.</p>
<p>The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfActivate&gt;</b>:</dt> 
<dd>PrimitiveParentActivate()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCancel&gt;</b>:</dt> 
<dd>PrimitiveParentCancel()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>PrimitiveTraverseHome()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>PrimitiveTraverseUp()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>PrimitiveTraverseDown()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>PrimitiveTraverseLeft()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>PrimitiveTraverseRight()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>PrimitiveParentActivate()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>PrimitivePrevTabGroup()</dd> 
<dt><b>∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>PrimitiveNextTabGroup()</dd> 
<dt><b>&lt;Key&gt;</b><b>&lt;osfHelp&gt;</b>:</dt> 
<dd>PrimitiveHelp()</dd>
</dl> <h3>Action Routines</h3>
<p>The <b>XmPrimitive</b> action routines are</p>
<dl> 
<dt>PrimitiveHelp():</dt> 
<dd>Calls the callbacks for <b>XmNhelpCallback</b> if any exist. If there are no help callbacks for this widget, this action calls the help callbacks for the nearest ancestor that has them.</dd> 
<dt>PrimitiveNextTabGroup():</dt> 
<dd>This action depends on the value of the Display resource <b>XmNenableButtonTab</b>. When <b>XmNenableButtonTab</b> is False (default), this action traverses to the first item in the next tab group. If the current tab group is the last entry in the tab group list, it wraps to the beginning of the tab group list.</dd> 
 
<dd>When <b>XmNenableButtonTab</b> is True, this action moves to the next item within the current tab group, unless it is the last item in the tab group. When the item is the last in the group, the action traverses to the first item in the next tab group. The <b>XmNenableButtonTab</b> behavior applies only to PushButton, ArrowButton, and DrawnArrow.</dd> 
<dt>PrimitiveParentActivate():</dt> 
<dd>If the parent is a manager, passes the <b>KActivate</b> event received by the widget to the parent.</dd> 
<dt>PrimitiveParentCancel():</dt> 
<dd>If the parent is a manager, passes the <b>KCancel</b> event received by the widget to the parent.</dd> 
<dt>PrimitivePrevTabGroup():</dt> 
<dd>This action depends on the value of the Display resource <b>XmNenableButtonTab</b>. When <b>XmNenableButtonTab</b> is False (default), this action traverses to the first item in the previous tab group. If the beginning of the tab group list is reached, it wraps to the end of the tab group list.</dd> 
 
<dd>When <b>XmNenableButtonTab</b> is True, this action moves to the previous item within the current tab group unless it is the first item in the tab group. When the item is the first in the group, the action traverses to the first item in the previous tab group. The <b>XmNenableButtonTab</b> behavior applies only PushButton, ArrowButton, and DrawnButton.</dd> 
<dt>PrimitiveTraverseDown():</dt> 
<dd>Traverses to the next item below the current widget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>PrimitiveTraverseHome():</dt> 
<dd>Traverses to the first widget or gadget in the current tab group.</dd> 
<dt>PrimitiveTraverseLeft():</dt> 
<dd>Traverses to the next item to the left of the current widget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>PrimitiveTraverseNext():</dt> 
<dd>Traverses to the next item in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>PrimitiveTraversePrev():</dt> 
<dd>Traverses to the previous item in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>PrimitiveTraverseRight():</dt> 
<dd>Traverses to the next item to the right of the current gadget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>PrimitiveTraverseUp():</dt> 
<dd>Traverses to the next item above the current gadget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd>
</dl> <h3>Additional Behavior</h3>
<p>This widget has the following additional behavior:</p>
<dl> 
<dt><b>&lt;FocusIn&gt;</b>:</dt> 
<dd>If the shell's keyboard focus policy is <b>XmEXPLICIT</b>, highlights the widget and gives it the focus</dd> 
<dt><b>&lt;FocusOut&gt;</b>:</dt> 
<dd>If the shell's keyboard focus policy is <b>XmEXPLICIT</b>, unhighlights the widget and removes the focus</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmchangecolor/">XmChangeColor</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
