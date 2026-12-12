---
title: "xmtabstack(3)"
name: "xmtabstack"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtabstack/"
description: "XmTabStack – The TabStack widget class"
---

<p><code>XmTabStack</code> &#8211; The TabStack widget class</p>
<h2>Synopsis</h2>
<p>#include &lt;Xm/TabStack.h&gt;</p>
<h2>Description</h2>
<p>The XmTabStack widget manages a group of widgets such that only one widget in the group is visible at a time. Each child is associated with a &quot;tab&quot; that displays a text label and/or a pixmap. By selecting the &quot;tab&quot; the user interactively determines which child is displayed. This widget exhibits behavior similar to the Microsoft Windows(TM) Tab Control. </p>
<p> The tabs can be configured to appear above, below, to the right, and to the left of a work area with the text oriented in any of the four cardinal directions. </p>
<p> The TabStack allows the user to select, either by pointer or keyboard traversal, tabs. When a tab is selected it changes appearance so that it appears to be raised above the other tabs. When a tab is selected the child associated with the tab is made visible. One tab is selected at all times.</p>
<h3>Classes</h3>
<p>TabStack inherits behavior and resources form <code>Core</code>, <code>Composite</code>, <code>Constraint</code>, <code>XmManager</code> and <code>XmBulletinBoard Classes. </p>
<p> The class pointer is xmTabStackWidgetClass</code>. </p>
<p> The class name is <code>XmTabStack</code>.</p>
<h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a .Xdefaults file, remove the <code>XmN</code> or <code>XmC</code> prefix and use the remaining letters. To specify one of the defined values for a resource in a .Xdefaults file, remove the <code>Xm</code> or prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time(C), set by using <code>XtSetValues</code> (S), retrieved by using <code>XtGetValues</code> (G), or is not applicable (N/A). </p>
<p> <center></p>
<table>
<tr VALIGN=top>
<td ALIGN=center COLSPAN=3><code>XmTabStack Resource Set</code>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td><code>Name</code></td>
<td><code>Default</code></td>
<td><code>Access</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Class</code></td>
<td><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type</code></td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNfontList</td>
<td>Dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCFontList</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmFontList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNhighlightThickness</td>
<td>2</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCHighlightThickness</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNstackedEffect</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCStackedEffect</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabAutoSelect</td>
<td>True</td>
<td>CG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabAutoSelect</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabCornerPercent</td>
<td>40</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabCornerPercent</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;int</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabLabelSpacing</td>
<td>2</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabLabelSpacing</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabMarginHeight</td>
<td>3</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabMarginHeight</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabMarginWidth</td>
<td>3</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabMarginWidth</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabMode</td>
<td>XmTABS_BASIC</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabMode</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;int</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabOffset</td>
<td>10</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabOffset</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabOrientation</td>
<td>Dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabOrientation</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;int</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabSelectColor</td>
<td>Dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabSelectColor</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabSelectedCallback</td>
<td>NULL</td>
<td>CS
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCCallback</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtCallbackList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabSelectPixmap</td>
<td>XmUNSPECIFIED_PIXMAP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabSelectPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabSide</td>
<td>XmTABS_ON_TOP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabSide</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;int</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabStyle</td>
<td>XmTABS_BEVELED</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabStyle</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;int</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNuniformTabSize</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCUniformTabSize</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNuseImageCache</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCUseImageCache</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
</table>
<p></center></p>
<dl COMPACT>
<dt><code>XmNfontList</code></dt>
<dd>Specifies the XmFontList to use when drawing the label strings for the tabs.</dd>
<dt><code>XmNhighlightThickness</code></dt>
<dd>Specifies the thickness of the rectangle drawn around the label string and label pixmap of the tab with keyboard traversal.</dd>
<dt><code>XmNstackedEffect</code></dt>
<dd>Specifies if the visuals should depict a stack of folders, True, or if the XmTabStack should use all available space for its children, False.</dd>
<dt><code>XmNtabAutoSelect</code></dt>
<dd>Specifies if a tab is automatically selected when it receives keyboard traversal.</dd>
<dt><code>XmNtabCornerPercent</code></dt>
<dd>Specifies the percent of the font height that should be used for the corner visual.</dd>
<dt><code>XmNtabLabelSpacing</code></dt>
<dd>Specifies the amount of space to leave between a text label and a pixmap in the tab area.</dd>
<dt><code>XmNtabMarginHeight</code></dt>
<dd>Specifies the vertical border that is placed around the label area of a tab.</dd>
<dt><code>XmNtabMarginWidth</code></dt>
<dd>Specifies the horizontal border that is placed around the label area of a tab.</dd>
<dt><code>XmNtabMode</code></dt>
<dd>Specifies the mode in which the XmTabStack distributes the tabs. Valid values for this resource include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmTABS_BASIC</code></dt>
<dd>Distributes the tabs in either a vertical or horizontal row and clips the tabs if there is not enough room to display all the tabs.</dd>
<dt><code>XmTABS_STACKED</code></dt>
<dd>Distributes the tabs in either a vertical or horizontal row. If there is not enough room to display all the tabs additional rows are added. When a tab is selected, its row is moved next to the children in the stack.</dd>
<dt><code>XmTABS_STACKED_STATIC</code></dt>
<dd>Distributes the tabs in either a vertical or horizontal row. If there is not enough room to display all the tabs additional rows are added. The positions of rows are not changed when tabs are selected.</dd></dl>
</dl>
<dt><code>XmNtabOffset</code></dt>
<dd>Specifies the amount of indentation used to stagger the tab rows when displaying tabs in either the <code>XmTABS_STACKED</code> or <code>XmTABS_STACKED_STATIC</code> mode.</dd>
<dt><code>XmNtabOrientation</code></dt>
<dd>Specifies the orientation of the tab, and the rotation factor of the tab label. Valid values for this resource include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmTAB_ORIENTATION_DYNAMIC</code></dt>
<dd>Specifies that the orientation of the tabs should be calculated dynamically based on the <code>XmNtabSide</code> resource.</dd>
<dt><code>XmTABS_LEFT_TO_RIGHT</code></dt>
<dd>Specifies that the text appears at the default rotation.</dd>
<dt><code>XmTABS_RIGHT_TO_LEFT</code></dt>
<dd>Specifies that the text appears upside down.</dd>
<dt><code>XmTABS_TOP_TO_BOTTOM</code></dt>
<dd>Specifies that the text should be rotated to the vertical position with the first character drawn at the lowest y position and the bottom of the text faces the lowest x position.</dd>
<dt><code>XmTABS_BOTTOM_TO_TOP</code></dt>
<dd>Specifies that the text should be rotated to the vertical, position with the first character drawn at the highest y position and the bottom of the text faces the highest x position.</dd></dl>
</dl>
<dt><code>XmNtabSelectColor</code></dt>
<dd>Specifies the color of the selected tab.</dd>
<dt><code>XmNtabSelectedCallback</code></dt>
<dd>Specifies the list of callbacks to call when a child becomes the selected tab.</dd>
<dt><code>XmNtabSelectPixmap</code></dt>
<dd>Specifies the pixmap of the selected tab.</dd>
<dt><code>XmNtabSide</code></dt>
<dd>Specifies the location of the tab with respect to the children of the XmTabStack. Valid values for this resource include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmTABS_ON_TOP</code></dt>
<dd>Specifies that the tabs should be placed above the children.</dd>
<dt><code>XmTABS_ON_BOTTOM</code></dt>
<dd>Specifies that the tabs should be placed below the children.</dd>
<dt><code>XmTABS_ON_RIGHT</code></dt>
<dd>Specifies that the tabs should be placed to the right of the children.</dd>
<dt><code>XmTABS_ON_LEFT</code></dt>
<dd>Specifies that the tabs should be placed to the left of the children.</dd></dl>
</dl>
<dt><code>XmNtabStyle</code></dt>
<dd>Specifies the appearance of the tabs associated with the children of the XmTabStack. Valid values for this resource include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmTABS_BEVELED</code></dt>
<dd>Draws the corners of the tabs as an angled line.</dd>
<dt><code>XmTABS_ROUNDED</code></dt>
<dd>Draws the corners of the tabs as a quarter of a circle.</dd>
<dt><code>XmTABS_SQUARED</code></dt>
<dd>Draws the tabs as rectangles.</dd></dl>
</dl>
<dt><code>XmNuniformTabSize</code></dt>
<dd>Determines if all tabs should have a uniform major dimension, where the major dimension is width if the tab orientation is <code>XmTABS_LEFT_TO_RIGHT</code> or <code>XmTABS_RIGHT_TO_LEFT</code> or height if the tab orientation is <code>XmTABS_TOP_TO_BOTTOM</code> or <code>XmTABS_BOTTOM_TO_TOP</code>. When <code>XmNtabMode</code> is either <code>XmTABS_STACKED</code> or <code>XmTABS_STACKED_STATIC</code>, this resource is forced to True.</dd>
<dt><code>XmNuseImageCache</code></dt>
<dd>Destermines if the Xmmages used for rotating text and pixmaps should be cached. This increases performance but uses up more memory. </dd>
<p> <center></p>
<table>
<tr VALIGN=top>
<td ALIGN=center COLSPAN=3><code>XmTabStack Constraint Resource Set</code>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td><code>Name</code></td>
<td><code>Default</code></td>
<td><code>Access</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Class</code></td>
<td><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type</code></td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNfreeTabPixmap</td>
<td>False</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCFreeTabPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabAlignment</td>
<td>XmALIGNMENT_CENTER</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCAlignment</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unsigned char</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabBackground</td>
<td>Dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBackground</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabBackgroundPixmap</td>
<td>Dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBackgroundPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabForeground</td>
<td>Dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCForeground</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabLabelPixmap</td>
<td>XmUNSPECIFIED_PIXMAP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabLabelPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabLabelString</td>
<td>NULL</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabLabelString</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmString</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabPixmapPlacement</td>
<td>XmPIXMAP_RIGHT</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabPixmapPlacement</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmPixmapPlacement</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtabStringDirection</td>
<td>XmSTRING_DIRECTION_DEFAULT</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTabStringDirection</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unsigned char</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
</table>
<p></center></p>
<dt><code>XmNfreeTabPixmap</code></dt>
<dd>Specifies that the pixmaps assigned to the <code>XmNlabelPixmap</code> resources should be freed when the widget is destroyed.</dd>
<dt><code>XmNtabAlignment</code></dt>
<dd>Specifies the alignment of the tab label. Valid values for this resource include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmALIGNMENT_BEGINNING</code></dt>
<dd>Aligns the label to the left side of the available space.</dd>
<dt><code>XmALIGNMENT_CENTER</code></dt>
<dd>Aligns the label centered in the available space.</dd>
<dt><code>XmALIGNMENT_END</code></dt>
<dd>Aligns the label to the right side of the available space.</dd></dl>
</dl>
<dt><code>XmNtabBackground</code></dt>
<dd>Specifies the background pixel for the tab.</dd>
<dt><code>XmNtabBackgroundPixmap</code></dt>
<dd>Specifies the background pixmap for the tab.</dd>
<dt><code>XmNtabForeground</code></dt>
<dd>Specifies the foreground pixel for the tab.</dd>
<dt><code>XmNtabLabelPixmap</code></dt>
<dd>Specifies the pixmap to display in the tab label.</dd>
<dt><code>XmNtabLabelString</code></dt>
<dd>Specifies the XmString to display as the textual portion of the tab label. This is copied when set on the widget. The value fetched via XtGetValues should not be freed as it returns a pointer to the widgets value. If you wish to use the value returned from XtGetValues use XmStringCopy the returned value.</dd>
<dt><code>XmNtabPixmapPlacement</code></dt>
<dd>Specifies the location of the pixmap with respect to the text in the tab label. Valid values for this resource include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmPIXMAP_TOP</code></dt>
<dd>Specifies that the pixmap should be above the XmString.</dd>
<dt><code>XmPIXMAP_BOTTOM</code></dt>
<dd>Specifies that the pixmap should be below the XmString.</dd>
<dt><code>XmPIXMAP_RIGHT</code></dt>
<dd>Specifies that the pixmap should be to the right of the XmString.</dd>
<dt><code>XmPIXMAP_LEFT</code></dt>
<dd>Specifies that the pixmap should be to the left of the XmString.</dd>
<dt><code>XmPIXMAP_ONLY</code></dt>
<dd>Specifies that only the pixmap portion of the tab label should be displayed.</dd>
<dt><code>XmPIXMAP_NONE</code></dt>
<dd>Specifies that only the XmString portion of the tab label should be displayed.</dd></dl>
</dl>
<dt><code>XmNtabStringDirection</code></dt>
<dd>Specifies the string direction for the XmString portion of the tab label. Valid values for this resouce include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmSTRING_DIRECTION_L_TO_R</code></dt>
<dd>Left to right</dd>
<dt><code>XmSTRING_DIRECTION_R_TO_L</code></dt>
<dd>Right to left</dd></dl>
</dl>
</dl>
<h3>Inherited Resources</h3>
<p>TabStack inherits behavior and resources from the following superclasses. For a complete description of each resource, refer to the man page for that superclass. </p>
<p> <center></p>
<table>
<tr VALIGN=top>
<td ALIGN=center COLSPAN=3><code>XmBulletinBoard Resource Set</code>
</td>
</tr>
<tr VALIGN=top>
<td><code>Name</code></td>
<td><code>Default Access</code></td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Class</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNallowOverlap</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCAllowOverlap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNautoUnmanage</td>
<td>False</td>
<td>CG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCAutoUnmanage</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNbuttonFontList</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCButtonFontList</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmFontList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNcancelButton</td>
<td>NULL</td>
<td>SG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCWidget</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Widget</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNdefaultButton</td>
<td>NULL</td>
<td>SG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCWidget</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Widget</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNdefaultPosition</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCDefaultPosition</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNdialogStyle</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCDialogStyle</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unsigned char</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNdialogTitle</td>
<td>NULL</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCDialogTitle</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmString</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNfocusCallback</td>
<td>NULL</td>
<td>C
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCCallback</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtCallbackList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNlabelFontList</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCLabelFontList</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmFontList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNmapCallback</td>
<td>NULL</td>
<td>C
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCCallback</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtCallbackList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNmarginHeight</td>
<td>10</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCMarginHeight</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNmarginWidth</td>
<td>10</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCMarginWidth</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNnoResize</td>
<td>False</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCNoResize</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
</table>
<p></center> </p>
<p> <center></p>
<table>
<tr VALIGN=top>
<td ALIGN=center COLSPAN=3><code>XmManager Resource Set</code>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td><code>Name</code></td>
<td><code>Default Access</code></td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Class</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNbottomShadowColor</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBottomShadowColor</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNbottomShadowPixmap</td>
<td>XmUNSPECIFIED_PIXMAP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBottomShadowPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNforeground</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCForeground</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNhelpCallback</td>
<td>NULL</td>
<td>C
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCCallback</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtCallbackList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNhighlightColor</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCHighlightColor</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNhighlightPixmap</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCHighlightPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNinitialFocus</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCInitialFocus</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Widget</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNnavigationType</td>
<td>XmTAB_GROUP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCNavigationType</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmNavigationType</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNshadowThickness</td>
<td>2</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCShadowThickness</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNstringDirection</td>
<td>dynamic</td>
<td>CG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCStringDirection</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmStringDirection</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtopShadowColor</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTopShadowColor</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtopShadowPixmap</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTopShadowPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtraversalOn</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTraversalOn</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNunitType</td>
<td>dynamic CSG</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCUnitType</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unsigned char</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNuserData</td>
<td>NULL</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCUserData</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtPointer</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
</table>
<p></center> </p>
<p> <center></p>
<table>
<tr VALIGN=top>
<td ALIGN=center COLSPAN=3><code>Composite Resource Set</code>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td><code>Name</code></td>
<td><code>Default Access</code></td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Class</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNchildren</td>
<td>NULL</td>
<td>G
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCReadOnly</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;WidgetList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNinsertPosition</td>
<td>NULL</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCInsertPosition</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtOrderProc</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNnumChildren</td>
<td>0</td>
<td>G
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCReadOnly</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Cardinal</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
</table>
<p></center> </p>
<p> <center></p>
<table>
<tr VALIGN=top>
<td ALIGN=center COLSPAN=3><code>Core Resource Set</code>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td><code>Name</code></td>
<td><code>Default Access</code></td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Class</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Type</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNaccelerators</td>
<td>dynamic</td>
<td>N/A
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCAccelerators</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtAccelerators</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNancestorSensitive</td>
<td>dynamic</td>
<td>G
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCSensitive</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNbackground</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBackground</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNbackgroundPixmap</td>
<td>XmUNSPECIFIED_PIXMAP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNborderColor</td>
<td>XtDefaultForeground</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBorderColor</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixel</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNborderPixmap</td>
<td>XmUNSPECIFIED_PIXMAP</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCPixmap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Pixmap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNborderWidth</td>
<td>0</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCBorderWidth</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNcolormap</td>
<td>dynamic</td>
<td>CG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCColormap</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Colormap</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNdepth</td>
<td>dynamic</td>
<td>CG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCDepth</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;int</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNdestroyCallback</td>
<td>NULL</td>
<td>C
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCCallback</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtCallbackList</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNheight</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCHeight</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNinitialResourcesPersistent</td>
<td>True</td>
<td>C
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCInitialResourcesPersistent</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNmappedWhenManaged</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCMappedWhenManaged</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNscreen</td>
<td>Screen*</td>
<td>dynamic
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCScreen</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Screen</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNsensitive</td>
<td>True</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCSensitive</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Boolean</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNtranslations</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCTranslations</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XtTranslations</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNwidth</td>
<td>dynamic</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCWidth</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dimension</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNx</td>
<td>0</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCPosition</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Position</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
<tr VALIGN=top>
<td>XmNy</td>
<td>0</td>
<td>CSG
</td>
</tr>
<tr VALIGN=top>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;XmCPosition</td>
<td>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Position</td>
<td>
</td>
</tr>
<tr VALIGN=top>
<td COLSPAN=3>
<hr>
</td>
</tr>
</table>
<p></center></p>
<h3>Calback Information</h3>
<p>A pointer to the following structure is passed to each callback: </p>
<p>  </p>
<pre>typedef struct _XmTabStackCallbackStruct {
 int<i>reason</i><code>;
 XEvent</code><i>*event</i><code>;
 Widget</code><i>selected_child</i><code>;
} XmTabStackCallbackStruct;
</code></pre>
<dl COMPACT>
<dt><i>reason</i></dt>
<dd>Indicates why the callback was invoked. Valid callbacks reasons include:</dd>
<dl COMPACT>
<dl COMPACT>
<dt><code>XmCR_TAB_SELECTED</code></dt>
<dd>Indicates that a child has been made the selected widget.</dd></dl>
</dl>
<dt><i>event</i></dt>
<dd>Points to the <code>XEvent</code> that triggered the callback.</dd>
<dt><i>selected_child</i></dt>
<dd>Contains the widget ID of the selected child.</dd></dl>
<h3>Translations</h3>
<p>XmTabStack includes the translations from the XmManager. </p>
<h3>Additional Behavior</h3>
<p>The XmTabStack has no additional behavior.</p>
<h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <code>VirtualBindings(3X)</code>.</p>
<h2>Related Information</h2>
<p><code><a href="/docs/linux/man/3-xmbulletinboard/">XmBulletinBoard</a></code>(3), <code><a href="/docs/linux/man/3-composite/">Composite</a></code>(3), <code><a href="/docs/linux/man/3-constraint/">Constraint</a></code>(3), <code><a href="/docs/linux/man/3-core/">Core</a></code>(3), <code>XmCreateTabStack</code>(3), <code><a href="/docs/linux/man/3-xmmanager/">XmManager</a></code>(3), <code><a href="/docs/linux/man/3-xmvacreatetabstack/">XmVaCreateTabStack</a></code>(3), and <code><a href="/docs/linux/man/3-xmvacreatemanagedtabstack/">XmVaCreateManagedTabStack</a></code>(3).</p>
