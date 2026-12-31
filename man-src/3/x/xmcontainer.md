---
title: "xmcontainer(3)"
name: "xmcontainer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcontainer/"
description: "XmContainer – The Container widget class \"XmContainer\" \"container\" \"Container\""
---

<p><b>XmContainer</b> – The Container widget class &quot;XmContainer&quot; &quot;container&quot; &quot;Container&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Container.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Container manages child widgets that have the <b>ContainerItem</b> trait. These child widgets can be viewed in several different layout formats, selected using different selection types and techniques, and directly manipulated by the user.</p>
<p>Three different formats or views are supported by the Container. They are specified via the <b>XmNentryViewType</b> resource:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmLARGE_ICON</b></dd> 
<dt> •</dt> 
<dd><b>XmSMALL_ICON</b></dd> 
<dt> •</dt> 
<dd><b>XmANY_ICON</b></dd>
</dl>
<p>Three different layout types are supported by the Container. They are specified by the <b>XmNlayoutType</b> resource:</p>
<dl> 
<dt> •</dt> 
<dd><b>XmSPATIAL</b></dd> 
<dt> •</dt> 
<dd><b>XmOUTLINE</b></dd> 
<dt> •</dt> 
<dd><b>XmDETAIL</b></dd>
</dl>
<p>In the <b>XmSPATIAL</b> layout type, several other resources (<b>XmNspatialStyle</b>, <b>XmNspatialIncludeModel</b>, <b>XmNspatialSnapModel</b>) control the positioning of the items within the Container; an application programmer can specify these resources so that the Container strictly enforces the position of each item or so that the Container positions items according to constraint resources specified for each item. The user, however, can alter the position of an item in the <b>XmSPATIAL</b> layout type within the Container by direct manipulation; for example, by pressing <b>BTransfer</b> over the item and then dragging and releasing <b>BTransfer</b> over some location within the Container.</p>
<p>In the <b>XmOUTLINE</b> layout type, the Container controls the positioning of the items. Items within the Container can have parent-child relationships between them. Each item's <b>XmNentryParent</b> resource can specify another item in the same Container as its parent; items with a non-NULL value for <b>XmNentryParent</b> can only be displayed in the <b>XmOUTLINE</b> layout type. In the <b>XmOUTLINE</b> layout type, items are positioned in a tree configuration with connecting lines drawn to illustrate the relationships. Items are positioned top to bottom in the order specified by <b>XmNpositionIndex</b> within their parent. Container positions a PushButton next to each item that has a parent relationship to other items. The PushButton contains a pixmap to illustrate whether the child items are shown or not; the user can activate the PushButton to toggle between showing or hiding the child items. Direct manipulation to alter the position of the item is not supported in the <b>XmOUTLINE</b> layout type. Note that the <b>XmNtraversalOn</b> resource of the PushButtons created by Container are set to False.</p>
<p>The <b>XmDETAIL</b> layout type is the same as <b>XmOUTLINE</b>, except that each item can also display additional information as rows in columns with column headers specified in the <b>XmNdetailColumnHeading</b> resources. In each item row, the item's detail information (see the reference page on <b>XmIconGadget</b> for a description of the <b>XmNentryDetail</b> resource) is displayed. Items are positioned top to bottom in the order specified by <b>XmNpositionIndex</b> within the parent.</p> <h3>Selection</h3>
<p>When a child widget of the container is selected, the container specifies that the item should display the appropriate visual information to the user via the <b>ContainerItem</b> trait. The application program is notified of selection changes through <b>XmNselectionCallback</b>.</p>
<p>The container uses four selection policies:</p>
<dl> 
<dt> •</dt> 
<dd>Single</dd> 
<dt> •</dt> 
<dd>Browse</dd> 
<dt> •</dt> 
<dd>Multiple</dd> 
<dt> •</dt> 
<dd>Extended</dd>
</dl>
<p>In Single Select and Browse Select modes, only one item can be selected at a time. Pressing <b>BSelect</b> on an item selects it and deselects any other selected item. Pressing <b>BSelect</b> over an empty space in the Container deselects all items. In Browse Select, dragging <b>BSelect</b> moves the selection as the pointer is moved.</p>
<p>In Multiple Select and Extended Select modes, any number of items can be selected at the same time. In Multiple Select, pressing and dragging <b>BSelect</b> or <b>BExtend</b> to specify an item, range of items, or group of discontiguous items causes the selection states of those items to be toggled. In Extended Select, pressing and dragging <b>BSelect</b> to indicate an item, range of items, or group of discontiguous items selects those items and deselects all others. Pressing and dragging <b>BExtend</b> in Extended Select to indicate an item, range of items, or discontiguous group of items causes the selection states of those items to be toggled.</p>
<p>Several techniques are available to indicate an item, range of items, or group of discontiguous items in the Multiple Select and Extended Select modes.</p>
<p>In the <b>XmSPATIAL</b> and <b>XmOUTLINE</b> layout types, the <b>XmNselectionTechnique</b> resource specifies the techniques to be used to indicate items. The default specification of <b>XmTOUCH_OVER</b> allows both the Random-Swipe and Marquee techniques to be used when <b>XmNlayoutStyle</b> is <b>XmSPATIAL</b>. The default specification of <b>XmTOUCH_OVER</b> allows the Range-Swipe, Range-Click, and Marquee techniques to be used when <b>XmNlayoutStyle</b> is <b>XmOUTLINE</b>.</p>
<p>Discontiguous groups of items can be selected using the Random-Swipe technique. In the Random-Swipe technique, pressing <b>BSelect</b> (or <b>BExtend</b>) over an item and dragging <b>BSelect</b> over other items selects all of those items. Only those items that pointer passed over are selected.</p>
<p>In the Range-Swipe technique, the user presses <b>BSelect</b> (or <b>BExtend</b>) over the first item and releases <b>BSelect</b> over the last item; all items within the range between the first and last item are selected whether the pointer actually passed over them or not. In the Range-Click technique, the user presses and releases <b>BSelect</b> (or <b>BExtend</b>) over the first item and then presses and releases <b>BExtend</b> over the last item.</p>
<p>In the Marquee technique, pressing <b>BSelect</b> (or <b>BExtend</b>) over a blank space within the Container indicates the starting point of a Marquee rectangle. Dragging <b>BSelect</b> draws a Marquee rectangle (rubberband line) between the starting point and current pointer. All items completely within the Marquee rectangle are selected.</p>
<p>Specifying <b>XmTOUCH_ONLY</b> for <b>XmNselectionTechnique</b> enforces the Random-Swipe technique even when <b>BSelect</b> (or <b>BExtend</b>) is pressed over a blank space. Similarly, specifying <b>XmMARQUEE</b> enforces the Marquee technique even when <b>BSelect</b> (or <b>BExtend</b>) is pressed over an item; since the item over which the press occurs is only partially included in the Marquee rectangle, it is not selected. <b>XmMARQUEE_EXTEND_START</b> and <b>XmMARQUEE_EXTEND_BOTH</b> enforce the Marquee technique and also cause the rectangle to extend automatically around the first item indicated and, for <b>XmMARQUEE_EXTEND_BOTH</b>, the last item.</p>
<p>In the <b>XmDETAIL</b> layout type, the Range-Swipe and Range-Click techniques are available to indicate a range of items for selection.</p>
<p>Container uses the <b>XmQTcontainerItem</b>, <b>XmQTscrollFrame</b>, and <b>XmQTspecifyRenderTable</b> traits and holds the <b>XmQTcontainer</b> and <b>XmQTtransfer</b> traits.</p> <h3>Data Transfer Behavior</h3>
<p>Container supports dragging of selected items from the widget. Depending on the value of <b>XmNprimaryOwnership</b>, Container can also support primary selection.</p>
<p>As a source of data, Container supports the following targets and associated conversions of data to these targets:</p>
<dl> 
<dt><i>locale</i></dt> 
<dd>If the <i>locale</i> target matches the widget's locale, the widget transfers the selected items in the encoding of the locale. The value for each item transferred, except the last, includes a trailing separator. Each item value is the <b>XmNlabelString</b> of the item.</dd> 
<dt><b>COMPOUND_TEXT</b></dt> 
<dd>The widget transfers the selected items as type <b>COMPOUND_TEXT</b>. The value for each item transferred, except the last, includes a trailing separator. Each item value is the <b>XmNlabelString</b> of the item.</dd> 
<dt><b>DELETE</b></dt> 
<dd>The widget deletes the selected items.</dd> 
<dt><b>PIXMAP</b></dt> 
<dd>The widget transfers a list of the pixmap IDs of the selected items as type <b>DRAWABLE</b>.</dd> 
<dt><b>STRING</b></dt> 
<dd>The widget transfers the selected items as type <b>STRING</b>. The value for each item transferred, except the last, includes a trailing separator. Each item value is the <b>XmNlabelString</b> of the item.</dd> 
<dt><b>TEXT</b></dt> 
<dd>If the selected items are fully convertible to the encoding of the locale, the widget transfers the selected items in the encoding of the locale. Otherwise, the widget transfers the selected items as type <b>COMPOUND_TEXT</b>. The value for each item transferred, except the last, includes a trailing separator. Each item value is the <b>XmNlabelString</b> of the item.</dd> 
<dt><b>_MOTIF_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports for immediate transfer for the <b>CLIPBOARD</b> selection. These include <b>_MOTIF_COMPOUND_STRING</b> and <b>PIXMAP</b>. If the selected items are fully convertible to <b>STRING</b>, these also include <b>STRING</b>; otherwise, they also include <b>COMPOUND_TEXT</b> and <b>UTF8_STRING</b>.</dd> 
<dt><b>_MOTIF_COMPOUND_STRING</b></dt> 
<dd>The widget transfers the selected items as a compound string in Byte Stream format. The value for each item transferred, except the last, includes a trailing separator. Each item value is the <b>XmNlabelString</b> of the item.</dd> 
<dt><b>UTF8_STRING</b></dt> 
<dd>The widget transfers the selected items as type <b>UTF8_STRING</b>. The value for each item transferred, except the last, includes a trailing separator. Each item value is the <b>XmNlabelString</b> of the item.</dd> 
<dt><b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports for delayed transfer for the <b>CLIPBOARD</b> selection. This widget currently supplies no targets for <b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b>.</dd> 
<dt><b>_MOTIF_DRAG_OFFSET</b></dt> 
<dd>The widget transfers a list of two 16-bit numbers, of type <b>INTEGER</b>, representing an x and y offset for an item being dragged. This offset is calculated so that, if the offset were added to the x and y coordinates at the drop site, and the dragged pixmap placed at that position, it would correspond to the position the user would expect the pixmap to placed at, based on the drag icon used at the drop site.</dd> 
<dt><b>_MOTIF_EXPORT_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets to be used as the value of the DragContext's <b>XmNexportTargets</b> in a drag-and-drop transfer. These include <b>_MOTIF_COMPOUND_STRING</b>, <b>PIXMAP</b>, <b>COMPOUND_TEXT</b>, the encoding of the locale, <b>STRING</b>, <b>TEXT</b>, <b>BACKGROUND</b>, <b>FOREGROUND</b>, and <b>UTF8_STRING</b>.</dd>
</dl>
<p>As a source of data, Container also supports the following standard Motif targets:</p>
<dl> 
<dt><b>BACKGROUND</b></dt> 
<dd>The widget transfers <b>XmNbackground</b> as type <b>PIXEL</b>.</dd> 
<dt><b>CLASS</b></dt> 
<dd>The widget finds the first shell in the widget hierarchy that has a <b>WM_CLASS</b> property and transfers the contents as text in the current locale.</dd> 
<dt><b>CLIENT_WINDOW</b></dt> 
<dd>The widget finds the first shell in the widget hierarchy and transfers its window as type <b>WINDOW</b>.</dd> 
<dt><b>COLORMAP</b></dt> 
<dd>The widget transfers <b>XmNcolormap</b> as type <b>COLORMAP</b>.</dd> 
<dt><b>FOREGROUND</b></dt> 
<dd>The widget transfers <b>XmNforeground</b> as type <b>PIXEL</b>.</dd> 
<dt><b>NAME</b></dt> 
<dd>The widget finds the first shell in the widget hierarchy that has a <b>WM_NAME</b> property and transfers the contents as text in the current locale.</dd> 
<dt><b>TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports. These include the standard targets in this list. These also include <b>_MOTIF_COMPOUND_STRING</b>, <b>PIXMAP</b>, <b>COMPOUND_TEXT</b>, the encoding of the locale, <b>STRING</b>, <b>TEXT</b>, and <b>UTF8_STRING</b>.</dd> 
<dt><b>TIMESTAMP</b></dt> 
<dd>The widget transfers the timestamp used to acquire the selection as type <b>INTEGER</b>.</dd> 
<dt><b>_MOTIF_RENDER_TABLE</b></dt> 
<dd>The widget transfers <b>XmNrenderTable</b> if it exists, or else the default text render table, as type <b>STRING</b>.</dd> 
<dt><b>_MOTIF_ENCODING_REGISTRY</b></dt> 
<dd>The widget transfers its encoding registry as type <b>STRING</b>. The value is a list of NULL separated items in the form of tag encoding pairs. This target symbolizes the transfer target for the Motif Segment Encoding Registry. Widgets and applications can use this Registry to register text encoding formats for specified render table tags. Applications access this Registry by calling <b>XmRegisterSegmentEncoding</b> and <b>XmMapSegmentEncoding</b>.</dd>
</dl>
<p>As a destination for data, Container supports only the dropping of items being dragged from the same widget. Subclasses and the <b>XmNdestinationCallback</b> procedures are responsible for any other data transfers to the widget.</p> <h3>Classes</h3>
<p>Container inherits behavior, resources, and traits from the <b>Core</b>, <b>Composite</b>, <b>Constraint</b>, and <b>XmManager</b> classes.</p>
<p>The class pointer is <b>xmContainerWidgetClass</b>.</p>
<p>The class name is <b>XmContainer</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate whether the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmContainer Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNautomaticSelection</td> <td style="border-right-style: solid;">XmCAutomaticSelection</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmAUTO_SELECT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcollapsedStatePixmap</td> <td style="border-right-style: solid;">XmCCollapsedStatePixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNconvertCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultActionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestinationCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdetailColumnHeading</td> <td style="border-right-style: solid;">XmCDetailColumnHeading</td> <td style="border-right-style: solid;">XmStringTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdetailColumnHeadingCount</td> <td style="border-right-style: solid;">XmCDetailColumnHeadingCount</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdetailOrder</td> <td style="border-right-style: solid;">XmCDetailOrder</td> <td style="border-right-style: solid;">Cardinal *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdetailOrderCount</td> <td style="border-right-style: solid;">XmCDetailOrderCount</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdetailTabList</td> <td style="border-right-style: solid;">XmCDetailTabList</td> <td style="border-right-style: solid;">XmTabList</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNentryViewType</td> <td style="border-right-style: solid;">XmCEntryViewType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmANY_ICON</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNexpandedStatePixmap</td> <td style="border-right-style: solid;">XmCExpandedStatePixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNfontList</td> <td style="border-right-style: solid;">XmCFontList</td> <td style="border-right-style: solid;">XmFontList</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlargeCellHeight</td> <td style="border-right-style: solid;">XmCCellHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlargeCellWidth</td> <td style="border-right-style: solid;">XmCCellWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutType</td> <td style="border-right-style: solid;">XmCLayoutType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmSPATIAL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginHeight</td> <td style="border-right-style: solid;">XmCMarginHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginWidth</td> <td style="border-right-style: solid;">XmCMarginWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoutlineButtonPolicy</td> <td style="border-right-style: solid;">XmCOutlineButtonPolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmOUTLINE_BUTTON_PRESENT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoutlineChangedCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoutlineColumnWidth</td> <td style="border-right-style: solid;">XmCOutlineColumnWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoutlineIndentation</td> <td style="border-right-style: solid;">XmCOutlineIndentation</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">40</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoutlineLineStyle</td> <td style="border-right-style: solid;">XmCLineStyle</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmSINGLE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNprimaryOwnership</td> <td style="border-right-style: solid;">XmCprimaryOwnership</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmOWN_POSSIBLE_MULTIPLE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNrenderTable</td> <td style="border-right-style: solid;">XmCRenderTable</td> <td style="border-right-style: solid;">XmRenderTable</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectColor</td> <td style="border-right-style: solid;">XmCSelectColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectedObjects</td> <td style="border-right-style: solid;">XmCSelectedObjects</td> <td style="border-right-style: solid;">WidgetList</td> <td style="border-right-style: solid;">NULL</td> <td>SG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectedObjectCount</td> <td style="border-right-style: solid;">XmCSelectedObjectCount</td> <td style="border-right-style: solid;">unsigned int</td> <td style="border-right-style: solid;">0</td> <td>SG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionPolicy</td> <td style="border-right-style: solid;">XmCSelectionPolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmEXTENDED_SELECT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionTechnique</td> <td style="border-right-style: solid;">XmCSelectionTechnique</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmTOUCH_OVER</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsmallCellHeight</td> <td style="border-right-style: solid;">XmCCellHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsmallCellWidth</td> <td style="border-right-style: solid;">XmCCellWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNspatialIncludeModel</td> <td style="border-right-style: solid;">XmCSpatialIncludeModel</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmAPPEND</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNspatialResizeModel</td> <td style="border-right-style: solid;">XmCSpatialResizeModel</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmGROW_MINOR</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNspatialSnapModel</td> <td style="border-right-style: solid;">XmCSpatialSnapModel</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmNONE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNspatialStyle</td> <td style="border-right-style: solid;">XmCSpatialStyle</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmGRID</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNautomaticSelection</b></dt> 
<dd>Indicates whether the Container invokes selection callbacks when each item is selected (or toggled) or whether selection callbacks are not invoked until the user has completed selection actions (for example, the user has released the mouse button). It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmAUTO_SELECT</b></dt> 
<dd>Makes selection callbacks automatically when each item is selected or toggled. This may also be the value <b>TRUE</b>.</dd> 
<dt><b>XmNO_AUTO_SELECT</b></dt> 
<dd>Delays selection callbacks until the user has finished selection actions. This may also be the value <b>FALSE</b>.</dd>
</dl> <dl> 
<dt><b>XmNcollapsedStatePixmap</b></dt> 
<dd>Specifies the pixmap to display on a PushButton next to a Container item with child items, when <b>XmNoutlineButtonPolicy</b> is <b>XmOUTLINE_BUTTON_PRESENT</b>. <b>XmNcollapsedStatePixmap</b> indicates that the child items are not displayed. If set to <b>XmUNSPECIFIED_PIXMAP</b>, a default pixmap showing an arrow pointing up is used.</dd> 
<dt><b>XmNconvertCallback</b></dt> 
<dd>Specifies a list of callbacks called when the Container is asked to convert a selection. The type of the structure whose address is passed to these callbacks is <b>XmConvertCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNdefaultActionCallback</b></dt> 
<dd>Specifies a list of callbacks to call when the user double-clicks an item or presses <b>&lt;Enter&gt;</b> or <b>&lt;Return&gt;</b> over an item. The callback structure is <b>XmContainerSelectCallbackStruct</b>. The reason is <b>XmCR_DEFAULT_ACTION</b>.</dd> 
<dt><b>XmNdestinationCallback</b></dt> 
<dd>Specifies a list of callbacks called when the Container is the destination of a transfer operation. The type of the structure whose address is passed to these callbacks is <b>XmDestinationCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNdetailColumnHeading</b></dt> 
<dd>Specifies a table of <b>XmString</b>s to display as the headings to columns. If NULL, or if <b>XmNlayoutType</b> is not <b>XmDETAIL</b>, no heading is displayed.</dd> 
<dt><b>XmNdetailColumnHeadingCount</b></dt> 
<dd>Specifies a count of <b>XmString</b>s in the table specified for <b>XmNdetailColumnHeading</b>.</dd> 
<dt><b>XmNdetailOrder</b></dt> 
<dd>Specifies an array of <b>Cardinal</b>s that indicate which column detail information, and in which order, each Container child will display its detail information. This resource is ignored if <b>XmNlayoutType</b> is not <b>XmDETAIL</b>. If NULL, the the default behavior is determined by <b>XmNdetailOrderCount</b>.</dd> 
<dt><b>XmNdetailOrderCount</b></dt> 
<dd>Specifies a count of <b>Cardinal</b>s in the array specified for <b>XmNdetailOrder</b>. If <b>XmNdetailOrder</b> is NULL and <b>XmNdetailOrderCount</b> is not 0, then each Container child displays its detail information in order from column 1 to the <b>XmNdetailOrderCount</b> column number. If <b>XmNdetailOrderCount</b> is 0, then a default is calculated from the detail order count information of each item accessed via the <b>ContainerItem</b> trait.</dd> 
<dt><b>XmNdetailTabList</b></dt> 
<dd>Indicates an <b>XmTabList</b> specifying the start of each column in the <b>XmDETAIL</b> layout. If this resource is set to NULL, then Container calculates an <b>XmTabList</b>. This resource is ignored if <b>XmNlayoutType</b> is not <b>XmDETAIL</b>.</dd> 
<dt><b>XmNentryViewType</b></dt> 
<dd>Specifies the view type for all Container children. The view type is specified for each item via the <b>ContainerItem</b> trait. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmANY_ICON</b></dt> 
<dd>No specification is made for Container children. Children use their own default specifications.</dd> 
<dt><b>XmLARGE_ICON</b></dt> 
<dd>The view type for all children is <b>XmLARGE_ICON</b>.</dd> 
<dt><b>XmSMALL_ICON</b></dt> 
<dd>The view type for all children is <b>XmSMALL_ICON</b>.</dd>
</dl> <dl> 
<dt><b>XmNexpandedStatePixmap</b></dt> 
<dd>Specifies the pixmap to display on a PushButton next to a Container item with child items, when <b>XmNoutlineButtonPolicy</b> is <b>XmOUTLINE_BUTTON_PRESENT</b>. <b>XmNexpandedStatePixmap</b> indicates that the child items are displayed. If set to <b>XmUNSPECIFIED_PIXMAP</b>, a default pixmap showing an arrow pointing down is used.</dd> 
<dt><b>XmNfontList</b></dt> 
<dd>Specifies the fontlist associated with <b>XmContainer</b>. The fontlist is an obsolete construct and has been superseded by the render table. It is included for compatibility with earlier versions of Motif, and for applications that do not easily support render tables. The default fontlist is derived from the default render table; and if both a fontlist and a render table are specified, the render table takes precedence.</dd> 
<dt><b>XmNlargeCellHeight</b></dt> 
<dd>Specifies the height of a cell for <b>XmGRID</b> or <b>XmCELLS</b> spatial style when <b>XmNentryViewType</b> is <b>XmLARGE_ICON</b> or <b>XmANY_ICON</b>.</dd> 
<dt><b>XmNlargeCellWidth</b></dt> 
<dd>Specifies the width of a cell for <b>XmGRID</b> or <b>XmCELLS</b> spatial style when <b>XmNentryViewType</b> is <b>XmLARGE_ICON</b> or <b>XmANY_ICON</b>.</dd> 
<dt><b>XmNlayoutType</b></dt> 
<dd>Specifies the policy for laying out child widgets within the Container. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmDETAIL</b></dt> 
<dd>Displays items in the same manner as when the resource is <b>XmOUTLINE</b>, except that each item displays detail information next to it.</dd> 
<dt><b>XmOUTLINE</b></dt> 
<dd>Displays items in a tree configuration, in <b>XmNpositionIndex</b> within <b>XmNentryParent</b> order, with connecting lines drawn to show their parent-child relationships.</dd> 
<dt><b>XmSPATIAL</b></dt> 
<dd>Displays items according to <b>XmNspatialStyle</b>. Items with <b>XmNentryParent</b> values are not displayed.</dd>
</dl> <dl> 
<dt><b>XmNmarginHeight</b></dt> 
<dd>Specifies the margin spacing at the top and bottom of the Container.</dd> 
<dt><b>XmNmarginWidth</b></dt> 
<dd>Specifies the margin spacing at the left and right sides of the Container.</dd> 
<dt><b>XmNoutlineButtonPolicy</b></dt> 
<dd>Specifies whether or not to display buttons for users to expand and collapse the display of items. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmOUTLINE_BUTTON_ABSENT</b></dt> 
<dd>Do not display the outline buttons.</dd> 
<dt><b>XmOUTLINE_BUTTON_PRESENT</b></dt> 
<dd>Display the outline buttons.</dd>
</dl> <dl> 
<dt><b>XmNoutlineChangedCallback</b></dt> 
<dd>Specifies a list of callbacks to call when an item's <b>XmNoutlineState</b> is changed. The callback structure is <b>XmContainerOutlineCallbackStruct</b>. The reason is <b>XmCR_COLLAPSED</b> or <b>XmCR_EXPANDED</b>, depending on the new value of <b>XmNoutlineState</b>.</dd> 
<dt><b>XmNoutlineColumnWidth</b></dt> 
<dd>Specifies the width of the first column displayed when <b>XmNlayoutType</b> is <b>XmDETAIL</b>. Specifies the preferred width of the Container (without the margins) when <b>XmNlayoutType</b> is <b>XmOUTLINE</b>. If not specified, Container will determine a default value equal to the widest space necessary to display an item's pixmap and <b>XmNoutlineIndentation</b>.</dd> 
<dt><b>XmNoutlineIndentation</b></dt> 
<dd>Specifies the distance to indent for the display of child items when <b>XmNlayoutType</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>.</dd> 
<dt><b>XmNoutlineLineStyle</b></dt> 
<dd>Specifies whether to draw lines between items with parent-child relationships when <b>XmNlayoutType</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmNO_LINE</b></dt> 
<dd>Draws no line.</dd> 
<dt><b>XmSINGLE</b></dt> 
<dd>Draws a line one pixel wide.</dd>
</dl> <dl> 
<dt><b>XmNprimaryOwnership</b></dt> 
<dd>Specifies whether Container takes ownership of the primary selection when a selection is made inside it. This resource can take the following values:</dd>
</dl> <dl> 
<dt><b>XmOWN_NEVER</b></dt> 
<dd>Never takes ownership.</dd> 
<dt><b>XmOWN_ALWAYS</b></dt> 
<dd>Always takes ownership.</dd> 
<dt><b>XmOWN_MULTIPLE</b></dt> 
<dd>Only takes ownership if more than one element has been selected.</dd> 
<dt><b>XmOWN_POSSIBLE_MULTIPLE</b></dt> 
<dd>Only takes ownership if more than one element can be selected at a time.</dd>
</dl> <dl> 
<dt><b>XmNrenderTable</b></dt> 
<dd>Specifies the <b>XmRenderTable</b> that is inherited by all children of the Container. The default is implementation dependent. If both a render table and a fontlist are specified, the render table will take precedence.</dd> 
<dt><b>XmNselectColor</b></dt> 
<dd>Specifies a Pixel that can be accessed by children of the Container and used to indicate that the child is in a selected state. In addition to a Pixel value, the following symbolic values can be specified:</dd>
</dl> <dl> 
<dt><b>XmDEFAULT_SELECT_COLOR</b></dt> 
<dd>Specifies a color between the background and the bottom shadow color.</dd> 
<dt><b>XmREVERSED_GROUND_COLORS</b></dt> 
<dd>Forces the select color to the foreground color and causes the default color of any text rendered over the select color to be the background color.</dd> 
<dt><b>HIGHLIGHT_COLOR</b></dt> 
<dd>Forces the fill color to use the highlight color.</dd>
</dl> <dl> 
<dt><b>XmNselectedObjectCount</b></dt> 
<dd>Specifies the number of widgets in the selected items list. The value must be the number of items in <b>XmNselectedObjects</b>.</dd> 
<dt><b>XmNselectedObjects</b></dt> 
<dd>An array of widgets that represents the Container items that are currently selected, either by the user or by the application.</dd> 
 
<dd>If the application sets <b>XmNselectedObjects</b> to an array of widgets, those array elements that are valid Container items are selected.</dd> 
<dt><b>XmNselectionCallback</b></dt> 
<dd>Specifies a list of callbacks to call when an item is selected. The callback structure is <b>XmContainerSelectCallbackStruct</b>. The reason is <b>XmCR_SINGLE_SELECT</b>, <b>XmCR_BROWSE_SELECT</b>, <b>XmCR_MULTIPLE_SELECT</b>, or <b>XmCR_EXTENDED_MULTIPLE</b>, depending on <b>XmNselectionPolicy</b>.</dd> 
<dt><b>XmNselectionPolicy</b></dt> 
<dd>Defines the interpretation of the selection action. This can be one of the following values:</dd>
</dl> <dl> 
<dt><b>XmSINGLE_SELECT</b></dt> 
<dd>Allows only single selections.</dd> 
<dt><b>XmBROWSE_SELECT</b></dt> 
<dd>Allows &quot;drag and browse&quot; selections.</dd> 
<dt><b>XmMULTIPLE_SELECT</b></dt> 
<dd>Allows multiple selections.</dd> 
<dt><b>XmEXTENDED_SELECT</b></dt> 
<dd>Allows extended selections.</dd>
</dl> <dl> 
<dt><b>XmNselectionTechnique</b></dt> 
<dd>Specifies the selection technique to use when the Container displays items in a 2-dimensional layout (<b>XmNentryViewType</b> is <b>XmLARGE_ICON</b> or <b>XmSMALL_ICON</b>). In the <b>XmDETAIL</b> layout, the <b>XmNselectionTechnique</b> resource is treated as <b>XmTOUCH_ONLY</b>. In either case, it can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmMARQUEE</b></dt> 
<dd>Uses the Marquee technique only.</dd> 
<dt><b>XmMARQUEE_EXTEND_START</b></dt> 
<dd>Uses the Marquee technique only and extends the Marquee rectangle around any item under the Marquee start point.</dd> 
<dt><b>XmMARQUEE_EXTEND_BOTH</b></dt> 
<dd>Uses the Marquee technique only and extends the Marquee rectangle around any items under the Marquee start and end points.</dd> 
<dt><b>XmTOUCH_ONLY</b></dt> 
<dd>Uses the Random-Swipe technique only if <b>XmNlayoutType</b> is <b>XmSPATIAL</b>. Otherwise, uses the Range-Swipe and Range-Click techniques.</dd> 
<dt><b>XmTOUCH_OVER</b></dt> 
<dd>If the selection action begins over an item and <b>XmNlayoutType</b> is <b>XmSPATIAL</b>, uses the Random-Swipe technique. If the selection action begins over an item and <b>XmNlayoutType</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>, uses the Range-Swipe and Range-Click techniques. Uses the Marquee technique if the select action begins over an unoccupied area in the Container.</dd>
</dl> <dl> 
<dt><b>XmNsmallCellHeight</b></dt> 
<dd>Specifies the height of a cell for <b>XmGRID</b> or <b>XmCELLS</b> spatial style when <b>XmNentryViewType</b> is <b>XmSMALL_ICON</b>.</dd> 
<dt><b>XmNsmallCellWidth</b></dt> 
<dd>Specifies the width of a cell for <b>XmGRID</b> or <b>XmCELLS</b> spatial style when <b>XmNentryViewType</b> is <b>XmSMALL_ICON</b>.</dd> 
<dt><b>XmNspatialIncludeModel</b></dt> 
<dd>Specifies the layout of an item when the item is managed in the Container when <b>XmNlayoutType</b> is <b>XmSPATIAL</b> and <b>XmNspatialStyle</b> is <b>XmGRID</b> or <b>XmCELLS</b>. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmAPPEND</b></dt> 
<dd>Places the item after the last occupied cell according to <b>XmNlayoutDirection</b>.</dd> 
<dt><b>XmCLOSEST</b></dt> 
<dd>Places the item in the free cell closest to the position specified by <b>XmNx</b> and <b>XmNy</b>.</dd> 
<dt><b>XmFIRST_FIT</b></dt> 
<dd>Places the item in the first free cell according to <b>XmNlayoutDirection</b>.</dd>
</dl> <dl> 
<dt><b>XmNspatialResizeModel</b></dt> 
<dd>Specifies how Container will attempt to grow its dimensions when <b>XmNlayoutType</b> is <b>XmSPATIAL</b> and <b>XmNspatialStyle</b> is <b>XmGRID</b> or <b>XmCELLS</b> and there are not enough cells to contain a new Container item. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmGROW_BALANCED</b></dt> 
<dd>Container will request both width and height growth from its parent.</dd> 
<dt><b>XmGROW_MAJOR</b></dt> 
<dd>Container will request growth in its major dimension from its parent. Container's major dimension is width when the precedence of <b>XmNlayoutDirection</b> is horizontal, and height when vertical.</dd> 
<dt><b>XmGROW_MINOR</b></dt> 
<dd>Container will request growth in its minor dimension from its parent. Container's minor dimension is height when the precedence of <b>XmNlayoutDirection</b> is horizontal, and width when vertical.</dd>
</dl> <dl> 
<dt><b>XmNspatialSnapModel</b></dt> 
<dd>Specifies how Container will position an item within the cell layout when <b>XmNlayoutType</b> is <b>XmSPATIAL</b> and <b>XmNspatialStyle</b> is <b>XmGRID</b> or <b>XmCELLS</b>. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmCENTER</b></dt> 
<dd>Center the items as follows, depending on the value of <b>XmNentryViewType</b>:</dd>
</dl> <dl> 
<dt><b>XmLARGE_ICON</b></dt> 
<dd>The child is centered in the cell horizontally and baseline-aligned vertically.</dd> 
<dt><b>XmSMALL_ICON</b></dt> 
<dd>The child is centered in the cell vertically on its baseline and aligned with the left or right of the cell horizontally, depending on the value of <b>XmNlayoutDirection</b>.</dd>
</dl> <dl> 
<dt><b>XmSNAP_TO_GRID</b></dt> 
<dd>Position the item at the upper-left or upper-right corner of the cell(s), depending on the value of <b>XmNlayoutDirection</b>.</dd> 
<dt><b>XmNONE</b></dt> 
<dd>Position the item according to the position specified by <b>XmNx</b> and <b>XmNy</b>. If the position is not within the coordinates of the cell(s), then position the item at the upper-left or upper-right corner of the cell(s), depending on the value of <b>XmNlayoutDirection</b>.</dd>
</dl> <dl> 
<dt><b>XmNspatialStyle</b></dt> 
<dd>Specifies the layout of Container items when <b>XmNlayoutType</b> is <b>XmSPATIAL</b>. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmCELLS</b></dt> 
<dd>Lays out items within a grid of same-size cells. Each item occupies as many cells as required to contain the item dimensions.</dd> 
<dt><b>XmGRID</b></dt> 
<dd>Lays out items within a grid of same-size cells. Each item occupies only one cell. Items that are larger than the cell size may overlap other items.</dd> 
<dt><b>XmNONE</b></dt> 
<dd>Lays out items according to <b>XmNx</b> and <b>XmNy</b>.</dd>
</dl> 
<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmContainer Constraint Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNentryParent</td> <td style="border-right-style: solid;">XmCWidget</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNoutlineState</td> <td style="border-right-style: solid;">XmCOutlineState</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmCOLLAPSED</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpositionIndex</td> <td style="border-right-style: solid;">XmCPositionIndex</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNentryParent</b></dt> 
<dd>Specifies the widget that is this item's logical parent. A value of NULL indicates that this is a root-level item. Parent-child information is displayed only when the <b>XmNlayoutPolicy</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>.</dd> 
<dt><b>XmNoutlineState</b></dt> 
<dd>Specifies whether to display child items when <b>XmNlayoutPolicy</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>. It can have one of the following values:</dd>
</dl> <dl> 
<dt><b>XmCOLLAPSED</b></dt> 
<dd>Does not display child items.</dd> 
<dt><b>XmEXPANDED</b></dt> 
<dd>Displays child items.</dd>
</dl> <dl> 
<dt><b>XmNpositionIndex</b></dt> 
<dd>Specifies the order of items in the Container for display. When <b>XmNlayoutType</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>, items are displayed in <b>XmNpositionIndex</b> order within <b>XmNentryParent</b>. Items that have an <b>XmNentryParent</b> resource are ignored when <b>XmNlayoutType</b> is <b>XmSPATIAL</b>. If <b>XmNpositionIndex</b> is not specified, it defaults to the <b>XmNpositionIndex</b> value plus 1 of the item with the highest <b>XmNpositionIndex</b> that has the same <b>XmNentryParent</b> if such an item exists; otherwise, it defaults to 0.</dd>
</dl> <h3>Inherited Resources</h3>
<p>Container inherits behavior and resources from the superclasses described in the following tables. For a complete description of each resource, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmManager Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialFocus</td> <td style="border-right-style: solid;">XmCInitialFocus</td> <td style="border-right-style: solid;">Widget</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpopupHandlerCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNstringDirection</td> <td style="border-right-style: solid;">XmCStringDirection</td> <td style="border-right-style: solid;">XmStringDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Composite Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNchildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">WidgetList</td> <td style="border-right-style: solid;">NULL</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinsertPosition</td> <td style="border-right-style: solid;">XmCInsertPosition</td> <td style="border-right-style: solid;">XtOrderProc</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnumChildren</td> <td style="border-right-style: solid;">XmCReadOnly</td> <td style="border-right-style: solid;">Cardinal</td> <td style="border-right-style: solid;">0</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen *</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to callbacks for <b>XmNoutlineChangedCallback</b>.</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
        Widget <i>item</i>;
        unsigned char <i>new_outline_state</i>;
} XmContainerOutlineCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Specifies the reason for the callback.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>item</i></dt> 
<dd>Specifies the container item affected by the event.</dd> 
<dt><i>new_outline_state</i></dt> 
<dd>Specifies the next <b>XmNoutlineState</b> for <i>item</i>. The user can change this value in the callback.</dd>
</dl>
<p>A pointer to the following structure is passed to callbacks for <b>XmNdefaultActionCallback</b> and <b>XmNselectionCallback</b>.</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
        WidgetList <i>selected_items</i>;
        int <i>selected_item_count</i>;
        unsigned char <i>auto_selection_type</i>;
} XmContainerSelectCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Specifies the reason for the callback. It corresponds to the <b>XmNselectionPolicy</b> at the time the selection was made, or indicates that the default action should be taken.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>selected_items</i></dt> 
<dd>Specifies a list of items selected at the time of the <i>event</i> that caused the callback. The <i>selected_items</i> field points to a temporary storage space that is reused after the callback is finished. Therefore, if an application needs to save the selected list, it should copy the list into its own data space.</dd> 
<dt><i>selected_item_count</i></dt> 
<dd>Specifies the number of items in the <i>selected_items</i> list. This number must be positive or 0 (zero).</dd> 
<dt><b>auto_selection_type</b></dt> 
<dd>Indicates the cause of the selection when <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b>. Valid values are the following:</dd>
</dl> <dl> 
<dt><b>XmAUTO_UNSET</b></dt> 
<dd>Returned when <b>XmNautomaticSelection</b> is <b>XmNO_AUTO_SELECT</b>.</dd> 
<dt><b>XmAUTO_BEGIN</b></dt> 
<dd>Indicates the beginning of automatic selection.</dd> 
<dt><b>XmAUTO_MOTION</b></dt> 
<dd>Indicates that there is a button drag selection.</dd> 
<dt><b>XmAUTO_CANCEL</b></dt> 
<dd>Indicates that the new selection is canceled.</dd> 
<dt><b>XmAUTO_NO_CHANGE</b></dt> 
<dd>Indicates that the currently selected item matches the initial item.</dd> 
<dt><b>XmAUTO_CHANGE</b></dt> 
<dd>Indicates that the currently selected item does not match the initial item.</dd>
</dl> <p>A pointer to the following structure is passed to the <b>XmNconvertCallback</b> procedures:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent  *<i>event</i>;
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
<dd>Contains information about the location of data to be converted. If the value is NULL, the data to be transferred consists of the widget's current selection. Otherwise, it is the widget ID of the item being transferred, or the widget ID of the Container if all items are being transferred.</dd> 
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
<dd>The widget class conversion procedure, if any, is called after the callback procedures return. If the widget class conversion procedure produces any data, it overwrites the data provided by the callback procedures in the <i>value</i> member.</dd> 
<dt><b>XmCONVERT_MERGE</b></dt> 
<dd>The widget class conversion procedure, if any, is called after the callback procedures return. If the widget class conversion procedure produces any data, it appends its data to the data provided by the callback procedures in the <i>value</i> member. This value is intended for use with targets that result in lists of data, such as <b>TARGETS</b>.</dd> 
<dt><b>XmCONVERT_DONE</b></dt> 
<dd>The callback procedure has successfully finished the conversion. The widget class conversion procedure, if any, is not called after the callback procedures return.</dd> 
<dt><b>XmCONVERT_REFUSE</b></dt> 
<dd>The callback procedure has terminated the conversion process without completing the requested conversion. The widget class conversion procedure, if any, is not called after the callback procedures return.</dd>
</dl> <dl> 
<dt><i>value</i></dt> 
<dd>An IN/OUT parameter that contains any data that the callback procedure produces as a result of the conversion. The initial value is NULL. If the callback procedure sets this member, it must ensure that the <i>type</i>, <i>format</i>, and <i>length</i> members correspond to the data in <i>value</i>. The callback procedure is responsible for allocating, but not for freeing, memory when it sets this member.</dd> 
<dt><i>type</i></dt> 
<dd>An IN/OUT parameter that indicates the type of the data in the <i>value</i> member. The initial value is <b>INTEGER</b>.</dd> 
<dt><i>format</i></dt> 
<dd>An IN/OUT parameter that specifies whether the data in <i>value</i> should be viewed as a list of <i>char</i>, <i>short</i>, or <i>long</i> quantities. The initial value is 8. The callback procedure can set this member to 8 (for a list of <i>char</i>), 16 (for a list of <i>short</i>), or 32 (for a list of <i>long</i>).</dd> 
<dt><i>length</i></dt> 
<dd>An IN/OUT member that specifies the number of elements of data in <i>value</i>, where each element has the size symbolized by <i>format</i>. The initial value is 0 (zero).</dd>
</dl>
<p>A pointer to the following callback structure is passed to the <b>XmNdestinationCallback</b> procedures:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent  *<i>event</i>;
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
<dd>Contains information about the location where data is to be transferred. The value is always NULL when the selection is <b>SECONDARY</b> or <b>CLIPBOARD</b>. If the value is NULL, the data is to be inserted at the widget's cursor position. Otherwise, the value is a pointer to an <b>XPoint</b> structure containing the x and y coordinates at the location where the data is to be transferred. Once <b>XmTransferDone</b> procedures start to be called, <b>location_data</b> will no longer be stable.</dd> 
<dt><i>time</i></dt> 
<dd>Indicates the time when the transfer operation began.</dd>
</dl> <h3>Translations</h3>
<p>The <b>XmContainer</b> translations are listed below.</p>
<p>The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>∼c ∼s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ContainerBeginSelect()</dd> 
<dt><b>&lt;Btn1Motion&gt;</b>:</dt> 
<dd>ContainerButtonMotion()</dd> 
<dt><b>∼c ∼s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ContainerEndSelect()</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ContainerBeginToggle()</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ContainerEndToggle()</dd> 
<dt><b>∼c s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ContainerBeginExtend()</dd> 
<dt><b>∼c s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ContainerEndExtend()</dd> 
<dt><b>c s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ContainerBeginExtend()</dd> 
<dt><b>c s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ContainerEndExtend()</dd> 
<dt><b>∼c ∼s ∼m ∼a</b> <b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>ContainerStartTransfer(<b>Copy</b>)</dd> 
<dt><b>c s ∼m ∼a</b> <b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>ContainerStartTransfer(<b>Link</b>)</dd> 
<dt><b>∼c s ∼m ∼a</b> <b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>ContainerStartTransfer(<b>Move</b>)</dd> 
<dt><b>∼m ∼a</b> <b>&lt;Btn2Up&gt;</b>:</dt> 
<dd>ContainerEndTransfer()</dd> 
<dt><b>:c s a</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>ContainerPrimaryLink()</dd> 
<dt><b>:c s m</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>ContainerPrimaryLink()</dd> 
<dt><b>:a</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>ContainerPrimaryCopy()</dd> 
<dt><b>:m</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>ContainerPrimaryCopy()</dd> 
<dt><b>:s a</b> <b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>ContainerPrimaryMove()</dd> 
<dt><b>:s m</b> <b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>ContainerPrimaryMove()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCancel&gt;</b>:</dt> 
<dd>ContainerCancel()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>ContainerExtend()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>ContainerSelect()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfSelectAll&gt;</b>:</dt> 
<dd>ContainerSelectAll()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDeselectAll&gt;</b>:</dt> 
<dd>ContainerDeselectAll()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfAddMode&gt;</b>:</dt> 
<dd>ContainerToggleMode()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfActivate&gt;</b>:</dt> 
<dd>ContainerActivate()</dd> 
<dt><b>s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>ContainerExtend()</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>ContainerSelect()</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>ContainerActivate()</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>slash</b>:</dt> 
<dd>ContainerSelectAll()</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>backslash</b>:</dt> 
<dd>ContainerDeselectAll()</dd> 
<dt><b>:c s</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>ContainerExtendCursor(<b>First</b>)</dd> 
<dt><b>:c s</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>ContainerExtendCursor(<b>Last</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>ContainerMoveCursor(<b>First</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>ContainerMoveCursor(<b>Last</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>ContainerExpandOrCollapse(<b>Left</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>ContainerExpandOrCollapse(<b>Right</b>)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>ContainerExtendCursor(<b>Up</b>)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>ContainerExtendCursor(<b>Down</b>)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>ContainerExtendCursor(<b>Left</b>)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>ContainerExtendCursor(<b>Right</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>ContainerMoveCursor(<b>Up</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>ContainerMoveCursor(<b>Down</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>ContainerMoveCursor(<b>Left</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>ContainerMoveCursor(<b>Right</b>)</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>ManagerGadgetPrevTabGroup()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>ManagerGadgetNextTabGroup()</dd>
</dl>
<p>The Container button event translations are modified when Display's <b>XmNenableBtn1Transfer</b> resource does not have a value of <b>XmOFF</b> (in other words, it is either <b>XmBUTTON2_TRANSFER</b> or <b>XmBUTTON2_ADJUST</b>). This option allows the actions for selection and transfer to be integrated on <b>&lt;Btn1&gt;</b>, and the actions for extending the selection can be bound to <b>&lt;Btn2&gt;</b>. The actions for <b>&lt;Btn1&gt;</b> that are defined in the preceding list still apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is not selected. The following actions apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is selected:</p>
<dl> 
<dt><b>~c ~s ~m ~a</b> <b>&lt;Btn1Down&gt;</b><b>:</b></dt> 
<dd>ContainerHandleBtn1Down(<b>ContainerBeginSelect,Copy</b>)</dd> 
<dt><b>c ~s ~m ~a &lt;Btn1Down&gt;:</b></dt> 
<dd>ContainerHandleBtn1Down(<b>ContainerBeginToggle,Copy</b>)</dd> 
<dt><b>c s ~m ~a &lt;Btn1Down&gt;:</b></dt> 
<dd>ContainerHandleBtn1Down(<b>ContainerNoop,Link</b>)</dd> 
<dt><b>~c s ~m ~a &lt;Btn1Down&gt;:</b></dt> 
<dd>ContainerHandleBtn1Down(<b>ContainerBeginExtend,Move</b>)</dd> 
<dt><b>&lt;Btn1Motion&gt;</b><b>:</b></dt> 
<dd>ContainerHandleBtn1Motion(<b>ContainerButtonMotion</b>)</dd> 
<dt><b>~c ~s ~m ~a &lt;Btn1Up&gt;:</b></dt> 
<dd>ContainerHandleBtn1Up(<b>ContainerEndSelect</b>)</dd> 
<dt><b>c ~s ~m ~a &lt;Btn1Up&gt;:</b></dt> 
<dd>ContainerHandleBtn1Up(<b>ContainerEndToggle</b>)</dd> 
<dt><b>~c s ~m ~a &lt;Btn1Up&gt;:</b></dt> 
<dd>ContainerHandleBtn1Up(<b>ContainerEndExtend</b>)</dd> 
<dt><b>c s ~m ~a &lt;Btn1Down&gt;:</b></dt> 
<dd>ContainerHandleBtn1Down(<b>ContainerBeginExtend</b>)</dd> 
<dt><b>c s ~m ~a &lt;Btn1Up&gt;:</b></dt> 
<dd>ContainerHandleBtn1Up(<b>ContainerEndExtend</b>)</dd>
</dl>
<p>When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_ADJUST</b>, the following actions apply:</p>
<dl> 
<dt><b>~c ~s ~m ~a &lt;Btn2Down&gt;:</b></dt> 
<dd>ContainerHandleBtn2Down(<b>ContainerStartTransfer,Copy</b>)</dd> 
<dt><b>c s ~m ~a &lt;Btn2Down&gt;:</b></dt> 
<dd>ContainerHandleBtn2Down(<b>ContainerStartTransfer,Link</b>)</dd> 
<dt><b>~c s ~m ~a &lt;Btn2Down&gt;:</b></dt> 
<dd>ContainerHandleBtn2Down(<b>ContainerStartTransfer,Move</b>)</dd> 
<dt><b>&lt;Btn2Motion&gt;</b><b>:</b></dt> 
<dd>ContainerHandleBtn2Motion(<b>ContainerButtonMotion</b>)</dd> 
<dt><b>~m ~a &lt;Btn2Up&gt;:</b></dt> 
<dd>ContainerHandleBtn2Up(<b>ContainerEndTransfer</b>)</dd>
</dl> <h3>Action Routines</h3>
<p>The Container action routines are described below. The current selections are always shown with the background color specified by the <b>XmNselectColor</b> resource.</p>
<dl> 
<dt>ContainerActivate():</dt> 
<dd>This action calls <b>XmNdefaultActionCallback</b> with reason <b>XmCR_DEFAULT_ACTION</b>.</dd> 
<dt>ContainerBeginExtend():</dt> 
<dd>Simply returns if <b>XmNselectionPolicy</b> is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>. Simply returns if <b>XmNlayoutType</b> is <b>XmSPATIAL</b>.</dd> 
 
<dd>Otherwise, this action sets the selection state of all items between the anchor item and the item under the pointer to the selection state of the anchor item. The location cursor is moved to the item under the pointer. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b>, the <b>XmNselectionCallback</b>(s) is called with either <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> as the reason depending on <b>XmNselectionPolicy</b>, and with <b>auto_selection_type</b> <b>XmAUTO_CHANGE</b>.</dd> 
<dt>ContainerBeginSelect():</dt> 
<dd>If this is a second ContainerBeginSelect() action that has occurred within the time specified by the display's multiclick time, this action calls <b>XmNdefaultActionCallback</b> with reason <b>XmCR_DEFAULT_ACTION</b> and returns.</dd> 
 
<dd>Otherwise, processing depends on the value of <b>XmNselectionPolicy</b> as follows:</dd>
</dl> <dl> 
<dt><b>XmSINGLE_SELECT</b></dt> 
<dd>This action deselects all items and toggles the item (if any) under the pointer.</dd> 
<dt><b>XmBROWSE_SELECT</b></dt> 
<dd>This action deselects all items and toggles the item (if any) under the pointer. This item is now the anchor item for further selection. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and a change in any item's selection state is made, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_BROWSE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_BEGIN</b>.</dd> 
<dt><b>XmMULTIPLE_SELECT</b></dt> 
<dd>If the pointer is over an item and <b>XmNselectionTechnique</b> is not <b>XmMARQUEE</b>, this action toggles the selection state of that item. The item becomes the anchor item for further selection. If <b>XmNselectionTechnique</b> is <b>XmMARQUEE</b>, <b>XmMARQUEE_EXTEND_START</b>, or <b>XmMARQUEE_EXTEND_BOTH</b>, this action sets the start point for the Marquee rectangle. If <b>XmNselectionTechnique</b> is <b>XmMARQUEE_EXTEND_START</b> or <b>XmMARQUEE_EXTEND_BOTH</b> and the pointer is over an item, this action draws the Marquee rectangle around the item. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b>, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_MULTIPLE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_BEGIN</b>.</dd> 
<dt><b>XmEXTENDED_SELECT</b></dt> 
<dd>All items are first deselected. Processing is then identical to the case where <b>XmNselectionPolicy</b> is <b>XmMULTIPLE_SELECT</b>, except that <b>XmCR_EXTENDED_SELECT</b> is the callback reason given if <b>XmNselectionCallback</b> is called.</dd>
</dl> <dl> 
<dt>ContainerBeginToggle():</dt> 
<dd>Simply returns if <b>XmNselectionPolicy</b> is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>.</dd> 
 
<dd>Otherwise, if the pointer is over an item and <b>XmNselectionTechnique</b> is not <b>XmMARQUEE</b>, this action toggles the selection state of that item. The item becomes the anchor item for further selection. If <b>XmNselectionTechnique</b> is <b>XmMARQUEE</b>, <b>XmMARQUEE_EXTEND_START</b>, or <b>XmMARQUEE_EXTEND_BOTH</b> this action sets the start point for the Marquee rectangle. If <b>XmNselectionTechnique</b> is <b>XmMARQUEE_EXTEND_START</b> or <b>XmMARQUEE_EXTEND_BOTH</b> and the pointer is over an item, this action draws the Marquee rectangle around the item. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b>, the <b>XmNselectionCallback</b>(s) is called with either <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> as the reason, depending on <b>XmNselectionPolicy</b>, and with <b>auto_selection_type</b> <b>XmAUTO_BEGIN</b>.</dd> 
<dt>ContainerButtonMotion():</dt> 
<dd>Processing depends on the value of <b>XmNselectionPolicy</b>, as follows:</dd>
</dl> <dl> 
<dt><b>XmSINGLE_SELECT</b></dt> 
<dd>This action simply returns to the caller.</dd> 
<dt><b>XmBROWSE_SELECT</b></dt> 
<dd>Simply returns if this action follows a ContainerBeginExtend() action or ContainerBeginToggle() action.</dd> 
 
<dd>If the pointer is no longer over the current anchor item, this action toggles the current anchor item and then toggles the item under the pointer (if any) and makes it the new anchor item for further processing. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and a change in any item's selection state is made, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_BROWSE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_MOTION</b>.</dd> 
<dt><b>XmMULTIPLE_SELECT</b></dt> 
<dd>If a previous action has set a Marquee rectangle start point, this action draws the Marquee rectangle between the current pointer position and the Marquee start point. If the <b>XmNselectionTechnique</b> is <b>XmMARQUEE_EXTEND_BOTH</b> and the pointer is over an item, the end point of the Marquee rectangle is extended to include the item. The selection states of all items within the Marquee rectangle are toggled to match the state of the anchor item.</dd> 
 
<dd>If no Marquee rectangle start point is set and the pointer is over an item, processing depends on the <b>XmNlayoutType</b> resource. The anchor item from the previous action is used. If <b>XmNlayoutType</b> is <b>XmSPATIAL</b>, the selection state of the item under the pointer is toggled to match the selection state of the anchor item. If <b>XmNlayoutType</b> is <b>XmOUTLINE</b> or <b>XmDETAIL</b>, the selection state of all items between the anchor item and the item under the pointer are toggled to match the selection state of the anchor item.</dd> 
 
<dd>If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and a change in any item's selection state is made, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_MULTIPLE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_MOTION</b>.</dd> 
<dt><b>XmEXTENDED_SELECT</b></dt> 
<dd>Processing is identical to the case where <b>XmNselectionPolicy</b> is <b>XmMULTIPLE_SELECT</b>, except that <b>XmCR_EXTENDED_SELECT</b> is the callback reason given if <b>XmNselectionCallback</b> is called.</dd>
</dl> <dl> 
<dt>ContainerCancel():</dt> 
<dd>If a selection is in progress, this action restores selection states of all items to their state before the selection began. If <b>XmNautomaticSelection</b> is True and a change in any item's selection state is made, the <b>XmNselectionCallback</b> is called with reason <b>XmCR_BROWSE_SELECT</b>, <b>XmMULTIPLE_SELECT</b>, or <b>XmCR_EXTENDED_SELECT</b> depending on the <b>XmNselectionPolicy</b> resource and <b>auto_selection_type</b> <b>XmAUTO_CANCEL</b>.</dd> 
<dt>ContainerDeselectAll():</dt> 
<dd>This action deselects all items and calls <b>XmNselectionCallback</b> with reason depending on <b>XmNselectionPolicy</b>.</dd> 
<dt>ContainerEndExtend():</dt> 
<dd>Simply returns if <b>XmNselectionPolicy</b> is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>. Simply returns if <b>XmNlayoutType</b> is <b>XmSPATIAL</b>.</dd> 
 
<dd>Otherwise, if <b>XmNautomaticSelection</b> is <b>XmNO_AUTO_SELECT</b>, <b>XmNselectionCallback</b>(s) is called with either <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> as the reason depending on <b>XmNselectionPolicy</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and no change is made in any item's selection state by this action, <b>XmNselectionCallback</b>(s) is called with either <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> as the reason depending on <b>XmNselectionPolicy</b> and <b>auto_selection_type</b> <b>XmAUTO_CHANGE</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and this action makes no change in any item's selection state, <b>XmNselectionCallback</b>(s) is called with either <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> as the reason depending on <b>XmNselectionPolicy</b> and <b>auto_selection_type</b> <b>XmAUTO_NO_CHANGE</b>.</dd> 
<dt>ContainerEndSelect():</dt> 
<dd>Processing depends on the value of <b>XmNselectionPolicy</b>, as follows:</dd>
</dl> <dl> 
<dt><b>XmSINGLE_SELECT</b></dt> 
<dd>This action calls <b>XmNselectionCallback</b> with reason <b>XmCR_SINGLE_SELECT</b>.</dd> 
<dt><b>XmBROWSE_SELECT</b></dt> 
<dd>If the pointer is no longer over the current anchor item, this action toggles the current anchor item and then toggles the item under the pointer (if any). If <b>XmNautomaticSelection</b> is <b>XmNO_AUTO_SELECT</b>, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_BROWSE_SELECT</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and a change in any item's selection state is made, <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_BROWSE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_CHANGE</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and no change is made in any item's selection state by this action, <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_BROWSE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_NO_CHANGE</b>.</dd> 
<dt><b>XmMULTIPLE_SELECT</b></dt> 
<dd>This action first performs the same processing as the ContainerButtonMotion() action, except that <b>XmNselectionCallback</b> is not called. If <b>XmNautomaticSelection</b> is <b>XmNO_AUTO_SELECT</b>, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_MULTIPLE_SELECT</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and a change in any item's selection state is made, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_MULTIPLE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_CHANGE</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and this action makes no change in any item's selection state, <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_MULTIPLE_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_NO_CHANGE</b>.</dd> 
<dt><b>XmEXTENDED_SELECT</b></dt> 
<dd>This action first performs the same processing as the ContainerButtonMotion() action, except that <b>XmNselectionCallback</b> is not called. If <b>XmNautomaticSelection</b> is <b>XmNO_AUTO_SELECT</b>, the <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_EXTENDED_SELECT</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and a change in any item's selection state is made, <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_EXTENDED_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_CHANGE</b>. If <b>XmNautomaticSelection</b> is <b>XmAUTO_SELECT</b> and this action makes no change in any item's selection state, <b>XmNselectionCallback</b>(s) is called with reason <b>XmCR_EXTENDED_SELECT</b> and <b>auto_selection_type</b> <b>XmAUTO_NO_CHANGE</b>.</dd>
</dl> <dl> 
<dt>ContainerEndToggle():</dt> 
<dd>Simply returns if <b>XmNselectionPolicy</b> is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>. If <b>XmNselectionPolicy</b> is <b>XmMULTIPLE_SELECT</b> or <b>XmEXTENDED_SELECT</b>, this action performs the same processing as the ContainerEndSelect() action.</dd> 
<dt>ContainerEndTransfer()::</dt> 
<dd>If the elapsed time since a ContainerStartTransfer() action has occurred exceeds the time span specified by the display's multiclick time, this action returns.</dd> 
 
<dd>Otherwise, the ContainerPrimaryCopy(), ContainerPrimaryLink(), or ContainerPrimaryMove() action is invoked, depending on the value of the operation parameter saved by ContainerStartTransfer().</dd> 
<dt>ContainerExpandOrCollapse(<b>Left|Right|Collapse|Expand</b>):</dt> 
<dd>This action changes the value of the <b>XmNoutlineState</b> of the current focus widget. If the argument value is <b>Collapse</b> or <b>Left</b>, the <b>XmNoutlineState</b> resource value is set to <b>XmCOLLAPSED</b>. If the argument value is <b>Expand</b> or <b>Right</b>, the <b>XmNoutlineState</b> resource value is set to <b>XmEXPANDED</b>.</dd> 
 
<dd>If the argument is <b>Left</b> or <b>Right</b> and the layout is right to left, then the setting of the <b>XmNoutlineState</b> value is reversed from that described in the preceding paragraph.</dd> 
 
<dd>Simply returns if <b>XmNlayoutType</b> is <b>XmSPATIAL</b>.</dd> 
<dt>ContainerExtend():</dt> 
<dd>Processing depends on the value of <b>XmNselectionPolicy</b>, as follows:</dd> 
 
<dd>If the selection policy is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>, this action returns. If <b>XmNlayoutType</b> is <b>XmSPATIAL</b>, this action returns.</dd> 
 
<dd>If the selection policy is <b>XmMULTIPLE_SELECT</b>, this action sets the selection state of all items between the anchor item and the location cursor to the selection state of the anchor item.</dd> 
 
<dd>If the selection policy is <b>XmEXTENDED_SELECT</b> and the Container is in Normal Mode, this action deselects all items and selects all items between the anchor item and the location cursor. If the selection policy is <b>XmEXTENDED_SELECT</b> and the Container is in Add Mode, this action sets the selection state of all items between the anchor item and the location cursor to the selection state of the anchor item.</dd> 
 
<dd><b>XmNselectionCallback</b> is called with reason <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> depending on <b>XmNselectionPolicy</b>.</dd> 
<dt>ContainerExtendCursor(<b>Left|Right|Up|Down</b>):</dt> 
<dd>Processing depends on the value of <b>XmNselectionPolicy</b>, as follows:</dd> 
 
<dd>If the selection policy is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>, this action returns. If <b>XmNlayoutType</b> is <b>XmSPATIAL</b>, this action returns.</dd> 
 
<dd>This action moves the location cursor one item in the indicated direction, if possible. If the value of the argument string is <b>First</b> or <b>Last</b>, this action moves the location cursor to the indicated item. For other values of the argument string, the location cursor is not affected.</dd> 
 
<dd>If the selection policy is <b>XmMULTIPLE_SELECT</b>, this action sets the selection state of all items between the anchor item and the location cursor to the selection state of the anchor item.</dd> 
 
<dd>If the selection policy is <b>XmEXTENDED_SELECT</b> and the Container is in Normal Mode, this action deselects all items and selects all items between the anchor item and the location cursor. If the selection policy is <b>XmEXTENDED_SELECT</b> and the Container is in Add Mode, this action sets the selection state of all items between the anchor item and the location cursor to the selection state of the anchor item.</dd> 
 
<dd><b>XmNselectionCallback</b> is called with reason <b>XmCR_MULTIPLE_SELECT</b> or <b>XmCR_EXTENDED_SELECT</b> depending on <b>XmNselectionPolicy</b>.</dd> 
<dt>ContainerHandleBtn1Down(<i>string</i><b>)</b></dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource is not <b>XmOFF</b>, the actions for selection and transfer are integrated on <b>&lt;Btn1&gt;</b>. If the pointer is over an unselected item or background, the item is first selected before the transfer is started. Otherwise, if the item is already selected, the transfer is started. The value of <i>string</i> can be one of the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>ContainerBeginSelect,Copy</b></dd> 
<dt> •</dt> 
<dd><b>ContainerBeginToggle,Copy</b></dd> 
<dt> •</dt> 
<dd><b>ContainerNoop,Link</b></dd> 
<dt> •</dt> 
<dd><b>ContainerBeginExtend,Move</b></dd>
</dl> <dl> 
<dt>ContainerHandleBtn1Motion(<i>string</i><b>)</b></dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource is not <b>XmOFF</b>, the actions for selection and transfer are integrated on <b>&lt;Btn1&gt;</b>. When this action is invoked, and a selection is in progress, a drag is performed. Otherwise, the default action as specified in <i>string</i> is performed. The value of <i>string</i> can be <b>ContainerButtonMotion</b>.</dd> 
<dt>ContainerHandleBtn1Up(<i>string</i><b>)</b></dt> 
<dd>If a Button 1 transfer was in progress, then when this action is invoked, that transfer is cancelled. Otherwise, the default action as specified in <i>string</i> is performed. The value of <i>string</i> can be one of the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>ContainerEndSelect</b></dd> 
<dt> •</dt> 
<dd><b>ContainerEndToggle</b></dd> 
<dt> •</dt> 
<dd><b>ContainerEndExtend</b></dd>
</dl> <dl> 
<dt>ContainerHandleBtn2Down(<i>string</i><b>)</b></dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_ADJUST</b>, the actions for extending selection are bound on <b>&lt;Btn2&gt;</b>. Otherwise, the action that is performed depends on the value of <i>string</i>, which can be one of the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>ContainerStartTransfer,Copy</b></dd> 
<dt> •</dt> 
<dd><b>ContainerStartTransfer,Link</b></dd> 
<dt> •</dt> 
<dd><b>ContainerStartTransfer,Move</b></dd>
</dl> <dl> 
<dt>ContainerHandleBtn2Motion(<i>string</i><b>)</b></dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource is not <b>XmBUTTON2_ADJUST</b>, and a selection is in progress, a drag is performed. Otherwise, the default action that is performed depends on the value of <i>string</i>, which can be <b>ContainerButtonMotion</b>.</dd> 
<dt>ContainerHandleBtn2Up(<i>string</i><b>)</b></dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_ADJUST</b>, this action ends an extend. Otherwise, the action that is performed depends on the value of <i>string</i>, which can be <b>ContainerEndTransfer</b>.</dd> 
<dt>ContainerMoveCursor(<b>Left|Right|Up|Down|First|Last</b>):</dt> 
<dd>If the argument is <b>Left</b>, <b>Right</b>, <b>Up</b>, or <b>Down</b>, this action moves the location cursor one item in the indicated direction, if possible. If the value of the argument string is <b>First</b> or <b>Last</b>, this action moves the location cursor to the indicated item. Any other arguments are ignored.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is <b>XmBROWSE_SELECT</b>, or if <b>XmNselectionPolicy</b> is <b>XmEXTENDED_SELECT</b> and the Container is in Normal Mode, this action deselects all items, selects the item at the location cursor, and calls <b>XmNselectionCallback</b> with the reason depending on <b>XmNselectionPolicy</b>.</dd> 
<dt>ContainerPrimaryCopy():</dt> 
<dd>This action requests that primary selection data be copied to the Container. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmCOPY</b> operation. By default, the Container does not do any transfer, and copying the selection is the responsibility of the <b>XmNdestinationCallback</b> procedures.</dd> 
<dt>ContainerPrimaryLink():</dt> 
<dd>This action requests that primary selection data be linked to the Container. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmLINK</b> operation. By default, the Container does not do any transfer, and linking the selection is the responsibility of the <b>XmNdestinationCallback</b> procedures.</dd> 
<dt>ContainerPrimaryMove():</dt> 
<dd>This action requests that primary selection data be copied to the Container and deleted from the primary source. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmMOVE</b> operation. By default, the Container does not do any transfer, and moving the selection is the responsibility of the <b>XmNdestinationCallback</b> procedures. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>DELETE</b> target.</dd> 
<dt>ContainerSelect():</dt> 
<dd>Processing depends on the value of <b>XmNselectionPolicy</b>, as follows:</dd> 
 
<dd>If the selection policy is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>, this action deselects all items and selects the item at the location cursor.</dd> 
 
<dd>If the selection policy is <b>XmMULTIPLE_SELECT</b>, this action toggles the selection state of the item at the location cursor. This item becomes the anchor item for further selections.</dd> 
 
<dd>If the selection policy is <b>XmEXTENDED_SELECT</b> and the Container is in Normal Mode, this action deselects all items and selects the item at the location cursor. If the selection policy is <b>XmEXTENDED_SELECT</b> and the Container is in Add Mode, this action toggles the selection state of the item at the location cursor. The selected/toggled item becomes the anchor item for further selections.</dd> 
 
<dd><b>XmNselectionCallback</b> is called with the reason depending on <b>XmNselectionPolicy</b>.</dd> 
<dt>ContainerSelectAll():</dt> 
<dd>If <b>XmNselectionPolicy</b> is <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>, this action deselects all items and selects the item at the location cursor position.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is <b>XmMULTIPLE_SELECT</b> or <b>XmEXTENDED_SELECT</b>, this action selects all items.</dd> 
 
<dd><b>XmNselectionCallback</b> is called with the reason depending on the value of <b>XmNselectionCallback</b>.</dd> 
<dt>ContainerStartTransfer(<b>Copy|Move|Link</b>):</dt> 
<dd>This action saves the event and the operation specified in the argument string for use by subsequent actions. If no ContainerEndTransfer() actions occur within the time span specified by the display's multiclick time and if <b>XmNlayoutType</b> is <b>XmSPATIAL</b>, this action creates a DragContext and starts a drag transfer by using <i>string</i> to specify the transfer operation. If no argument string is specified, <b>Copy</b> is the default value.</dd> 
 
<dd>Unless default drag and drop behavior has been overridden by a <b>XmNconvertCallback</b> procedure, if the drop operation occurs within the Container, then the item(s) being dragged are relocated at the position of the drop operation. If the item targeted by the Drag operation is not in the selected state, then only that item is moved. If the item is in the selected state, however, all items in the selected state are moved.</dd> 
<dt>ContainerToggleMode():</dt> 
<dd>If <b>XmNselectionPolicy</b> is <b>XmEXTENDED_SELECT</b>, this action toggles the Container between Normal Mode and Add Mode.</dd>
</dl> <h3>Additional Behavior</h3>
<p>The Container widget has the following additional behavior:</p>
<dl> 
<dt><b>&lt;Btn1Down&gt;</b><b>(2+)</b></dt> 
<dd>If a button click is followed by another button click within the time span specified by the display's multiclick time, the Container interprets that as a double-click and calls the <b>XmNdefaultActionCallback</b> callbacks.</dd> 
<dt><b>&lt;FocusIn&gt;</b>:</dt> 
<dd>If the focus policy is explicit, sets the focus and draws the location cursor.</dd> 
<dt><b>&lt;FocusOut&gt;</b>:</dt> 
<dd>If the focus policy is explicit, removes the focus and erases the location cursor.</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-composite/">Composite</a></b>(3), <b><a href="/docs/linux/man/3-constraint/">Constraint</a></b>(3), <b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b>XmContainerCopy</b>, <b>XmContainerCopyLink</b>, <b>XmContainerCut</b>, <b>XmContainerGetItemChildren</b>, <b>XmContainerPaste</b>, <b>XmContainerPasteLink</b>, <b><a href="/docs/linux/man/3-xmcontainerrelayout/">XmContainerRelayout</a></b>(3), <b><a href="/docs/linux/man/3-xmcontainerreorder/">XmContainerReorder</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatecontainer/">XmCreateContainer</a></b>(3), <b><a href="/docs/linux/man/3-xmcreateicongadget/">XmCreateIconGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmicongadget/">XmIconGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatecontainer/">XmVaCreateContainer</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedcontainer/">XmVaCreateManagedContainer</a></b>(3).</p>
