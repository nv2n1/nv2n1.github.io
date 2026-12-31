---
title: "xmmanager(3)"
name: "xmmanager"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmanager/"
description: "XmManager – The Manager widget class \"XmManager\" \"widget class\" \"Manager\""
---

<p><b>XmManager</b> – The Manager widget class &quot;XmManager&quot; &quot;widget class&quot; &quot;Manager&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Manager is a widget class used as a supporting superclass for other widget classes. It supports the visual resources, graphics contexts, and traversal resources necessary for the graphics and traversal mechanisms.</p> <h3>Classes</h3>
<p>Manager inherits behavior and resources from <b>Core</b>, <b>Composite</b>, and <b>Constraint</b>.</p>
<p>The class pointer is <b>xmManagerWidgetClass</b>.</p>
<p>The class name is <b>XmManager</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmManager Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialFocus</td> <td style="border-right-style: solid;">XmCInitialFocus</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpopupHandlerCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNstringDirection</td> <td style="border-right-style: solid;">XmCStringDirection</td> <td style="border-right-style: solid;">XmStringDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNbottomShadowColor</b></dt> 
<dd>Specifies the color to use to draw the bottom and right sides of the border shadow. This color is used if the <b>XmNbottomShadowPixmap</b> resource is NULL.</dd> 
<dt><b>XmNbottomShadowPixmap</b></dt> 
<dd>Specifies the pixmap to use to draw the bottom and right sides of the border shadow.</dd> 
<dt><b>XmNforeground</b></dt> 
<dd>Specifies the foreground drawing color used by manager widgets.</dd> 
<dt><b>XmNhelpCallback</b></dt> 
<dd>Specifies the list of callbacks that are called when the help key sequence is pressed. The reason sent by this callback is <b>XmCR_HELP</b>.</dd> 
<dt><b>XmNhighlightColor</b></dt> 
<dd>Specifies the color of the highlighting rectangle. This color is used if the highlight pixmap resource is <b>XmUNSPECIFIED_PIXMAP</b>.</dd> 
<dt><b>XmNhighlightPixmap</b></dt> 
<dd>Specifies the pixmap used to draw the highlighting rectangle.</dd> 
<dt><b>XmNinitialFocus</b></dt> 
<dd>Specifies the ID of a widget descendant of the manager. The widget must meet these conditions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The widget must be either a tab group or a non-tab-group widget that can receive keyboard focus. For the definition of a tab group, see the description of the Manager, Primitive, and Gadget <b>XmNnavigationType</b> resources. In general a widget can receive keyboard focus when it is a primitive, a gadget, or a manager (such as a DrawingArea with no traversable children) that acts as a primitive.</dd> 
<dt> •</dt> 
<dd>The widget must not be a descendant of a tab group that is itself a descendant of the manager. That is, the widget cannot be contained within a tab group that is nested inside the manager.</dd> 
<dt> •</dt> 
<dd>The widget and its ancestors must have a value of True for their <b>XmNtraversalOn</b> resources.</dd>
<dd>If the widget does not meet these conditions, <b>XmNinitialFocus</b> is treated as if the value were NULL.</dd> 
 
<dd>This resource is meaningful only when the nearest shell ancestor's <b>XmNkeyboardFocusPolicy</b> is <b>XmEXPLICIT</b>. It is used to determine which widget receives focus in these situations:</dd></dl> <dl> 
<dt> •</dt> 
<dd>When the manager is the child of a shell and the shell hierarchy receives focus for the first time</dd> 
<dt> •</dt> 
<dd>When focus is inside the shell hierarchy, the manager is a composite tab group, and the user traverses to the manager via the keyboard</dd>
<dd>Focus is then determined as follows:</dd></dl> <dl> 
<dt> •</dt> 
<dd>If <b>XmNinitialFocus</b> is a traversable non-tab-group widget, that widget receives focus.</dd> 
<dt> •</dt> 
<dd>If <b>XmNinitialFocus</b> is a traversable tab group, that tab group receives focus. If that tab group is a composite with descendant tab groups or traversable non-tab-group widgets, these procedures are used recursively to assign focus to a descendant of that tab group.</dd> 
<dt> •</dt> 
<dd>If <b>XmNinitialFocus</b> is NULL, the first traversable non-tab-group widget that is not contained within a nested tab group receives focus.</dd> 
<dt> •</dt> 
<dd>If <b>XmNinitialFocus</b> is NULL and no traversable non-tab-group widget exists, the first traversable tab group that is not contained within a nested tab group receives focus. If that tab group is a composite with descendant tab groups or traversable non-tab-group widgets, these procedures are used recursively to assign focus to a descendant of that tab group.</dd>
</dl> <dl> 
 
<dd>If a shell hierarchy regains focus after losing it, focus returns to the widget that had the focus at the time it left the hierarchy.</dd> 
 
<dd>The use of <b>XmNinitialFocus</b> is undefined if the manager is a MenuBar, PulldownMenu, PopupMenu, or OptionMenu.</dd> 
<dt><b>XmNlayoutDirection</b></dt> 
<dd>Specifies the direction in which components of the manager (including strings) are laid out. The values are of type <b>XmDirection</b>. If the widget's parent is a manager or shell, the value is inherited from the widget's parent. Otherwise, it is inherited from the closest ancestor vendor or menu shell. Refer to the <b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3) reference page for the possible direction values.</dd> 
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
<dd>Specifies the thickness of the drawn border shadow. <b>XmBulletinBoard</b> and its descendants set this value dynamically. If the widget is a top-level window, this value is set to 1. If it is not a top-level window, this value is set to 0 (zero).</dd> 
<dt><b>XmNstringDirection</b></dt> 
<dd>Is a synthetic resource for setting <b>XmNlayoutDirection</b>. The values for this resource are <b>XmSTRING_DIRECTION_L_TO_R</b> and <b>XmSTRING_DIRECTION_R_TO_L</b>. Refer to the <b>XmNlayoutDirection</b> resource description. The <b>XmNstringDirection</b> resource is obsoleted by <b>XmNlayoutDirection</b>, but is kept here for backward compatibility.</dd> 
<dt><b>XmNtopShadowColor</b></dt> 
<dd>Specifies the color to use to draw the top and left sides of the border shadow. This color is used if the <b>XmNtopShadowPixmap</b> resource is NULL.</dd> 
<dt><b>XmNtopShadowPixmap</b></dt> 
<dd>Specifies the pixmap to use to draw the top and left sides of the border shadow.</dd> 
<dt><b>XmNtraversalOn</b></dt> 
<dd>Specifies whether traversal is activated for this widget.</dd> 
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
<dd>All values provided to the widget are treated as 1/100 of a font unit. A font unit has horizontal and vertical components. These are the values of the XmScreen resources <b>XmNhorizontalFontUnit</b> and <b>XmNverticalFontUnit</b>.</dd>
</dl> <dl> 
<dt><b>XmNuserData</b></dt> 
<dd>Allows the application to attach any necessary specific data to the widget. This is an internally unused resource.</dd>
</dl> <h3>Dynamic Color Defaults</h3>
<p>The foreground, background, top shadow, bottom shadow, and highlight color resources are dynamically defaulted. If no color data is specified, the colors are automatically generated. On a single-plane system, a black and white color scheme is generated. Otherwise, four colors are generated, which display the correct shading for the 3-D visuals. If the background is the only color specified for a widget, the top shadow and bottom shadow colors are generated to give the 3-D appearance. Foreground and highlight colors are generated to provide sufficient contrast with the background color.</p>
<p>Colors are generated only at creation. Resetting the background through <b>XtSetValues</b> does not regenerate the other colors. <b>XmChangeColor</b> can be used to recalculate all associated colors based on a new background color.</p> <h3>Inherited Resources</h3>
<p>Manager inherits resources from the superclasses described in the following tables. For a complete description of each resource, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Composite Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNchildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">WidgetList</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinsertPosition</td> <td style="border-right-style: solid;">XmCInsertPosition</td> <td style="border-right-style: solid;">XtOrderProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumChildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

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
<p>The following set of translations are used by Manager widgets that have Gadget children. Because Gadgets cannot have translations associated with them, it is the responsibility of the Manager widget to intercept the events of interest and pass them to any Gadget child with focus. These events are ignored if no Gadget child has the focus.</p>
<p>The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>&lt;BtnMotion&gt;</b>:</dt> 
<dd>ManagerGadgetButtonMotion()</dd> 
<dt><b>c&lt;Btn1Down&gt;</b>:</dt> 
<dd>ManagerGadgetTraverseCurrent()</dd> 
<dt><b>∼c</b><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ManagerGadgetArm()</dd> 
<dt><b>∼c</b><b>&lt;Btn1Down&gt;</b><b>,∼c</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ManagerGadgetActivate()</dd> 
<dt><b>∼c</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ManagerGadgetActivate()</dd> 
<dt><b>∼c</b><b>&lt;Btn1Down&gt;</b><b>(2+)</b>:</dt> 
<dd>ManagerGadgetMultiArm()</dd> 
<dt><b>∼c</b><b>&lt;Btn1Up&gt;</b><b>(2+)</b>:</dt> 
<dd>ManagerGadgetMultiActivate()</dd> 
<dt><b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>ManagerGadgetDrag()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfActivate&gt;</b>:</dt> 
<dd>ManagerParentActivate()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCancel&gt;</b>:</dt> 
<dd>ManagerParentCancel()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>ManagerGadgetSelect()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfHelp&gt;</b>:</dt> 
<dd>ManagerGadgetHelp()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>ManagerParentActivate()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>ManagerGadgetSelect()</dd> 
<dt><b>&lt;Key&gt;</b>:</dt> 
<dd>ManagerGadgetKeyInput()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>ManagerGadgetTraverseHome()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>ManagerGadgetTraverseUp()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>ManagerGadgetTraverseDown()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>ManagerGadgetTraverseLeft()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>ManagerGadgetTraverseRight()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>ManagerGadgetPrevTabGroup()</dd> 
<dt><b>∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>ManagerGadgetNextTabGroup()</dd>
</dl> <h3>Action Routines</h3>
<p>The <b>XmManager</b> action routines are</p>
<dl> 
<dt>GadgetTakeFocus():</dt> 
<dd>Causes the current gadget to take keyboard focus when <b>Ctrl&lt;Btn1Down&gt;</b> is pressed.</dd> 
<dt>ManagerGadgetActivate():</dt> 
<dd>Causes the current gadget to be activated.</dd> 
<dt>ManagerGadgetArm():</dt> 
<dd>Causes the current gadget to be armed.</dd> 
<dt>ManagerGadgetButtonMotion():</dt> 
<dd>Causes the current gadget to process a mouse motion event.</dd> 
<dt>ManagerGadgetDrag():</dt> 
<dd>Causes the current gadget to begin a drag operation. This action is undefined for gadgets used in a menu system.</dd> 
<dt>ManagerGadgetHelp():</dt> 
<dd>Calls the callbacks for the current gadget's <b>XmNhelpCallback</b> if any exist. If there are no help callbacks for this widget, this action calls the help callbacks for the nearest ancestor that has them.</dd> 
<dt>ManagerGadgetKeyInput():</dt> 
<dd>Causes the current gadget to process a keyboard event.</dd> 
<dt>ManagerGadgetMultiActivate():</dt> 
<dd>Causes the current gadget to process a multiple mouse click.</dd> 
<dt>ManagerGadgetMultiArm():</dt> 
<dd>Causes the current gadget to process a multiple mouse button press.</dd> 
<dt>ManagerGadgetNextTabGroup():</dt> 
<dd>This action depends on the value of the Display resource <b>XmNenableButtonTab</b>. When <b>XmNenableButtonTab</b> is False (default), this action traverses to the first item in the next tab group. If the current tab group is the last entry in the tab group list, it wraps to the beginning of the tab group list.</dd> 
 
<dd>When <b>XmNenableButtonTab</b> is True, this action moves to the next item within the current tab group, unless it is the last item in the tab group. When the item is the last in the group, the action traverses to the first item in the next tab group. The <b>XmNenableButtonTab</b> behavior applies only to PushButton, ArrowButton, and DrawnArrow.</dd> 
<dt>ManagerGadgetPrevTabGroup():</dt> 
<dd>This action depends on the value of the Display resource <b>XmNenableButtonTab</b>. When <b>XmNenableButtonTab</b> is False (default), this action traverses to the first item in the previous tab group. If the beginning of the tab group list is reached, it wraps to the end of the tab group list.</dd> 
 
<dd>When <b>XmNenableButtonTab</b> is True, this action moves to the previous item within the current tab group unless it is the first item in the tab group. When the item is the first in the group, the action traverses to the first item in the previous tab group. The <b>XmNenableButtonTab</b> behavior applies only PushButton, ArrowButton, and DrawnButton.</dd> 
<dt>ManagerGadgetSelect():</dt> 
<dd>Causes the current gadget to be armed and activated.</dd> 
<dt><b>ManagerGadgetTraverseCurrent</b></dt> 
<dd>Causes the current gadget to take keyboard focus when <b>Ctrl&lt;Btn1Down&gt;</b> is pressed. Gadget is not activated.</dd> 
<dt>ManagerGadgetTraverseDown():</dt> 
<dd>Traverses to the next item below the current gadget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>ManagerGadgetTraverseHome():</dt> 
<dd>Traverses to the first widget or gadget in the current tab group.</dd> 
<dt>ManagerGadgetTraverseLeft():</dt> 
<dd>Traverses to the next item to the left of the current gadget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>ManagerGadgetTraverseNext():</dt> 
<dd>Traverses to the next item in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>ManagerGadgetTraversePrev():</dt> 
<dd>Traverses to the previous item in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>ManagerGadgetTraverseRight()</dt> 
<dd>Traverses to the next item to the right of the current gadget in the current tab, wrapping if necessary. widget tab group. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>ManagerGadgetTraverseUp():</dt> 
<dd>Traverses to the next item above the current gadget in the current tab group, wrapping if necessary. The wrapping direction depends on the layout direction of the widget tab group.</dd> 
<dt>ManagerParentActivate():</dt> 
<dd>If the parent is a manager, passes the <b>&lt;osfActivate&gt;</b> event received by the current widget/gadget to its parent.</dd> 
<dt>ManagerParentCancel():</dt> 
<dd>If the parent is a manager, passes the <b>&lt;osfCancel&gt;</b> event received by the current widget/gadget to its parent.</dd>
</dl> <h3>Additional Behavior</h3>
<p>This widget has the additional behavior described below:</p>
<dl> 
<dt><b>&lt;FocusIn&gt;</b>:</dt> 
<dd>If the shell's keyboard focus policy is <b>XmEXPLICIT</b> and the event occurs in a gadget, causes the gadget to be highlighted and to take the focus.</dd> 
<dt><b>&lt;FocusOut&gt;</b>:</dt> 
<dd>If the shell's keyboard focus policy is <b>XmEXPLICIT</b> and the event occurs in a gadget, causes the gadget to be unhighlighted and to lose the focus.</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-constraint/">Constraint</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmdirection/">XmDirection</a></b>(3), <b><a href="/docs/linux/man/3-xmchangecolor/">XmChangeColor</a></b>(3), <b><a href="/docs/linux/man/3-xmgadget/">XmGadget</a></b>(3), and <b><a href="/docs/linux/man/3-xmscreen/">XmScreen</a></b>(3).</p>
