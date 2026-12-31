---
title: "xmspinbox(3)"
name: "xmspinbox"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmspinbox/"
description: "XmSpinBox – The SpinBox widget class \"XmSpinBox\" \"widget class\" \"SpinBox\""
---

<p><b>XmSpinBox</b> – The SpinBox widget class &quot;XmSpinBox&quot; &quot;widget class&quot; &quot;SpinBox&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/SpinB.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>SpinBox allows the user to select a value from a ring of related but mutually exclusive choices which are displayed in sequence. The SpinBox always has an increment arrow, a decrement arrow, and one or more other children. The choices are displayed, one at a time, in a traversable text child ( <b>XmText</b> or <b>XmTextField</b>. The user clicks <b>&lt;Btn1&gt;</b> on an arrow to display the next (or previous) item in the ring of choices. By pressing and holding <b>&lt;Btn1&gt;</b> on an arrow, the user continuously cycles through the choices.</p>
<p>The traversable children in a SpinBox can be of type <b>XmNUMERIC</b> or <b>XmSTRING</b>, as defined by the <b>XmNspinBoxChildType</b> constraint resource. The ring of choices for numeric children is defined by minimum, maximum, incremental, and decimal point values. The ring of choices for string children is defined in an array of compound strings.</p>
<p>The application programmer can include multiple traversable children in the SpinBox. For example, a SpinBox might consist of a pair of arrows and month, day, and year text fields. The arrows only spin the child that currently has focus.</p>
<p>Arrow size is specified by the SpinBox resource <b>XmNarrowSize</b>. This value sets both width and height of each arrow in pixels.</p>
<p>The programmer can display SpinBox arrows in one of several layouts, as specified by the <b>XmNarrowLayout</b> resource:</p>
<dl> 
<dt><b>XmARROWS_BEGINNING</b></dt> 
<dd>Places a pair of left and right arrows before the children.</dd> 
<dt><b>XmARROWS_END</b></dt> 
<dd>Places a pair of left and right arrows after the children.</dd> 
<dt><b>XmARROWS_SPLIT</b></dt> 
<dd>Places one arrow on each side of the children.</dd> 
<dt><b>XmARROWS_FLAT_BEGINNING</b></dt> 
<dd>Places a pair of arrows side by side before the <b>XmSpinBox</b> children.</dd> 
<dt><b>XmARROWS_FLAT_BEGINNING</b></dt> 
<dd>Places a pair of arrows side by side after the <b>XmSpinBox</b> children.</dd>
</dl>
<p>Positions for <b>XmARROWS_BEGINNING</b> and <b>XmARROWS_END</b> are dependent on the <b>VendorShell</b> resource <b>XmNlayoutDirection</b>. When layout direction is left-to-right, beginning arrows are positioned to the left of the children. When layout direction is right-to-left, beginning arrows are positioned to the right.</p>
<p>The actions of the arrows are determined by the <b>VendorShell</b> resource <b>XmNlayoutDirection</b>. For left-to-right layouts, the right arrow is the increment arrow and the left arrow is the decrement arrow. For right-to-left layouts, the right arrow is the decrement arrow and the left arrow is the increment arrow.</p>
<p>For a numeric type child, the increment arrow increases the displayed value by the incremental value up to the maximum. The decrement arrow decreases the displayed value by the given incremental value down to the minimum.</p>
<p>The increment arrow for a string type child moves toward the last entry of the array of compound strings (by increasing the SpinBox constraint resource <b>XmNposition</b>). The decrement arrow moves toward the first entry of the compound string array.</p>
<p>The programmer can also control the sensitivity of each arrow in the SpinBox. Sensitive arrows spin choices; insensitive arrows do not spin choices. Arrow sensitivity is set for the SpinBox widget by using the <b>XmNdefaultArrowSensitivity</b> resource, but it can be modified on a per child basis by using the <b>XmNarrowSensitivity</b> constraint resource.</p>
<p>SpinBox provides two callbacks to application programmers. (In addition, the callbacks of the SpinBox's children may be invoked.) Each of these callbacks receives a pointer to <b>XmSpinBoxCallbackStruct</b>. The <b>XmNmodifyVerifyCallback</b> procedures are called <i>before</i> a new choice is displayed. The <b>XmNvalueChangedCallback</b> procedures are called <i>after</i> a new choice is displayed.</p>
<p><b>XmNmodifyVerifyCallback</b> tells the application what the new position will be in the ring of choices. This callback can be used to make the SpinBox stop at the upper and lower limits or go to a different, nonconsecutive choice. The application allows the change in position by leaving the <i>doit</i> member set to True. The application can spin to a position other than the next consecutive position by leaving <i>doit</i> set to True and by changing the <i>position</i> member to the desired position. When <i>doit</i> is set to False by an application, there is no change in the choice displayed.</p>
<p>After a new choice is displayed, the <b>XmNvalueChangedCallback</b> procedure is called. The application can use this procedure to perform tasks when specific values are reached or when boundaries are crossed. For example, if the user spins from January back to December, the application could change to the previous year. If the user spins from December to January, the application could change to the next year.</p>
<p>SpinBox dimensions can be set using the Core resources <b>XmNheight</b> and <b>XmNwidth</b>. If dimensions are not specified, the SpinBox size is determined by the sizes of its arrows and children. The SpinBox will attempt to grow so that the arrows and all children are visible.</p>
<p>SpinBox uses the <b>XmQTaccessTextual</b> trait and holds the <b>XmQTnavigator</b> trait.</p> <h3>Classes</h3>
<p>SpinBox inherits behavior, resources, and traits from the <b>Core</b>, <b>Composite</b>, <b>Constraint</b>, and <b>XmManager</b> classes.</p>
<p>The class pointer is <b>xmSpinBoxWidgetClass</b>.</p>
<p>The class name is <b>XmSpinBox</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate whether the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>
<table> <tr> <td><b>XmSpinBox Resource</b></td> </tr> <tr> <td>Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNarrowLayout</td> <td>XmCArrowLayout</td> <td>unsigned char</td> <td>XmARROWS_BEGINNING</td> <td>CSG</td> </tr> <tr> <td>XmNarrowOrientation</td> <td>XmCArrowOrientation</td> <td>unsigned char</td> <td>XmARROWS_VERTICAL</td> <td>CSG</td> </tr> <tr> <td>XmNarrowSize</td> <td>XmCArrowSize</td> <td>Dimension</td> <td>16</td> <td>CSG</td> </tr> <tr> <td>XmNdefaultArrowSensitivity</td> <td>XmCDefaultArrowSensitivity</td> <td>unsigned char</td> <td>XmARROWS_SENSITIVE</td> <td>CSG</td> </tr> <tr> <td>XmNdetailShadowThickness</td> <td>XmCDetailShadowThickness</td> <td>Dimension</td> <td>2</td> <td>CSG</td> </tr> <tr> <td>XmNinitialDelay</td> <td>XmCInitialDelay</td> <td>unsigned int</td> <td>250 ms</td> <td>CSG</td> </tr> <tr> <td>XmNmarginHeight</td> <td>XmCMarginHeight</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNmarginWidth</td> <td>XmCMarginWidth</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNmodifyVerifyCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNrepeatDelay</td> <td>XmCRepeatDelay</td> <td>unsigned int</td> <td>200 ms</td> <td>CSG</td> </tr> <tr> <td>XmNspacing</td> <td>XmCSpacing</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNvalueChangedCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr>
</table>
<dl> 
<dt><b>XmNarrowLayout</b></dt> 
<dd>Specifies placement of the two arrows in the widget. Possible layouts are as follows:</dd>
</dl> <dl> 
<dt><b>XmARROWS_BEGINNING</b></dt> 
<dd>Places left and right arrows beside each other, before the child(ren). Positioning for this layout is dependent on the VendorShell resource <b>XmNlayoutDirection.</b></dd> 
<dt><b>XmARROWS_END</b></dt> 
<dd>Places left and right arrows beside each other, after the child(ren). Positioning for this layout is dependent on the VendorShell resource <b>XmNlayoutDirection</b>.</dd> 
<dt><b>XmARROWS_FLAT_BEGINNING</b></dt> 
<dd>Places a pair of arrows side by side before the <b>XmSpinBox</b> children. Positioning for this layout is dependent on the VendorShell resource <b>XmNlayoutDirection.</b></dd> 
<dt><b>XmARROWS_FLAT_END</b></dt> 
<dd>Places a pair of arrows side by side after the <b>XmSpinBox</b> children. Positioning for this layout is dependent on the VendorShell resource <b>XmNlayoutDirection.</b></dd> 
<dt><b>XmARROWS_SPLIT</b></dt> 
<dd>Places a left arrow on the left side and a right arrow on the right side of the child(ren).</dd>
</dl> <dl> 
<dt><b>XmNarrowSize</b></dt> 
<dd>Specifies both the width and height of the arrow in pixels.</dd> 
<dt><b>XmNdefaultArrowSensitivity</b></dt> 
<dd>Specifies the default sensitivity of the arrows in the widget. Insensitive arrows change color, cannot be depressed, and perform no action. (This resource may be overridden by the constraint resource <b>XmNarrowSensitivity</b> for individual traversable text children of the SpinBox.) Possible default sensitivity values are as follows:</dd>
</dl> <dl> 
<dt><b>XmARROWS_SENSITIVE</b></dt> 
<dd>Both arrows are sensitive.</dd> 
<dt><b>XmARROWS_DECREMENT_SENSITIVE</b></dt> 
<dd>Only the decrement arrow (as determined by <b>XmNlayoutDirection</b>) is sensitive. The increment arrow is insensitive.</dd> 
<dt><b>XmARROWS_INCREMENT_SENSITIVE</b></dt> 
<dd>Only the increment arrow (as determined by <b>XmNlayoutDirection</b>) is sensitive. The decrement arrow is insensitive.</dd> 
<dt><b>XmARROWS_INSENSITIVE</b></dt> 
<dd>Both arrows are insensitive.</dd>
</dl> <dl> 
<dt><b>XmNdetailShadowThickness</b></dt> 
<dd>Specifies the thickness of the inside arrow shadows. The default thickness is 2 pixels.</dd> 
<dt><b>XmNinitialDelay</b></dt> 
<dd>Specifies how long, in milliseconds, the mouse button must be held down before automatic spinning begins. In other words, when the user selects the increment or decrement arrow and keeps it depressed, this delay occurs before the choices start spinning. If <b>XmNinitialDelay</b> is 0, then <b>XmNrepeatDelay</b> is used as the initial delay.</dd> 
<dt><b>XmNmarginHeight</b></dt> 
<dd>Specifies the amount of blank space between the top edge of the SpinBox widget and the first item in each column, and the bottom edge of the SpinBox widget and the last item in each column.</dd> 
<dt><b>XmNmarginWidth</b></dt> 
<dd>Specifies the amount of blank space between the left edge of the SpinBox widget and the first item in each row, and the right edge of the SpinBox widget and the last item in each row.</dd> 
<dt><b>XmNmodifyVerifyCallback</b></dt> 
<dd>This callback is called before the SpinBox position changes (see the Constraint resource <b>XmNposition</b>). The application can use this callback to set the next position, change SpinBox resources, or cancel the impending action. For example, this callback can be used to stop the spinning just before wrapping at the upper and lower position boundaries. If the <i>doit</i> member is set to False, nothing happens. Otherwise the position changes. Reasons sent by the callback are <b>XmCR_SPIN_NEXT</b>, <b>XmCR_SPIN_PRIOR</b>, <b>XmCR_SPIN_FIRST</b>, or <b>XmCR_SPIN_LAST</b>.</dd> 
<dt><b>XmNrepeatDelay</b></dt> 
<dd>When the user selects and keeps an arrow button depressed by pressing and holding <b>&lt;Btn1&gt;</b>, spinning begins. After the time specified in <b>XmNinitialDelay</b> elapses, the SpinBox position changes automatically until the arrow button is released. The <b>XmNrepeatDelay</b> resource specifies the delay in milliseconds between each automatic change. If <b>XmNrepeatDelay</b> is set to 0 (zero), automatic spinning is turned off and <b>XmNinitialDelay</b> is ignored.</dd> 
<dt><b>XmNspacing</b></dt> 
<dd>Specifies the horizontal and vertical spacing between items contained within the SpinBox widget.</dd> 
<dt><b>XmNvalueChangedCallback</b></dt> 
<dd>This is called <i>n</i>+1 times for <i>n</i> SpinBox position changes (see the Constraint resource <b>XmNposition</b>). Reasons sent by the callback are <b>XmCR_OK</b>, <b>XmCR_SPIN_NEXT</b>, <b>XmCR_SPIN_PRIOR</b>, <b>XmCR_SPIN_FIRST</b>, or <b>XmCR_SPIN_LAST</b>. Other members are detailed in the callback structure description. <table> <tr> <td><b>XmSpinBox Constraint</b></td> </tr> <tr> <td>Resource Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNarrowSensitivity</td> <td>XmCArrowSensitivity</td> <td>unsigned char</td> <td>XmARROWS_DEFAULT_SENSITIVITY</td> <td>CSG</td> </tr> <tr> <td>XmNdecimalPoints</td> <td>XmCDecimalPoints</td> <td>short</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNincrementValue</td> <td>XmCIncrementValue</td> <td>int</td> <td>1</td> <td>CSG</td> </tr> <tr> <td>XmNmaximumValue</td> <td>XmCMaximumValue</td> <td>int</td> <td>10</td> <td>CSG</td> </tr> <tr> <td>XmNminimumValue</td> <td>XmCMinimumValue</td> <td>int</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNnumValues</td> <td>XmCNumValues</td> <td>int</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNposition</td> <td>XmCPosition</td> <td>int</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNpositionType</td> <td>XmCPositionType</td> <td>char</td> <td>XmPOSITION_VALUE</td> <td>CG</td> </tr> <tr> <td>XmNspinBoxChildType</td> <td>XmSpinBoxChildType</td> <td>unsigned char</td> <td>XmSTRING</td> <td>CG</td> </tr> <tr> <td>XmNvalues</td> <td>XmCValues</td> <td>XmStringTable</td> <td>NULL</td> <td>CSG</td> </tr> </table> </dd> 
<dt><b>XmNarrowSensitivity</b></dt> 
<dd>Specifies the sensitivity of the arrows for a SpinBox child. By using this resource in the definition of a SpinBox child, the application programmer can override the default SpinBox sensitivity (set by <b>XmNdefaultArrowSensitivity</b>) for a particular child. This allows each traversable child to have a different arrow sensitivity. The arrow sensitivity values are as follows:</dd>
</dl> <dl> 
<dt><b>XmARROWS_SENSITIVE</b></dt> 
<dd>Both arrows are sensitive.</dd> 
<dt><b>XmARROWS_DECREMENT_SENSITIVE</b></dt> 
<dd>Only the decrement arrow (as determined by <b>XmNlayoutDirection</b>) is sensitive.</dd> 
<dt><b>XmARROWS_INCREMENT_SENSITIVE</b></dt> 
<dd>Only the increment arrow (as determined by <b>XmNlayoutDirection</b>) is sensitive.</dd> 
<dt><b>XmARROWS_INSENSITIVE</b></dt> 
<dd>Both arrows are insensitive.</dd> 
<dt><b>XmARROWS_DEFAULT_SENSITIVITY</b></dt> 
<dd>Use the sensitivity specified in the <b>XmNdefaultArrowSensitivity</b> resource.</dd>
</dl> <dl> 
<dt><b>XmNdecimalPoints</b></dt> 
<dd>Specifies the number of decimal places used when displaying the value of a SpinBox numeric type child. If the number of decimal places specified is greater than the number of digits in a displayed value, the value is padded with 0 (zeros). For example, when <b>XmNinitialValue</b> is 1 and <b>XmNmaximumValue</b> is 1000 and <b>XmNdecimalPoints</b> is 3, the range of values displayed in the SpinBox is 0.001 to 1.000. This is used only when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>.</dd> 
<dt><b>XmNincrementValue</b></dt> 
<dd>Specifies the amount by which to increment or decrement a SpinBox numeric type child. This is used only when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>.</dd> 
<dt><b>XmNmaximumValue</b></dt> 
<dd>Specifies the highest possible value for a numeric SpinBox. This is used only when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>.</dd> 
<dt><b>XmNminimumValue</b></dt> 
<dd>Specifies the lowest possible value for a numeric SpinBox. This is used only when <b>XmNspinBoxChildType</b> is <b>XmNUMERIC</b>.</dd> 
<dt><b>XmNnumValues</b></dt> 
<dd>Specifies the number of strings in <b>XmNvalues</b>. The application must change this value when strings are added or removed from <b>XmNvalues</b>. This is used only when <b>XmNspinBoxChildType</b> is <b>XmSTRING</b>.</dd> 
<dt><b>XmNposition</b></dt> 
<dd>Specifies the position of the currently displayed item. The interpritation of <b>XmNposition</b> is dependent upon the value of the <b>XmNpositionType</b> resource.</dd> 
 
<dd>When <b>XmNpositionType</b> is <b>XmPOSITION_INDEX</b> the <b>XmNposition</b> value is interpreted as follows: For <b>XmSpinBox</b> children of type <b>XmNUMERIC</b>, the <b>XmNposition</b> resource is interpreted as an index into an array of items. The minimum allowable value for <b>XmNposition</b> is 0. The maximum allowable value for <b>XmNposition</b> is <b>(XmNmaximumValue-XmNminimumValue)/XmNincrementValue</b>. The value display by the <b>XmSpinBox</b> child is <b>XmNminimumValue+(XmNposition*XmNincrementValue)</b>. For <b>XmSpinBox</b> children of type <b>XmSTRING</b>, the <b>XmNposition</b> resource is interpreted as an index into an array of <b>XmNnumValues</b> items. The minimum allowable value for <b>XmNposition</b> is 0. The maximum allowable value for <b>XmNposition</b> is <b>XmNnumValues - 1</b>. The value displayed by the <b>XmSpinBox</b> is the <b>XmNposition</b>'th value in the <b>XmNvalues</b> array.</dd> 
 
<dd>When <b>XmNpositionType</b> is <b>XmPOSITION_VALUE</b> the <b>XmNposition</b> value is interpreted as follows:</dd> 
 
<dd>For <b>XmSpinBox</b> children of type <b>XmNUMERIC</b>, the <b>XmNposition</b> resource is interpreted as the actual value to be displayed. The minimum allowable value for <b>XmNposition</b> is <b>XmNminimumValue</b>. The maximum allowable value for <b>XmNposition</b> is <b>XmNmaximumValue</b>. The value displayed by the <b>XmSpinBox</b> child is <b>XmNposition</b>. For <b>XmSpinBox</b> children of type <b>XmSTRING</b>, the interpretation is the same for <b>XmPOSITION_VALUE</b> as for <b>XmPOSITION_INDEX</b>.</dd> 
 
<dd>Position values falling outside the specified range are invalid. When an application assigns a value to <b>XmNposition</b> which is less than the minimum, <b>XmNposition</b> is set to the minimum and an error message is displayed. When an application assigns a value to <b>XmNposition</b> which is greater than the maximum, <b>XmNposition</b> is set to the maximum and an error message is displayed.</dd> 
<dt><b>XmNpositionType</b></dt> 
<dd>Specifies how values the <b>XmNposition</b> resource are to be interpreted. Valid values include <b>XmPOSITION_INDEX</b> and <b>XmPOSITION_VALUE</b>.</dd> 
<dt><b>XmNspinBoxChildType</b></dt> 
<dd>Specifies the type of data displayed in the child:</dd>
</dl> <dl> 
<dt><b>XmNUMERIC</b></dt> 
<dd>The SpinBox choice range is defined by numeric minimum, maximum, and incremental values.</dd> 
<dt><b>XmSTRING</b></dt> 
<dd>The SpinBox choices are alphanumeric.</dd>
</dl> <dl> 
<dt><b>XmNvalues</b></dt> 
<dd>Specifies the array of <b>XmString</b>s to be displayed in a SpinBox string type child. The application must change <b>XmNnumValues</b> when strings are added to or removed from <b>XmNvalues</b>. This is used only when <b>XmNspinBoxChildType</b> is <b>XmSTRING</b>.</dd>
</dl> <h3>Inherited Resources</h3>
<p>SpinBox inherits behavior and resources from the superclasses described in the following tables. For a complete description of each resource, refer to the reference page for that superclass.</p>
<table> <tr> <td><b>XmManager Resource</b></td> </tr> <tr> <td>Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNbottomShadowColor</td> <td>XmCBottomShadowColor</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNbottomShadowPixmap</td> <td>XmCBottomShadowPixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td>XmNforeground</td> <td>XmCForeground</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNhelpCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNhighlightColor</td> <td>XmCHighlightColor</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNhighlightPixmap</td> <td>XmCHighlightPixmap</td> <td>Pixmap</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNinitialFocus</td> <td>XmCInitialFocus</td> <td>Widget</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNlayoutDirection</td> <td>XmCLayoutDirection</td> <td>XmDirection</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNnavigationType</td> <td>XmCNavigationType</td> <td>XmNavigationType</td> <td>XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td>XmNpopupHandlerCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNshadowThickness</td> <td>XmCShadowThickness</td> <td>Dimension</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNstringDirection</td> <td>XmCStringDirection</td> <td>XmStringDirection</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNtopShadowColor</td> <td>XmCTopShadowColor</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNtopShadowPixmap</td> <td>XmCTopShadowPixmap</td> <td>Pixmap</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNtraversalOn</td> <td>XmCTraversalOn</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNunitType</td> <td>XmCUnitType</td> <td>unsigned char</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNuserData</td> <td>XmCUserData</td> <td>XtPointer</td> <td>NULL</td> <td>CSG</td> </tr>
</table>
<table> <tr> <td><b>Composite Resource</b></td> </tr> <tr> <td>Set</td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNchildren</td> <td>XmCReadOnly</td> <td>WidgetList</td> <td>NULL</td> <td>G</td> </tr> <tr> <td>XmNinsertPosition</td> <td>XmCInsertPosition</td> <td>XtOrderProc</td> <td>NULL</td> <td>CSG</td> </tr> <tr> <td>XmNnumChildren</td> <td>XmCReadOnly</td> <td>Cardinal</td> <td>0</td> <td>G</td> </tr>
</table>
<table> <tr> <td><b>Core Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNaccelerators</td> <td>XmCAccelerators</td> <td>XtAccelerators</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNancestorSensitive</td> <td>XmCSensitive</td> <td>Boolean</td> <td>dynamic</td> <td>G</td> </tr> <tr> <td>XmNbackground</td> <td>XmCBackground</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNbackgroundPixmap</td> <td>XmCPixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td>XmNborderColor</td> <td>XmCBorderColor</td> <td>Pixel</td> <td>XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td>XmNborderPixmap</td> <td>XmCPixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td>XmNborderWidth</td> <td>XmCBorderWidth</td> <td>Dimension</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNcolormap</td> <td>XmCColormap</td> <td>Colormap</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNdepth</td> <td>XmCDepth</td> <td>int</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNdestroyCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNheight</td> <td>XmCHeight</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNinitialResourcesPersistent</td> <td>XmCInitialResourcesPersistent</td> <td>Boolean</td> <td>True</td> <td>C</td> </tr> <tr> <td>XmNmappedWhenManaged</td> <td>XmCMappedWhenManaged</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNscreen</td> <td>XmCScreen</td> <td>Screen *</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNsensitive</td> <td>XmCSensitive</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNtranslations</td> <td>XmCTranslations</td> <td>XtTranslations</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNwidth</td> <td>XmCWidth</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNx</td> <td>XmCPosition</td> <td>Position</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNy</td> <td>XmCPosition</td> <td>Position</td> <td>0</td> <td>CSG</td> </tr>
</table> <h3>Callback</h3>
<p>A pointer to the following structure is passed to each callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
        Widget <i>widget</i>;
        Boolean <i>doit</i>;
        int <i>position</i>;
        XmString <i>value</i>;
        Boolean <i>crossed_boundary</i>;
} XmSpinBoxCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked. Reasons may be the following:</dd>
</dl> <dl> 
<dt><b>XmCR_OK</b></dt> 
<dd>Spinning has stopped because the SpinBox arrow has been disarmed. <b>XmCR_OK</b> is either the last or only call.</dd> 
<dt><b>XmCR_SPIN_NEXT</b></dt> 
<dd>The increment arrow has been armed and position is increasing. Further callbacks will come. For a numeric type child, the values displayed are approaching the maximum. For a string SpinBox, the values displayed are approaching the last entry in the array of <b>XmString</b> s.</dd> 
<dt><b>XmCR_SPIN_PRIOR</b></dt> 
<dd>The decrement arrow has been armed and position is decreasing. Further callbacks will come. For a numeric type child, the values displayed are approaching the minimum. For a string type child, the values displayed are approaching the first entry in the array of <b>XmString</b>s.</dd> 
<dt><b>XmCR_SPIN_FIRST</b></dt> 
<dd>The begin data (<b>&lt;osfBeginData&gt;</b>) key sequence has been pressed. The SpinBox is at its first position, displaying the lowest value or the first entry in the array of <b>XmString</b>s.</dd> 
<dt><b>XmCR_SPIN_LAST</b></dt> 
<dd>The end data (<b>&lt;osfEndData&gt;</b>) key sequence has been pressed. The SpinBox is at its last position, displaying the highest value or the last entry in the array of <b>XmString</b>s.</dd>
</dl> <dl> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered this callback.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies the child widget affected by this callback.</dd> 
<dt><i>doit</i></dt> 
<dd>When the callback is <b>XmNmodifyVerifyCallback</b>, <i>doit</i> indicates whether or not an action will be performed before the SpinBox position changes. If the callback leaves <i>doit</i> set to True (the default), the spinning action is performed. If the callback sets <i>doit</i> to False, the spinning action is not performed. When the callback is <b>XmNvalueChangedCallback</b>, <i>doit</i> is ignored.</dd> 
<dt><i>position</i></dt> 
<dd>Specifies the next value of the SpinBox position (same as <b>XmNposition</b>). This is an output field for the <b>XmNmodifyVerifyCallback</b>, which may change the next position as dictated by the needs of an application.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the new <b>XmString</b> value in the text child widget. The user program must copy this string if it is to be used outside the callback routine.</dd> 
<dt><i>crossed_boundary</i></dt> 
<dd>Specifies whether or not the SpinBox has crossed the upper or lower boundary (the last or first compound string, or the maximum or minimum value). The <i>crossed_boundary</i> value is True if the SpinBox has just crossed a boundary, and False if it has not.</dd>
</dl> <h3>Translations</h3>
<p>The <b>XmSpinBox</b> translations are as follows:</p>
<p>The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>SpinBArm()</dd> 
<dt><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>SpinBDisarm()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b> :</dt> 
<dd>SpinBPrior()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b> :</dt> 
<dd>SpinBNext()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b> :</dt> 
<dd>SpinBLeft()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b> :</dt> 
<dd>SpinBRight()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBeginData&gt;</b> :</dt> 
<dd>SpinBFirst()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfEndData&gt;</b> :</dt> 
<dd>SpinBLast()</dd>
</dl> <h3>Accelerators</h3>
<p>The <b>XmNaccelerators</b> resource of a SpinBox are added to each traversable text child. The default <b>XmNaccelerators</b> are defined in the following list. The bindings for <b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b> and <b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b> cannot be changed.</p>
<dl> 
<dt><b>&lt;Key&gt;</b> <b>&lt;osfUp&gt;</b>:</dt> 
<dd>SpinBPrior()</dd> 
<dt><b>&lt;Key&gt;</b> <b>&lt;osfDown&gt;</b>:</dt> 
<dd>SpinBNext()</dd> 
<dt><b>&lt;KeyUp&gt;</b> <b>&lt;osfUp&gt;</b>:</dt> 
<dd>SpinBDisarm()</dd> 
<dt><b>&lt;KeyUp&gt;</b> <b>&lt;osfDown&gt;</b>:</dt> 
<dd>SpinBDisarm()</dd> 
<dt><b>&lt;Key&gt;</b> <b>&lt;osfLeft&gt;</b>:</dt> 
<dd>SpinBLeft()</dd> 
<dt><b>&lt;Key&gt;</b> <b>&lt;osfRight&gt;</b>:</dt> 
<dd>SpinBRight()</dd> 
<dt><b>&lt;KeyUp&gt;</b> <b>&lt;osfLeft&gt;</b>:</dt> 
<dd>SpinBDisarm()</dd> 
<dt><b>&lt;KeyUp&gt;</b> <b>&lt;osfRight&gt;</b>:</dt> 
<dd>SpinBDisarm()</dd> 
<dt><b>&lt;Key&gt;</b> <b>&lt;osfBeginData&gt;</b>:</dt> 
<dd>SpinBFirst()</dd> 
<dt><b>&lt;Key&gt;</b> <b>&lt;osfEndData&gt;</b>:</dt> 
<dd>SpinBLast()</dd>
</dl> <h3>Action Routines</h3>
<p>The <b>XmSpinBox</b> action routines are as follows:</p>
<dl> 
<dt>SpinBArm():</dt> 
<dd>Visually arms the SpinBox by drawing the armed arrow so that it appears to be depressed. This action is initiated when the user presses <b>&lt;Btn1&gt;</b> while the pointer is within the boundaries of either the increment or decrement arrow. The arrow remains visually armed as long as <b>&lt;Btn1&gt;</b> remains depressed.</dd> 
 
<dd>If the time period specified by <b>XmNrepeatDelay</b> is not greater than zero milliseconds, nothing else happens while <b>&lt;Btn1&gt;</b> remains depressed.</dd> 
 
<dd>If the time period specified by <b>XmNrepeatDelay</b> is greater than zero milliseconds, and the arrow is disarmed before the time period specified by <b>XmNinitialDelay</b> has elapsed, nothing else happens in this action.</dd> 
 
<dd>If the time period specified by <b>XmNrepeatDelay</b> is greater than zero milliseconds, and the arrow is still armed after the time period specified by <b>XmNinitialDelay</b> has elapsed, the following occurs:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure, <b>XmSpinBoxCallbackStruct</b>, is set to <b>XmCR_SPIN_NEXT</b> if the increment arrow is armed, or to <b>XmCR_SPIN_PRIOR</b> if the decrement arrow is armed.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the next position.</dd> 
<dt> •</dt> 
<dd>The <i>doit</i> member is set to True.</dd> 
<dt> •</dt> 
<dd><b>XmNmodifyVerifyCallback</b>, if it exists, is invoked. The application may change the value of <i>position</i> and <i>doit</i>. If the application sets <i>doit</i> to False, nothing else happens until the <b>XmNrepeatDelay</b> period has elapsed, or until <b>&lt;Btn1&gt;</b> is released.</dd>
<dd>If <i>doit</i> remains set to True, the following occurs:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The value of <b>XmNposition</b> is changed to the value of <i>position</i> in the SpinBox callback structure.</dd> 
<dt> •</dt> 
<dd>The text corresponding to the new position is displayed in the traversable text child that currently has focus.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_SPIN_NEXT</b> if the increment arrow is armed, or <b>XmCR_SPIN_PRIOR</b> if the decrement arrow is armed.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called. SpinBox ignores any changes to <i>position</i> or <i>doit</i> members made by <b>XmNvalueChangedCallback</b>.</dd>
</dl> <dl> 
 
<dd>These events are repeated each time the <b>XmNrepeatDelay</b> period elapses and the arrow remains armed.</dd> 
<dt>SpinBDisarm():</dt> 
<dd>Visually disarms the SpinBox by drawing the previously armed arrow so that it no longer appears to be depressed.</dd> 
 
<dd>If the time period specified by <b>XmNrepeatDelay</b> is not greater than zero milliseconds, or the time period specified by <b>XmNinitialDelay</b> has not elapsed, the following then occurs:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure, <b>XmSpinBoxCallbackStruct</b>, is set to <b>XmCR_SPIN_NEXT</b> if the increment arrow is armed, or to <b>XmCR_SPIN_PRIOR</b> if the decrement arrow is armed.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the next position.</dd> 
<dt> •</dt> 
<dd>The <i>doit</i> member is set to True.</dd> 
<dt> •</dt> 
<dd>The <b>XmNmodifyVerifyCallback</b>, if there is one, is invoked. The application may change the value of <i>position</i> and <i>doit</i>. If the application sets <i>doit</i> to False, nothing else happens until the <b>XmNrepeatDelay</b> period has elapsed, or until <b>&lt;Btn1&gt;</b> is released.</dd>
<dd>If <i>doit</i> remains set to True, the following occurs:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The value of <b>XmNposition</b> is changed to the value of <i>position</i> in the SpinBox callback structure.</dd> 
<dt> •</dt> 
<dd>The text corresponding to the new position is displayed in the traversable text child that currently has focus.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_SPIN_NEXT</b> if the increment arrow is armed, or <b>XmCR_SPIN_PRIOR</b> if the decrement arrow is armed.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called. SpinBox ignores any changes to <i>position</i> or <i>doit</i> members made by an <b>XmNvalueChangedCallback</b>.</dd>
<dd>If an <b>XmNvalueChangedCallback</b> procedure is issued after the button has been armed, regardless of the value of <b>XmNrepeatDelay</b> or whether the <b>XmNinitialDelay</b> has expired:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_OK</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called.</dd>
</dl> <dl> 
<dt>SpinBFirst():</dt> 
<dd>The following occurs:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure, <b>XmSpinBoxCallbackStruct</b>, is set to <b>XmCR_SPIN_FIRST</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the first (0) position.</dd> 
<dt> •</dt> 
<dd>The <i>doit</i> member is set to True.</dd> 
<dt> •</dt> 
<dd><b>XmNmodifyVerifyCallback</b>, if it exists, is invoked. The application may change the value of <i>position</i> and <i>doit</i>. If the application sets <i>doit</i> to False, nothing else happens until the <b>XmNrepeatDelay</b> period has elapsed, or until <b>&lt;Btn1&gt;</b> is released.</dd>
<dd>If <i>doit</i> remains set to True, the following occurs:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The value of <b>XmNposition</b> is changed to the value of <i>position</i> in the SpinBox callback structure.</dd> 
<dt> •</dt> 
<dd>The text corresponding to the new position is displayed in the traversable text child that currently has focus.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_SPIN_FIRST</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_OK</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) <b>XmNposition</b> value.</dd> 
<dt> •</dt> 
<dd>The <b>XmNvalueChangedCallback</b> is called again. SpinBox ignores any changes to <i>position</i> or <i>doit</i> members made by <b>XmNvalueChangedCallback</b>.</dd>
</dl> <dl> 
<dt>SpinBLast():</dt> 
<dd>The following occurs:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure, <b>XmSpinBoxCallbackStruct</b>, is set to <b>XmCR_SPIN_LAST</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the last position.</dd> 
<dt> •</dt> 
<dd>The <i>doit</i> member is set to True.</dd> 
<dt> •</dt> 
<dd><b>XmNmodifyVerifyCallback</b>, if it exists, is invoked. The application may change the value of <i>position</i> and <i>doit</i>. If the application sets <i>doit</i> to False, nothing else happens until the <b>XmNrepeatDelay</b> period has elapsed, or until <b>&lt;Btn1&gt;</b> is released.</dd>
<dd>If <i>doit</i> remains set to True, the following occurs:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The value of <b>XmNposition</b> is changed to the value of <i>position</i> in the SpinBox callback structure.</dd> 
<dt> •</dt> 
<dd>The text corresponding to the new position is displayed in the traversable text child that currently has focus.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_SPIN_LAST</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_OK</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b> is called again. SpinBox ignores any changes to the <i>position</i> or <i>doit</i> members made by <b>XmNvalueChangedCallback</b>.</dd>
</dl> <dl> 
<dt>SpinBLeft():</dt> 
<dd>If the VendorShell resource <b>XmNlayoutDirection</b> is left-to-right, the <b>SpinBPrior</b> action is invoked. Otherwise, the <b>SpinBNext</b> action is invoked.</dd> 
<dt>SpinBNext():</dt> 
<dd>Visually arms the SpinBox by drawing the increment arrow so that it appears to be depressed. The following occurs:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure, <b>XmSpinBoxCallbackStruct</b>, is set to <b>XmCR_SPIN_NEXT</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the next position.</dd> 
<dt> •</dt> 
<dd>The <i>doit</i> member is set to True.</dd> 
<dt> •</dt> 
<dd><b>XmNmodifyVerifyCallback</b>, if it exists, is invoked. The application may change the value of <i>position</i> and <i>doit</i>. If the application sets <i>doit</i> to False, nothing else happens until the <b>XmNrepeatDelay</b> period has elapsed, or until <b>&lt;Btn1&gt;</b> is released.</dd>
<dd>If <i>doit</i> remains set to True, the following occurs:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The value of <b>XmNposition</b> is changed to the value of <i>position</i> in the SpinBox callback structure.</dd> 
<dt> •</dt> 
<dd>The text corresponding to the new position is displayed in the traversable text child that currently has focus.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_SPIN_NEXT</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_OK</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd>The <b>XmNvalueChangedCallback</b> is called again. SpinBox ignores any changes to <i>position</i> or <i>doit</i> members made by <b>XmNvalueChangedCallback</b>.</dd>
</dl> <dl> 
<dt>SpinBPrior():</dt> 
<dd>Visually arms the SpinBox by drawing the decrement arrow so that it appears to be depressed. The following occurs:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure, <b>XmSpinBoxCallbackStruct</b>, is set to <b>XmCR_SPIN_PRIOR</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the next position.</dd> 
<dt> •</dt> 
<dd>The <i>doit</i> member is set to True.</dd> 
<dt> •</dt> 
<dd><b>XmNmodifyVerifyCallback</b>, if it exists, is invoked. The application may change the value of <i>position</i> and <i>doit</i>. If the application sets <i>doit</i> to False, nothing else happens until the <b>XmNrepeatDelay</b> period has elapsed, or until <b>&lt;Btn1&gt;</b> is released.</dd>
<dd>If <i>doit</i> remains set to True, the following occurs:</dd></dl> <dl> 
<dt> •</dt> 
<dd>The value of <b>XmNposition</b> is changed to the value of <i>position</i> in the SpinBox callback structure.</dd> 
<dt> •</dt> 
<dd>The text corresponding to the new position is displayed in the traversable text child that currently has focus.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_SPIN_PRIOR</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b>, if it exists, is called.</dd> 
<dt> •</dt> 
<dd>The <i>reason</i> member of the SpinBox callback structure is set to <b>XmCR_OK</b>.</dd> 
<dt> •</dt> 
<dd>The <i>position</i> member is set to the current (new) value of <b>XmNposition</b>.</dd> 
<dt> •</dt> 
<dd><b>XmNvalueChangedCallback</b> is called again. SpinBox ignores any changes to <i>position</i> or <i>doit</i> members made by <b>XmNvalueChangedCallback</b>.</dd>
</dl> <dl> 
<dt>SpinBRight():</dt> 
<dd>If the VendorShell resource <b>XmNlayoutDirection</b> is left-to-right, the <b>SpinBNext</b> action is invoked. Otherwise, the <b>SpinBPrior</b> action is invoked.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-constraint/">Constraint</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatespinbox/">XmCreateSpinBox</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatespinbox/">XmVaCreateSpinBox</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedspinbox/">XmVaCreateManagedSpinBox</a></b>(3).</p>
