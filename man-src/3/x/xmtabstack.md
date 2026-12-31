---
title: "xmtabstack(3)"
name: "xmtabstack"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabstack/"
description: "XmTabStack – The TabStack widget class"
---

<p><b>XmTabStack</b> - The TabStack widget class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/TabStack.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XmTabStack&quot; &quot;widget class&quot; TabStack&quot; The XmTabStack widget manages a group of widgets such that only one widget in the group is visible at a time. Each child is associated with a &quot;tab&quot; that displays a text label and/or a pixmap. By selecting the &quot;tab&quot; the user interactively determines which child is displayed. This widget exhibits behavior similar to the Microsoft Windows(TM) Tab Control.</p>
<p>The tabs can be configured to appear above, below, to the right, and to the left of a work area with the text oriented in any of the four cardinal directions.</p>
<p>The TabStack allows the user to select, either by pointer or keyboard traversal, tabs. When a tab is selected it changes appearance so that it appears to be raised above the other tabs. When a tab is selected the child associated with the tab is made visible. One tab is selected at all times.</p> <h3>Classes</h3>
<p>TabStack inherits behavior and resources form <b>Core</b>, <b>Composite</b>, <b>Constraint</b>, <b>XmManager</b> and <b>XmBulletinBoard Classes.</b></p>
<p>The class pointer is <b>xmTabStackWidgetClass</b>.</p>
<p>The class name is <b>XmTabStack</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a .Xdefaults file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a .Xdefaults file, remove the <b>Xm</b> or prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time(C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>XmTabStack Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>      Class</b></td> <td><b>      Type</b></td> </tr> <tr> </tr> <tr> <td>     XmCAllowTearOffTabs</td> <td>      Boolean</td> </tr> <tr> </tr> <tr> <td>XmNfontList</td> <td>Dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCFontList</td> <td>      XmFontList</td> </tr> <tr> <td>XmNhighlightThickness</td> <td>2</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCHighlightThickness</td> <td>      Dimension</td> </tr> <tr> <td>XmNstackedEffect</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCStackedEffect</td> <td>      Boolean</td> </tr> <tr> <td>XmNtabAutoSelect</td> <td>True</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabAutoSelect</td> <td>      Boolean</td> </tr> <tr> <td>XmNtabCornerPercent</td> <td>40</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabCornerPercent</td> <td>      int</td> </tr> <tr> <td>XmNtabLabelSpacing</td> <td>2</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabLabelSpacing</td> <td>      Dimension</td> </tr> <tr> <td>XmNtabMarginHeight</td> <td>3</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabMarginHeight</td> <td>      Dimension</td> </tr> <tr> <td>XmNtabMarginWidth</td> <td>3</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabMarginWidth</td> <td>      Dimension</td> </tr> <tr> <td>XmNtabMode</td> <td>XmTABS_BASIC</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabMode</td> <td>      int</td> </tr> <tr> <td>XmNtabOffset</td> <td>10</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabOffset</td> <td>      Dimension</td> </tr> <tr> <td>XmNtabOrientation</td> <td>Dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabOrientation</td> <td>      int</td> </tr> <tr> <td>XmNtabSelectColor</td> <td>Dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabSelectColor</td> <td>      Pixel</td> </tr> <tr> <td>XmNtabSelectedCallback</td> <td>NULL</td> <td>CS</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCCallback</td> <td>      XtCallbackList</td> </tr> <tr> <td>XmNtabSelectPixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabSelectPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNtabSide</td> <td>XmTABS_ON_TOP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabSide</td> <td>      int</td> </tr> <tr> <td>XmNtabStyle</td> <td>XmTABS_BEVELED</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabStyle</td> <td>      int</td> </tr> <tr> <td>XmNuniformTabSize</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCUniformTabSize</td> <td>      Boolean</td> </tr> <tr> <td>XmNuseImageCache</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCUseImageCache</td> <td>      Boolean</td> </tr>
</table>
<dl> 
<dt><b>XmNfontList</b></dt> 
<dd>Specifies the XmFontList to use when drawing the label strings for the tabs.</dd> 
<dt><b>XmNhighlightThickness</b></dt> 
<dd>Specifies the thickness of the rectangle drawn around the label string and label pixmap of the tab with keyboard traversal.</dd> 
<dt><b>XmNstackedEffect</b></dt> 
<dd>Specifies if the visuals should depict a stack of folders, True, or if the XmTabStack should use all available space for its children, False.</dd> 
<dt><b>XmNtabAutoSelect</b></dt> 
<dd>Specifies if a tab is automatically selected when it receives keyboard traversal.</dd> 
<dt><b>XmNtabCornerPercent</b></dt> 
<dd>Specifies the percent of the font height that should be used for the corner visual.</dd> 
<dt><b>XmNtabLabelSpacing</b></dt> 
<dd>Specifies the amount of space to leave between a text label and a pixmap in the tab area.</dd> 
<dt><b>XmNtabMarginHeight</b></dt> 
<dd>Specifies the vertical border that is placed around the label area of a tab.</dd> 
<dt><b>XmNtabMarginWidth</b></dt> 
<dd>Specifies the horizontal border that is placed around the label area of a tab.</dd> 
<dt><b>XmNtabMode</b></dt> 
<dd>Specifies the mode in which the XmTabStack distributes the tabs. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmTABS_BASIC</b></dt> 
<dd>Distributes the tabs in either a vertical or horizontal row and clips the tabs if there is not enough room to display all the tabs.</dd> 
<dt><b>XmTABS_STACKED</b></dt> 
<dd>Distributes the tabs in either a vertical or horizontal row. If there is not enough room to display all the tabs additional rows are added. When a tab is selected, its row is moved next to the children in the stack.</dd> 
<dt><b>XmTABS_STACKED_STATIC</b></dt> 
<dd>Distributes the tabs in either a vertical or horizontal row. If there is not enough room to display all the tabs additional rows are added. The positions of rows are not changed when tabs are selected.</dd>
</dl> <dl> 
<dt><b>XmNtabOffset</b></dt> 
<dd>Specifies the amount of indentation used to stagger the tab rows when displaying tabs in either the <b>XmTABS_STACKED</b> or <b>XmTABS_STACKED_STATIC</b> mode.</dd> 
<dt><b>XmNtabOrientation</b></dt> 
<dd>Specifies the orientation of the tab, and the rotation factor of the tab label. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmTAB_ORIENTATION_DYNAMIC</b></dt> 
<dd>Specifies that the orientation of the tabs should be calculated dynamically based on the <b>XmNtabSide</b> resource.</dd> 
<dt><b>XmTABS_LEFT_TO_RIGHT</b></dt> 
<dd>Specifies that the text appears at the default rotation.</dd> 
<dt><b>XmTABS_RIGHT_TO_LEFT</b></dt> 
<dd>Specifies that the text appears upside down.</dd> 
<dt><b>XmTABS_TOP_TO_BOTTOM</b></dt> 
<dd>Specifies that the text should be rotated to the vertical position with the first character drawn at the lowest y position and the bottom of the text faces the lowest x position.</dd> 
<dt><b>XmTABS_BOTTOM_TO_TOP</b></dt> 
<dd>Specifies that the text should be rotated to the vertical, position with the first character drawn at the highest y position and the bottom of the text faces the highest x position.</dd>
</dl> <dl> 
<dt><b>XmNtabSelectColor</b></dt> 
<dd>Specifies the color of the selected tab.</dd> 
<dt><b>XmNtabSelectedCallback</b></dt> 
<dd>Specifies the list of callbacks to call when a child becomes the selected tab.</dd> 
<dt><b>XmNtabSelectPixmap</b></dt> 
<dd>Specifies the pixmap of the selected tab.</dd> 
<dt><b>XmNtabSide</b></dt> 
<dd>Specifies the location of the tab with respect to the children of the XmTabStack. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmTABS_ON_TOP</b></dt> 
<dd>Specifies that the tabs should be placed above the children.</dd> 
<dt><b>XmTABS_ON_BOTTOM</b></dt> 
<dd>Specifies that the tabs should be placed below the children.</dd> 
<dt><b>XmTABS_ON_RIGHT</b></dt> 
<dd>Specifies that the tabs should be placed to the right of the children.</dd> 
<dt><b>XmTABS_ON_LEFT</b></dt> 
<dd>Specifies that the tabs should be placed to the left of the children.</dd>
</dl> <dl> 
<dt><b>XmNtabStyle</b></dt> 
<dd>Specifies the appearance of the tabs associated with the children of the XmTabStack. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmTABS_BEVELED</b></dt> 
<dd>Draws the corners of the tabs as an angled line.</dd> 
<dt><b>XmTABS_ROUNDED</b></dt> 
<dd>Draws the corners of the tabs as a quarter of a circle.</dd> 
<dt><b>XmTABS_SQUARED</b></dt> 
<dd>Draws the tabs as rectangles.</dd>
</dl> <dl> 
<dt><b>XmNuniformTabSize</b></dt> 
<dd>Determines if all tabs should have a uniform major dimension, where the major dimension is width if the tab orientation is <b>XmTABS_LEFT_TO_RIGHT</b> or <b>XmTABS_RIGHT_TO_LEFT</b> or height if the tab orientation is <b>XmTABS_TOP_TO_BOTTOM</b> or <b>XmTABS_BOTTOM_TO_TOP</b>. When <b>XmNtabMode</b> is either <b>XmTABS_STACKED</b> or <b>XmTABS_STACKED_STATIC</b>, this resource is forced to True.</dd> 
<dt><b>XmNuseImageCache</b></dt> 
<dd>Destermines if the Xmmages used for rotating text and pixmaps should be cached. This increases performance but uses up more memory.  <table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>XmTabStack Constraint Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td><b>      Class</b></td> <td><b>      Type</b></td> </tr> <tr> <td>XmNfreeTabPixmap</td> <td>False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCFreeTabPixmap</td> <td>      Boolean</td> </tr> <tr> <td>XmNtabAlignment</td> <td>XmALIGNMENT_CENTER</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCAlignment</td> <td>      unsigned char</td> </tr> <tr> <td>XmNtabBackground</td> <td>Dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBackground</td> <td>      Pixel</td> </tr> <tr> <td>XmNtabBackgroundPixmap</td> <td>Dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBackgroundPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNtabForeground</td> <td>Dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCForeground</td> <td>      Pixel</td> </tr> <tr> <td>XmNtabLabelPixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabLabelPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNtabLabelString</td> <td>NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabLabelString</td> <td>      XmString</td> </tr> <tr> <td>XmNtabPixmapPlacement</td> <td>XmPIXMAP_RIGHT</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabPixmapPlacement</td> <td>      XmPixmapPlacement</td> </tr> <tr> <td>XmNtabStringDirection</td> <td>XmSTRING_DIRECTION_DEFAULT</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTabStringDirection</td> <td>      unsigned char</td> </tr> </table> </dd> 
<dt><b>XmNfreeTabPixmap</b></dt> 
<dd>Specifies that the pixmaps assigned to the <b>XmNlabelPixmap</b> resources should be freed when the widget is destroyed.</dd> 
<dt><b>XmNtabAlignment</b></dt> 
<dd>Specifies the alignment of the tab label. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmALIGNMENT_BEGINNING</b></dt> 
<dd>Aligns the label to the left side of the available space.</dd> 
<dt><b>XmALIGNMENT_CENTER</b></dt> 
<dd>Aligns the label centered in the available space.</dd> 
<dt><b>XmALIGNMENT_END</b></dt> 
<dd>Aligns the label to the right side of the available space.</dd>
</dl> <dl> 
<dt><b>XmNtabBackground</b></dt> 
<dd>Specifies the background pixel for the tab.</dd> 
<dt><b>XmNtabBackgroundPixmap</b></dt> 
<dd>Specifies the background pixmap for the tab.</dd> 
<dt><b>XmNtabForeground</b></dt> 
<dd>Specifies the foreground pixel for the tab.</dd> 
<dt><b>XmNtabLabelPixmap</b></dt> 
<dd>Specifies the pixmap to display in the tab label.</dd> 
<dt><b>XmNtabLabelString</b></dt> 
<dd>Specifies the XmString to display as the textual portion of the tab label. This is copied when set on the widget. The value fetched via XtGetValues should not be freed as it returns a pointer to the widgets value. If you wish to use the value returned from XtGetValues use XmStringCopy the returned value.</dd> 
<dt><b>XmNtabPixmapPlacement</b></dt> 
<dd>Specifies the location of the pixmap with respect to the text in the tab label. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmPIXMAP_TOP</b></dt> 
<dd>Specifies that the pixmap should be above the XmString.</dd> 
<dt><b>XmPIXMAP_BOTTOM</b></dt> 
<dd>Specifies that the pixmap should be below the XmString.</dd> 
<dt><b>XmPIXMAP_RIGHT</b></dt> 
<dd>Specifies that the pixmap should be to the right of the XmString.</dd> 
<dt><b>XmPIXMAP_LEFT</b></dt> 
<dd>Specifies that the pixmap should be to the left of the XmString.</dd> 
<dt><b>XmPIXMAP_ONLY</b></dt> 
<dd>Specifies that only the pixmap portion of the tab label should be displayed.</dd> 
<dt><b>XmPIXMAP_NONE</b></dt> 
<dd>Specifies that only the XmString portion of the tab label should be displayed.</dd>
</dl> <dl> 
<dt><b>XmNtabStringDirection</b></dt> 
<dd>Specifies the string direction for the XmString portion of the tab label. Valid values for this resource include:</dd>
</dl> <dl> 
<dt><b>XmSTRING_DIRECTION_L_TO_R</b></dt> 
<dd>Left to right</dd> 
<dt><b>XmSTRING_DIRECTION_R_TO_L</b></dt> 
<dd>Right to left</dd>
</dl>  <h3>Inherited Resources</h3>
<p>TabStack inherits behavior and resources from the following superclasses. For a complete description of each resource, refer to the man page for that superclass.</p>

<table> <tr> <td colspan="3" style="text-align: center;"><b>XmBulletinBoard Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Default Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td>      Class</td> <td>      Type</td> </tr> <tr> <td>XmNallowOverlap</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCAllowOverlap</td> <td>      Boolean</td> </tr> <tr> <td>XmNautoUnmanage</td> <td>False</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCAutoUnmanage</td> <td>      Boolean</td> </tr> <tr> <td>XmNbuttonFontList</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCButtonFontList</td> <td>      XmFontList</td> </tr> <tr> <td>XmNcancelButton</td> <td>NULL</td> <td>SG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCWidget</td> <td>      Widget</td> </tr> <tr> <td>XmNdefaultButton</td> <td>NULL</td> <td>SG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCWidget</td> <td>      Widget</td> </tr> <tr> <td>XmNdefaultPosition</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCDefaultPosition</td> <td>      Boolean</td> </tr> <tr> <td>XmNdialogStyle</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCDialogStyle</td> <td>      unsigned char</td> </tr> <tr> <td>XmNdialogTitle</td> <td>NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCDialogTitle</td> <td>      XmString</td> </tr> <tr> <td>XmNfocusCallback</td> <td>NULL</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCCallback</td> <td>      XtCallbackList</td> </tr> <tr> <td>XmNlabelFontList</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCLabelFontList</td> <td>      XmFontList</td> </tr> <tr> <td>XmNmapCallback</td> <td>NULL</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCCallback</td> <td>      XtCallbackList</td> </tr> <tr> <td>XmNmarginHeight</td> <td>10</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCMarginHeight</td> <td>      Dimension</td> </tr> <tr> <td>XmNmarginWidth</td> <td>10</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCMarginWidth</td> <td>      Dimension</td> </tr> <tr> <td>XmNnoResize</td> <td>False</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCNoResize</td> <td>      Boolean</td> </tr>
</table>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>XmManager Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Default Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td>      Class</td> <td>      Type</td> </tr> <tr> <td>XmNbottomShadowColor</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBottomShadowColor</td> <td>      Pixel</td> </tr> <tr> <td>XmNbottomShadowPixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBottomShadowPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNforeground</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCForeground</td> <td>      Pixel</td> </tr> <tr> <td>XmNhelpCallback</td> <td>NULL</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCCallback</td> <td>      XtCallbackList</td> </tr> <tr> <td>XmNhighlightColor</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCHighlightColor</td> <td>      Pixel</td> </tr> <tr> <td>XmNhighlightPixmap</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCHighlightPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNinitialFocus</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCInitialFocus</td> <td>      Widget</td> </tr> <tr> <td>XmNnavigationType</td> <td>XmTAB_GROUP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCNavigationType</td> <td>      XmNavigationType</td> </tr> <tr> <td>XmNshadowThickness</td> <td>2</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCShadowThickness</td> <td>      Dimension</td> </tr> <tr> <td>XmNstringDirection</td> <td>dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCStringDirection</td> <td>      XmStringDirection</td> </tr> <tr> <td>XmNtopShadowColor</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTopShadowColor</td> <td>      Pixel</td> </tr> <tr> <td>XmNtopShadowPixmap</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTopShadowPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNtraversalOn</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTraversalOn</td> <td>      Boolean</td> </tr> <tr> <td>XmNunitType</td> <td>dynamic CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCUnitType</td> <td>      unsigned char</td> </tr> <tr> <td>XmNuserData</td> <td>NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCUserData</td> <td>      XtPointer</td> </tr>
</table>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Composite Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Default Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td>      Class</td> <td>      Type</td> </tr> <tr> <td>XmNchildren</td> <td>NULL</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCReadOnly</td> <td>      WidgetList</td> </tr> <tr> <td>XmNinsertPosition</td> <td>NULL</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCInsertPosition</td> <td>      XtOrderProc</td> </tr> <tr> <td>XmNnumChildren</td> <td>0</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCReadOnly</td> <td>      Cardinal</td> </tr>
</table>

<table> <tr style="border-bottom-style: solid;"> <td colspan="3" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Default Access</b></td> </tr> <tr style="border-bottom-style: solid;"> <td>      Class</td> <td>      Type</td> </tr> <tr> <td>XmNaccelerators</td> <td>dynamic</td> <td>N/A</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCAccelerators</td> <td>      XtAccelerators</td> </tr> <tr> <td>XmNancestorSensitive</td> <td>dynamic</td> <td>G</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCSensitive</td> <td>      Boolean</td> </tr> <tr> <td>XmNbackground</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBackground</td> <td>      Pixel</td> </tr> <tr> <td>XmNbackgroundPixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNborderColor</td> <td>XtDefaultForeground</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBorderColor</td> <td>      Pixel</td> </tr> <tr> <td>XmNborderPixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCPixmap</td> <td>      Pixmap</td> </tr> <tr> <td>XmNborderWidth</td> <td>0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCBorderWidth</td> <td>      Dimension</td> </tr> <tr> <td>XmNcolormap</td> <td>dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCColormap</td> <td>      Colormap</td> </tr> <tr> <td>XmNdepth</td> <td>dynamic</td> <td>CG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCDepth</td> <td>      int</td> </tr> <tr> <td>XmNdestroyCallback</td> <td>NULL</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCCallback</td> <td>      XtCallbackList</td> </tr> <tr> <td>XmNheight</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCHeight</td> <td>      Dimension</td> </tr> <tr> <td>XmNinitialResourcesPersistent</td> <td>True</td> <td>C</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCInitialResourcesPersistent</td> <td>      Boolean</td> </tr> <tr> <td>XmNmappedWhenManaged</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCMappedWhenManaged</td> <td>      Boolean</td> </tr> <tr> <td>XmNscreen</td> <td>Screen*</td> <td>dynamic</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCScreen</td> <td>      Screen</td> </tr> <tr> <td>XmNsensitive</td> <td>True</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCSensitive</td> <td>      Boolean</td> </tr> <tr> <td>XmNtranslations</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCTranslations</td> <td>      XtTranslations</td> </tr> <tr> <td>XmNwidth</td> <td>dynamic</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCWidth</td> <td>      Dimension</td> </tr> <tr> <td>XmNx</td> <td>0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCPosition</td> <td>      Position</td> </tr> <tr> <td>XmNy</td> <td>0</td> <td>CSG</td> </tr> <tr style="border-bottom-style: solid;"> <td>      XmCPosition</td> <td>      Position</td> </tr>
</table> <h3>Calback Information</h3>
<p>A pointer to the following structure is passed to each callback:</p>

<pre>typedef struct _XmTabStackCallbackStruct {
	int	<i>reason</i><b>;</b>
<b>	XEvent	</b><i>*event</i><b>;</b>
<b>	Widget	</b><i>selected_child</i><b>;</b>
<b>} XmTabStackCallbackStruct;</b>
</pre>

<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked. Valid callbacks reasons include:</dd>
</dl> <dl> 
<dt><b>XmCR_TAB_SELECTED</b></dt> 
<dd>Indicates that a child has been made the selected widget.</dd>
</dl> <dl> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback.</dd> 
<dt><i>selected_child</i></dt> 
<dd>Contains the widget ID of the selected child.</dd>
</dl> <h3>Translations</h3>
<p>XmTabStack includes the translations from the XmManager.</p>
 <h3>Additional Behavior</h3>
<p>The XmTabStack has no additional behavior.</p> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b>VirtualBindings(3X)</b>.</p> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmbulletinboard/">XmBulletinBoard</a></b>(3), <b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-constraint/">Constraint</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b>XmCreateTabStack</b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatetabstack/">XmVaCreateTabStack</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedtabstack/">XmVaCreateManagedTabStack</a></b>(3).</p>
