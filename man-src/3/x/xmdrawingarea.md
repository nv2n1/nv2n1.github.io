---
title: "xmdrawingarea(3)"
name: "xmdrawingarea"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdrawingarea/"
description: "XmDrawingArea – The DrawingArea widget class \"XmDrawingArea\" \"widget class\" \"DrawingArea\""
---

<p><b>XmDrawingArea</b> – The DrawingArea widget class &quot;XmDrawingArea&quot; &quot;widget class&quot; &quot;DrawingArea&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DrawingA.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>DrawingArea is an empty widget that is easily adaptable to a variety of purposes. It does no drawing and defines no behavior except for invoking callbacks. Callbacks notify the application when graphics need to be drawn (exposure events or widget resize) and when the widget receives input from the keyboard or mouse.</p>
<p>Applications are responsible for defining appearance and behavior as needed in response to DrawingArea callbacks.</p>
<p>DrawingArea is also a composite widget and subclass of <b>XmManager</b> that supports minimal geometry management for multiple widget or gadget children.</p>
<p>DrawingArea uses the <b>XmNinitialFocus</b> resource of <b>XmManager</b> to define whether or not DrawingArea will receive focus when it is traversed to, even if it has traversable children. If <b>XmNinitialFocus</b> is NULL, DrawingArea receives focus only if it does not have any traversable children. If <b>XmNinitialFocus</b> is not NULL, then DrawingArea receives focus when traversed to. In the latter case, the application first needs to be able to realize that the DrawingArea will receive focus, then, as appropriate, needs to either call the <b>XmProcessTraversal</b> function for the desired child, or to navigate across the private DrawingArea graphics objects.</p>
<p>The following resources are not currently used by the DrawingArea widget: <b>XmNshadowThickness</b>, <b>XmNtopShadowPixmap</b>, <b>XmNbottomShadowPixmap</b>, <b>XmNtopShadowColor</b>, and <b>XmNbottomShadowColor</b></p> <h3>Data Transfer Behavior</h3>
<p>DrawingArea has no widget class conversion or destination procedure. Subclasses and the <b>XmNconvertCallback</b> procedures are responsible for any conversion of selections. Subclasses and the <b>XmNdestinationCallback</b> procedures are responsible for any data transfers to the widget.</p> <h3>Classes</h3>
<p>DrawingArea inherits behavior and resources from the <b>Core</b>, <b>Composite</b>, <b>Constraint</b>, and <b>XmManager</b> classes.</p>
<p>The class pointer is <b>xmDrawingAreaWidgetClass</b>.</p>
<p>The class name is <b>XmDrawingArea</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmDrawingArea Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNconvertCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestinationCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNexposeCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinputCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginHeight</td> <td style="border-right-style: solid;">XmCMarginHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">10</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginWidth</td> <td style="border-right-style: solid;">XmCMarginWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">10</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNresizeCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNresizePolicy</td> <td style="border-right-style: solid;">XmCResizePolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmRESIZE_ANY</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNconvertCallback</b></dt> 
<dd>Specifies a list of callbacks called when the DrawingArea is asked to convert a selection. The type of the structure whose address is passed to these callbacks is <b>XmConvertCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNdestinationCallback</b></dt> 
<dd>Specifies a list of callbacks called when the DrawingArea is the destination of a transfer operation. The type of the structure whose address is passed to these callbacks is <b>XmDestinationCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNexposeCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when DrawingArea receives an exposure event. The callback reason is <b>XmCR_EXPOSE</b>. The callback structure also includes the exposure event.</dd> 
 
<dd>The default bit gravity for Manager windows is <b>NorthWestGravity</b>. This may cause the <b>XmNexposeCallback</b> procedures not to be invoked when the DrawingArea window is made smaller.</dd> 
<dt><b>XmNinputCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when the DrawingArea receives a keyboard or mouse event (key or button, up or down). The callback reason is <b>XmCR_INPUT</b>. The callback structure also includes the input event.</dd> 
<dt><b>XmNmarginHeight</b></dt> 
<dd>Specifies the minimum spacing in pixels between the top or bottom edge of DrawingArea and any child widget.</dd> 
<dt><b>XmNmarginWidth</b></dt> 
<dd>Specifies the minimum spacing in pixels between the left or right edge of DrawingArea and any child widget.</dd> 
<dt><b>XmNresizeCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when the DrawingArea is resized. The callback reason is <b>XmCR_RESIZE</b>.</dd> 
<dt><b>XmNresizePolicy</b></dt> 
<dd>Controls the policy for resizing DrawingArea widgets. Possible values include <b>XmRESIZE_NONE</b> (fixed size), <b>XmRESIZE_ANY</b> (shrink or grow as needed), and <b>XmRESIZE_GROW</b> (grow only).</dd>
</dl> <h3>Inherited Resources</h3>
<p>DrawingArea inherits behavior and resources from the following superclasses. For a complete description of each resource, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmManager Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialFocus</td> <td style="border-right-style: solid;">XmCInitialFocus</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpopupHandlerCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNstringDirection</td> <td style="border-right-style: solid;">XmCStringDirection</td> <td style="border-right-style: solid;">XmStringDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Composite Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNchildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">WidgetList</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinsertPosition</td> <td style="border-right-style: solid;">XmCInsertPosition</td> <td style="border-right-style: solid;">XtOrderProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumChildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen *</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to the <b>XmNexposeCallback</b>, <b>XmNinputCallback</b>, and <b>XmNresizeCallback</b> procedures:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
        Window <i>window</i>;
} XmDrawingAreaCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. This is NULL for the <b>XmNresizeCallback</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Is set to the widget window.</dd>
</dl>
<p>A pointer to the following structure is passed to the <b>XmNconvertCallback</b> procedures:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Atom <i>selection</i>;
        Atom <i>target</i>;
        XtPointer <i>source_data</i>;
        XtPointer <i>location_data</i>;
        int <i>flags</i>;
        XtPointer <i>parm</i>;
        int <i>parm_format</i>;
        unsigned long <i>parm_length</i>;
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
<dd>Contains information about the location of data to be converted. If the value is NULL, the data to be transferred consists of the widget's current selection.</dd> 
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
<dd>An IN/OUT parameter that contains any data that the callback procedure produces as a result of the conversion. The initial value is NULL. If the callback procedure sets this member, it must ensure that the <i>type</i>, <i>format</i>, and <i>length</i> members correspond to the data in <i>value</i>. The callback procedure is responsible for allocating, but not for freeing, memory when it sets this member.</dd> 
<dt><i>type</i></dt> 
<dd>An IN/OUT parameter that indicates the type of the data in the <i>value</i> member. The initial value is <b>INTEGER</b>.</dd> 
<dt><i>format</i></dt> 
<dd>An IN/OUT parameter that specifies whether the data in <i>value</i> should be viewed as a list of <i>char</i>, <i>short</i>, or <i>long</i> quantities. The initial value is 8. The callback procedure can set this member to 8 (for a list of <i>char</i>), 16 (for a list of <i>short</i>), or 32 (for a list of <i>long</i>).</dd> 
<dt><i>length</i></dt> 
<dd>An IN/OUT member that specifies the number of elements of data in <i>value</i>, where each element has the size symbolized by <i>format</i>. The initial value is 0.</dd>
</dl>
<p>A pointer to the following callback structure is passed to the <b>XmNdestinationCallback</b> procedures:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Atom <i>selection</i>;
        XtEnum <i>operation</i>;
        int <i>flags</i>;
        XtPointer <i>transfer_id</i>;
        XtPointer <i>destination_data</i>;
        XtPointer <i>location_data</i>;
        Time <i>time</i>;
} XmDestinationCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>selection</i></dt> 
<dd>Indicates the selection for which data transfer is being requested. Possible values are <b>CLIPBOARD</b>, <b>PRIMARY</b>, <b>SECONDARY</b>, and <b>_MOTIF_DROP</b>.</dd> 
<dt><i>operation</i></dt> 
<dd>Indicates the type of transfer operation requested.</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>When the selection is <b>PRIMARY</b>, possible values are <b>XmMOVE</b>, <b>XmCOPY</b>, and <b>XmLINK</b>.</dd> 
<dt> •</dt> 
<dd>When the selection is <b>SECONDARY</b> or <b>CLIPBOARD</b>, possible values are <b>XmCOPY</b> and <b>XmLINK</b>.</dd> 
<dt> •</dt> 
<dd>When the selection is <b>_MOTIF_DROP</b>, possible values are <b>XmMOVE</b>, <b>XmCOPY</b>, <b>XmLINK</b>, and <b>XmOTHER</b>. A value of <b>XmOTHER</b> means that the callback procedure must get further information from the <b>XmDropProcCallbackStruct</b> in the <i>destination_data</i> member.</dd>
</dl> <dl> 
<dt><i>flags</i></dt> 
<dd>Indicates whether or not the destination widget is also the source of the data to be transferred. Following are the possible values:</dd>
</dl> <dl> 
<dt><b>XmCONVERTING_NONE</b></dt> 
<dd>The destination widget is not the source of the data to be transferred.</dd> 
<dt><b>XmCONVERTING_SAME</b></dt> 
<dd>The destination widget is the source of the data to be transferred.</dd>
</dl> <dl> 
<dt><b>transfer_id</b></dt> 
<dd>Serves as a unique ID to identify the transfer transaction.</dd> 
<dt><i>destination_data</i></dt> 
<dd>Contains information about the destination. When the selection is <b>_MOTIF_DROP</b>, the callback procedures are called by the drop site's <b>XmNdropProc</b>, and <i>destination_data</i> is a pointer to the <b>XmDropProcCallbackStruct</b> passed to the <b>XmNdropProc</b> procedure. When the selection is <b>SECONDARY</b>, <i>destination_data</i> is an Atom representing a target recommended by the selection owner for use in converting the selection. Otherwise, <i>destination_data</i> is NULL.</dd> 
<dt><b>location_data</b></dt> 
<dd>Contains information about the location where data is to be transferred. The value is always NULL when the selection is <b>SECONDARY</b> or <b>CLIPBOARD</b>. If the value is NULL, the data is to be inserted at the widget's cursor position. <b>location_data</b> is only valid for the duration of a transfer. Once <b>XmTransferDone</b> procedures start to be called, <b>location_data</b> will no longer be stable.</dd> 
<dt><i>time</i></dt> 
<dd>Indicates the time when the transfer operation began.</dd>
</dl> <h3>Translations</h3>
<p>XmDrawingArea inherits translations from XmManager. Before calling the XmManager actions, all events in the inherited translations except <b>&lt;BtnMotion&gt;</b>, <b>&lt;EnterWindow&gt;</b>, <b>&lt;LeaveWindow&gt;</b>, <b>&lt;FocusIn&gt;</b>, and <b>&lt;FocusOut&gt;</b> also call the DrawingAreaInput() action.</p>
<p>XmDrawingArea has the following additional translations. The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>&lt;BtnDown&gt;</b>:</dt> 
<dd>DrawingAreaInput()</dd> 
<dt><b>&lt;BtnUp&gt;</b>:</dt> 
<dd>DrawingAreaInput()</dd> 
<dt><b>&lt;KeyDown&gt;</b>:</dt> 
<dd>DrawingAreaInput() ManagerGadgetKeyInput()</dd> 
<dt><b>&lt;KeyUp&gt;</b>:</dt> 
<dd>DrawingAreaInput()</dd>
</dl> <h3>Action Routines</h3>
<p>The <b>XmDrawingArea</b> action routines are</p>
<dl> 
<dt>DrawingAreaInput():</dt> 
<dd>Unless the event takes place in a gadget, calls the callbacks for <b>XmNinputCallback</b></dd> 
<dt>ManagerGadgetKeyInput():</dt> 
<dd>Causes the current gadget to process a keyboard event</dd>
</dl> <h3>Additional Behavior</h3>
<p>The XmDrawingArea widget has the following additional behavior:</p>
<dl> 
<dt><b>&lt;Expose&gt;</b>:</dt> 
<dd>Calls the callbacks for <b>XmNexposeCallback</b></dd> 
<dt><b>&lt;Widget Resize&gt;</b>:</dt> 
<dd>Calls the callbacks for <b>XmNresizeCallback</b></dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-constraint/">Constraint</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatedrawingarea/">XmCreateDrawingArea</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatedrawingarea/">XmVaCreateDrawingArea</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanageddrawingarea/">XmVaCreateManagedDrawingArea</a></b>(3).</p>
