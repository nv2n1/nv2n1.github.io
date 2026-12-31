---
title: "xmlist(3)"
name: "xmlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmlist/"
description: "XmList – The List widget class \"XmList\" \"widget class\" \"List\""
---

<p><b>XmList</b> – The List widget class &quot;XmList&quot; &quot;widget class&quot; &quot;List&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/List.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>List allows a user to select one or more items from a group of choices. Items are selected from the list in a variety of ways, using both the pointer and the keyboard. List operates on an array of compound strings that are defined by the application. Each compound string becomes an item in the List, with the first compound string becoming the item in position 1, the second becoming the item in position 2, and so on.</p>
<p>Specifying the number of items that are visible sets the size of the List. If the number of visible items is not specified, the height of the list controls the number of visible items. Each item assumes the height of the tallest element in the list. To create a list that allows the user to scroll easily through a large number of items, use the <b>XmCreateScrolledList</b> convenience function.</p>
<p>To select items, move the pointer or cursor to the desired item and press the <b>&lt;Btn1&gt;</b> mouse button or the key defined as <b>&lt;osfSelect&gt;</b>. There are several styles of selection behavior, and they all highlight the selected item or items by displaying them in inverse colors. An appropriate callback is invoked to notify the application of the user's choice. The application then takes whatever action is required for the specified selection. When a List is insensitive, all of the list items are displayed in a stippled fill pattern.</p>
<p>List uses the <b>XmQTspecifyRenderTable</b>, <b>XmQTscrollFrame</b>, and <b>XmQTnavigator</b> traits, and holds the <b>XmQTtransfer</b> trait.</p> <h3>Selection</h3>
<p>Each list has one of four selection models:</p>
<dl> 
<dt> •</dt> 
<dd>Single Select</dd> 
<dt> •</dt> 
<dd>Browse Select</dd> 
<dt> •</dt> 
<dd>Multiple Select</dd> 
<dt> •</dt> 
<dd>Extended Select</dd>
</dl>
<p>In Single Select and Browse Select, at most one item is selected at a time. In Single Select, pressing <b>&lt;Btn1&gt;</b> on an item toggles its selection state and deselects any other selected item. In Browse Select, pressing <b>&lt;Btn1&gt;</b> on an item selects it and deselects any other selected item; dragging <b>&lt;Btn1&gt;</b> moves the selection as the pointer is moved. Releasing <b>&lt;Btn1&gt;</b> on an item moves the location cursor to that item.</p>
<p>In Multiple Select, any number of items can be selected at a time. Pressing <b>&lt;Btn1&gt;</b> on an item toggles its selection state but does not deselect any other selected items.</p>
<p>In Extended Select, any number of items can be selected at a time, and the user can easily select ranges of items. Pressing <b>&lt;Btn1&gt;</b> on an item selects it and deselects any other selected item. Dragging <b>&lt;Btn1&gt;</b> or pressing or dragging <b>&lt;Shift&gt;</b><b>&lt;Btn1&gt;</b> following a <b>&lt;Btn1&gt;</b> action selects all items between the item under the pointer and the item on which <b>&lt;Btn1&gt;</b> was pressed. This action also deselects any other selected items outside that range.</p>
<p>Extended Select also allows the user to select and deselect discontiguous ranges of items. Pressing <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b> on an item toggles its selection state but does not deselect any other selected items. Dragging <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b> or pressing or dragging <b>&lt;Shift&gt;</b><b>&lt;Btn1&gt;</b> following a <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b> action sets the selection state of all items between the item under the pointer and the item on which <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b> was pressed to the state of the item on which <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b> was pressed. This action does not deselect any other selected items outside that range.</p>
<p>All selection operations available from the mouse are also available from the keyboard. List has two keyboard selection modes, Normal Mode and Add Mode. In Normal Mode, navigation operations and <b>&lt;osfSelect&gt;</b> select the item at the location cursor and deselect any other selected items. In Add Mode, navigation operations have no effect on selection, and <b>&lt;osfSelect&gt;</b> toggles the selection state of the item at the location cursor without deselecting any other selected items, except in Single Select.</p>
<p>Single and Multiple Select use Add Mode, and Browse Select uses Normal Mode.</p>
<p>Extended Select can use either mode; the user changes modes by pressing <b>&lt;osfAddMode&gt;</b>. In Extended Select Normal Mode, pressing <b>&lt;osfSelect&gt;</b> has the same effect as pressing <b>&lt;Btn1&gt;</b>; <b>&lt;osfExtend&gt;</b> and shifted navigation have the same effect as pressing <b>&lt;Shift&gt;</b><b>&lt;Btn1&gt;</b> following a <b>&lt;Btn1&gt;</b> action. In Extended Select Add Mode, pressing <b>&lt;osfSelect&gt;</b> has the same effect as pressing <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b>; <b>&lt;osfExtend&gt;</b> and shifted navigation have the same effect as pressing <b>&lt;Shift&gt;</b><b>&lt;Btn1&gt;</b> following a <b>&lt;Ctrl&gt;</b><b>&lt;Btn1&gt;</b> action.</p>
<p>Normal Mode is indicated by a solid location cursor, and Add Mode is indicated by a dashed location cursor.</p> <h3>Data Transfer Behavior</h3>
<p>List supports dragging of items from the List and transfer of items to the clipboard. When the user presses <b>BTransfer</b> on a selected item, the widget transfers all selected items. When the user presses <b>BTransfer</b> on an unselected item, the widget transfers only that item. Depending on the value of <b>XmNprimaryOwnership</b>, List can also support primary selection.</p>
<p>When the <b>XmNconvertCallback</b> procedures are called, the <b>location_data</b> member of the <b>XmConvertCallbackStruct</b> member is NULL if the selected items are being transferred. If the selected items are not being transferred, this member has the following value: If a single item is being transferred, the value is an integer representing the position of the item in the List. A value of 1 transfers the first item in the List; a value of 2 transfers the second item; and so on. If the entire contents of the List are being transferred, the value is -1.</p>
<p>As a source of data, List supports the following targets and associated conversions of data to these targets:</p>
<dl> 
<dt><i>locale</i></dt> 
<dd>If the <i>locale</i> target matches the widget's locale, the widget transfers the selected list items in the encoding of the locale. Each item transferred except the last includes a trailing separator.</dd> 
<dt><b>COMPOUND_TEXT</b></dt> 
<dd>The widget transfers the selected list items as type <b>COMPOUND_TEXT</b>. Each item transferred except the last includes a trailing separator.</dd> 
<dt><b>UTF8_STRING</b></dt> 
<dd>The widget transfers the selected list items as type <b>UTF8_STRING</b>. Each item transferred except the last includes a trailing separator.</dd> 
<dt><b>STRING</b></dt> 
<dd>The widget transfers the selected list items as type <b>STRING</b>. Each item transferred except the last includes a trailing separator.</dd> 
<dt><b>TEXT</b></dt> 
<dd>If the selected list items are fully convertible to the encoding of the locale, the widget transfers the selected list items in the encoding of the locale. Otherwise, the widget transfers the selected list items as type <b>COMPOUND_TEXT</b>. Each item transferred except the last includes a trailing separator.</dd> 
<dt><b>_MOTIF_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports for immediate transfer for the <b>CLIPBOARD</b> selection. These include <b>_MOTIF_COMPOUND_STRING</b>. If the selected list items are fully convertible to <b>STRING</b>, these also include <b>STRING</b>; otherwise, they also include <b>COMPOUND_TEXT</b> and <b>UTF8_STRING</b>.</dd> 
<dt><b>_MOTIF_COMPOUND_STRING</b></dt> 
<dd>The widget transfers the selected list items as a compound string in Byte Stream format. Each item transferred except the last includes a trailing separator.</dd> 
<dt><b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports for delayed transfer for the <b>CLIPBOARD</b> selection. This widget currently supplies no targets for <b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b>.</dd> 
<dt><b>_MOTIF_EXPORT_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets to be used as the value of the DragContext's <b>XmNexportTargets</b> in a drag-and-drop transfer. These include <b>_MOTIF_COMPOUND_STRING</b>, <b>COMPOUND_TEXT</b>, <b>UTF8_STRING</b>, the encoding of the locale, <b>STRING</b>, <b>TEXT</b>, <b>BACKGROUND</b>, and <b>FOREGROUND</b>.</dd> 
<dt><b>_MOTIF_LOSE_SELECTION</b></dt> 
<dd>When the widget loses the selection, it deselects all list items.</dd>
</dl>
<p>As a source of data, List also supports the following standard Motif targets:</p>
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
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports. These include the standard targets in this list. These also include <b>_MOTIF_COMPOUND_STRING</b>, <b>COMPOUND_TEXT</b>, <b>UTF8_STRING</b> the encoding of the locale, <b>STRING</b>, and <b>TEXT</b>.</dd> 
<dt><b>TIMESTAMP</b></dt> 
<dd>The widget transfers the timestamp used to acquire the selection as type <b>INTEGER</b>.</dd> 
<dt><b>_MOTIF_RENDER_TABLE</b></dt> 
<dd>The widget transfers <b>XmNrenderTable</b> if it exists, or else the default text render table, as type <b>STRING</b>.</dd> 
<dt><b>_MOTIF_ENCODING_REGISTRY</b></dt> 
<dd>The widget transfers its encoding registry as type <b>STRING</b>. The value is a list of NULL separated items in the form of tag encoding pairs. This target symbolizes the transfer target for the Motif Segment Encoding Registry. Widgets and applications can use this Registry to register text encoding formats for specified render table tags. Applications access this Registry by calling <b>XmRegisterSegmentEncoding</b> and <b>XmMapSegmentEncoding</b>.</dd>
</dl>
<p>List has no widget class destination procedure. Subclasses and the <b>XmNdestinationCallback</b> procedures are responsible for any data transfers to the widget.</p> <h3>Classes</h3>
<p>List inherits behavior, resources, and traits from <b>Core</b> and <b>XmPrimitive</b>.</p>
<p>The class pointer is <b>xmListWidgetClass</b>.</p>
<p>The class name is <b>XmList</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmList Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNautomaticSelection</td> <td style="border-right-style: solid;">XmCAutomaticSelection</td> <td style="border-right-style: solid;">XtEnum</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbrowseSelectionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdefaultActionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestinationCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdoubleClickInterval</td> <td style="border-right-style: solid;">XmCDoubleClickInterval</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNextendedSelectionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNfontList</td> <td style="border-right-style: solid;">XmCFontList</td> <td style="border-right-style: solid;">XmFontList</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNitemCount</td> <td style="border-right-style: solid;">XmCItemCount</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNitems</td> <td style="border-right-style: solid;">XmCItems</td> <td style="border-right-style: solid;">XmStringTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlistMarginHeight</td> <td style="border-right-style: solid;">XmCListMarginHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlistMarginWidth</td> <td style="border-right-style: solid;">XmCListMarginWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlistSizePolicy</td> <td style="border-right-style: solid;">XmCListSizePolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmVARIABLE</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlistSpacing</td> <td style="border-right-style: solid;">XmCListSpacing</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmatchBehavior</td> <td style="border-right-style: solid;">XmCMatchBehavior</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmQUICK_NAVIGATE</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmultipleSelectionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNprimaryOwnership</td> <td style="border-right-style: solid;">XmCPrimaryOwnership</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmOWN_NEVER</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNrenderTable</td> <td style="border-right-style: solid;">XmCRenderTable</td> <td style="border-right-style: solid;">XmRenderTable</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscrollBarDisplayPolicy</td> <td style="border-right-style: solid;">XmCScrollBarDisplayPolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmAS_NEEDED</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectColor</td> <td style="border-right-style: solid;">XmCSelectColor</td> <td style="border-right-style: solid;">XmRSelectColor</td> <td style="border-right-style: solid;">XmREVERSED_GROUND_COLORS</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectedItemCount</td> <td style="border-right-style: solid;">XmCSelectedItemCount</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectedItems</td> <td style="border-right-style: solid;">XmCSelectedItems</td> <td style="border-right-style: solid;">XmStringTable</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectedPositionCount</td> <td style="border-right-style: solid;">XmCSelectedPositionCount</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectedPositions</td> <td style="border-right-style: solid;">XmCSelectedPositions</td> <td style="border-right-style: solid;">unsigned int *</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionMode</td> <td style="border-right-style: solid;">XmCSelectionMode</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionPolicy</td> <td style="border-right-style: solid;">XmCSelectionPolicy</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">XmBROWSE_SELECT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsingleSelectionCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNstringDirection</td> <td style="border-right-style: solid;">XmCStringDirection</td> <td style="border-right-style: solid;">XmStringDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopItemPosition</td> <td style="border-right-style: solid;">XmCTopItemPosition</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">1</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvisibleItemCount</td> <td style="border-right-style: solid;">XmCVisibleItemCount</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<dl> 
<dt><b>XmNautomaticSelection</b></dt> 
<dd>Invokes either <b>XmNbrowseSelectionCallback</b> or <b>XmNextendedSelectionCallback</b> when <b>&lt;Btn1&gt;</b> is pressed and the items that are shown as selected change if the value is True (or <b>XmAUTO</b>) and the selection mode is either <b>XmBROWSE_SELECT</b> or <b>XmEXTENDED_SELECT</b> respectively. If False (<b>XmNO_AUTO_SELECT</b>), no selection callbacks are invoked until the user releases the mouse button. See <b>Behavior</b> for further details on the interaction of this resource with the selection modes.</dd> 
<dt><b>XmNbrowseSelectionCallback</b></dt> 
<dd>Specifies a list of callbacks that is called when an item is selected in the browse selection mode. The reason is <b>XmCR_BROWSE_SELECT</b>.</dd> 
<dt><b>XmNdefaultActionCallback</b></dt> 
<dd>Specifies a list of callbacks that is called when an item is double clicked or <b>&lt;osfActivate&gt;</b> is pressed. The reason is <b>XmCR_DEFAULT_ACTION</b>.</dd> 
<dt><b>XmNdestinationCallback</b></dt> 
<dd>Specifies a list of callbacks called when the List is the destination of a transfer operation. The type of the structure whose address is passed to these callbacks is <b>XmDestinationCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNdoubleClickInterval</b></dt> 
<dd>If a button click is followed by another button click within the time span specified by this resource (in milliseconds), the button clicks are considered a double-click action, rather than two single-click actions. The value must not be negative. The default value is the display's multiclick time.</dd> 
<dt><b>XmNextendedSelectionCallback</b></dt> 
<dd>Specifies a list of callbacks that is called when items are selected using the extended selection mode. The reason is <b>XmCR_EXTENDED_SELECT</b>.</dd> 
<dt><b>XmNfontList</b></dt> 
<dd>Specifies the font list associated with the list items. <b>XmNfontList</b> is obsolete and exists only for compatibility with previous releases. You should now use <b>XmNrenderTable</b> instead of <b>XmNfontList</b>. If both are specified, the render table will take precedence. The font list is used in conjunction with the <b>XmNvisibleItemCount</b> resource to determine the height of the List widget. If this value is NULL at initialization, the parent hierarchy of the widget is searched for a widget that holds the <b>XmQTspecifyRenderTable</b> trait. If such an ancestor is found, the font list is initialized to the <b>XmTEXT_RENDER_TABLE</b> value of the ancestor widget. If no such widget is found, the default is implementation dependent. Refer to <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) for more information on a font list structure.</dd> 
<dt><b>XmNitemCount</b></dt> 
<dd>Specifies the total number of items. The value must be the number of items in <b>XmNitems</b> and must not be negative. It is automatically updated by the list whenever an item is added to or deleted from the list.</dd> 
<dt><b>XmNitems</b></dt> 
<dd>Points to an array of compound strings that are to be displayed as the list items. Refer to <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3) for more information on the creation and structure of compound strings. <b>XtGetValues</b> for this resource returns the list items themselves, not a copy of the list items. The application must not free the returned items.</dd> 
<dt><b>XmNlistMarginHeight</b></dt> 
<dd>Specifies the height of the margin between the list border and the items.</dd> 
<dt><b>XmNlistMarginWidth</b></dt> 
<dd>Specifies the width of the margin between the list border and the items.</dd> 
<dt><b>XmNlistSizePolicy</b></dt> 
<dd>Controls the reaction of the List when an item grows horizontally beyond the current size of the list work area. If the value is <b>XmCONSTANT</b>, the list viewing area does not grow, and a horizontal ScrollBar is added for a List whose parent is a ScrolledWindow. If this resource is set to <b>XmVARIABLE</b>, the List grows to match the size of the longest item, and no horizontal ScrollBar appears.</dd> 
 
<dd>When the value of this resource is <b>XmRESIZE_IF_POSSIBLE</b>, the List attempts to grow or shrink to match the width of the widest item. If it cannot grow to match the widest size, a horizontal ScrollBar is added for a List whose parent is a ScrolledWindow if the longest item is wider than the list viewing area.</dd> 
 
<dd>The size policy must be set at the time the List widget is created. It cannot be changed at a later time through <b>XtSetValues</b>.</dd> 
<dt><b>XmNlistSpacing</b></dt> 
<dd>Specifies the spacing between list items. This spacing increases by the value of the <b>XmNhighlightThickness</b> resource in Primitive.</dd> 
<dt><b>XmNmatchBehavior</b></dt> 
<dd>Specifies the matching behavior followed by XmList. The current values are <b>XmNONE</b> and <b>XmQUICK_NAVIGATE</b>, as follows:</dd>
</dl> <dl> 
<dt><b>XmNONE</b></dt> 
<dd>Specifies that the typed in characters are ignored.</dd> 
<dt><b>XmQUICK_NAVIGATE</b></dt> 
<dd>Specifies that 1-character navigation shall be supported when List has focus. If the typed character is the initial character of some set of items in List, the first of those items following the current item will be navigated to (become the current item). If all such items precede the current item, the first such item becomes the current item. Subsequently, typing the same character will cyclically navigate among the items with the same first character.</dd>
</dl> <dl> 
<dt><b>XmNmultipleSelectionCallback</b></dt> 
<dd>Specifies a list of callbacks that is called when an item is selected in multiple selection mode. The reason is <b>XmCR_MULTIPLE_SELECT</b>.</dd> 
<dt><b>XmNprimaryOwnership</b></dt> 
<dd>Specifies whether XmContainer takes ownership of the Primary selection when a selection is made inside it. This resource can take the following values:</dd>
</dl> <dl> 
<dt><b>XmOWN_NEVER</b></dt> 
<dd>Never takes ownership.</dd> 
<dt><b>XmOWN_ALWAYS</b></dt> 
<dd>Always takes ownership.</dd> 
<dt><b>XmOWN_MULTIPLE</b></dt> 
<dd>Only takes ownership is more than one element has been selected.</dd> 
<dt><b>XmOWN_POSSIBLE_MULTIPLE</b></dt> 
<dd>Only takes ownership if more than one element can be selected at a time.</dd>
</dl> <dl> 
<dt><b>XmNrenderTable</b></dt> 
<dd>Specifies the render table associated with the list items. The render table is used in conjunction with the <b>XmNvisibleItemCount</b> resource to determine the height of the List widget. If this value is NULL at initialization, List searches its parent hierarchy for a widget that holds the <b>XmQTspecifyRenderTable</b> trait. If such an ancestor is found, the render table is initialized to the <b>XmTEXT_RENDER_TABLE</b> value of the ancestor widget. If no such widget is found, the default is implementation dependent. If a font list and a render table are both specified, the render table will take precedence. Refer to <b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3) for more information on the creation and structure of a render table.</dd> 
<dt><b>XmNscrollBarDisplayPolicy</b></dt> 
<dd>Controls the display of vertical ScrollBars in a List whose parent is a ScrolledWindow. When the value of this resource is <b>XmAS_NEEDED</b>, a vertical ScrollBar is displayed only when the number of items in the List exceeds the number of visible items. When the value is <b>XmSTATIC</b>, a vertical ScrollBar is always displayed.</dd> 
<dt><b>XmNselectColor</b></dt> 
<dd>Allows the application to specify the color of the background rectangle that indicates selected text. It takes two values:</dd>
</dl> <dl> 
<dt><b>XmDEFAULT_SELECT_COLOR</b></dt> 
<dd>Causes the select color to be set to a color between the background and the bottom shadow color.</dd> 
<dt><b>XmREVERSED_GROUND_COLORS</b></dt> 
<dd>Forces the select color to the foreground color and the color of any text rendered over the select color to be in the background color.</dd> 
<dt><b>HIGHLIGHT_COLOR</b></dt> 
<dd>Forces the fill color to use the highlight color.</dd>
</dl> <dl> 
<dt><b>XmNselectedItemCount</b></dt> 
<dd>Specifies the number of strings in the selected items list. The value must be the number of items in <b>XmNselectedItems</b> and must not be negative.</dd> 
<dt><b>XmNselectedItems</b></dt> 
<dd>Points to an array of compound strings that represents the list items that are currently selected, either by the user or by the application. <b>XtGetValues</b> for this resource returns the list items themselves, not a copy of the list items. The application must not free the returned items or the array.</dd> 
 
<dd>Setting <b>XmNselectedItems</b> selects those list items that exactly match items in the given <b>XmNselectedItems</b> list. There may be additional items in <b>XmNselectedItems</b> that do not match items in the list. These items remain until <b>XmNselectedItems</b> is updated. If <b>XmNitems</b> is changed such that the list now contains items matching previously unmatched items in <b>XmNselectedItems</b>, those new items will also appear selected.</dd> 
 
<dd>Any user interaction with the list that causes at least one item to be selected or deselected and any call to <b>XmListDeleteAllItems</b>, <b>XmListDeleteItem</b>, <b>XmListDeleteItems</b>, <b>XmListDeleteItemsPos</b>, <b>XmListDeletePos</b>, <b>XmListDeletePositions</b>, <b>XmListDeselectAllItems</b>, <b>XmListDeselectItem</b>, <b>XmListDeselectPos</b>, <b>XmListSelectItem</b>, <b>XmListSelectPos</b>, or <b>XmListUpdateSelectedList</b> cause <b>XmNselectedItems</b> to be updated immediately to exactly reflect the visual state of the list. Calls to any other <b>XmList</b> functions do not affect <b>XmNselectedItems</b>.</dd> 
<dt><b>XmNselectedPositionCount</b></dt> 
<dd>Specifies the number of positions in the selected positions list. The value must be the number of items in <b>XmNselectedPositions</b></dd> 
<dt><b>XmNselectedPositions</b></dt> 
<dd>Points to an array of the positions of the selected items in the List. <b>XtGetValues</b> for this resource returns the list items themselves, not a copy of the list items. The application must not free the returned items or the array.</dd> 
<dt><b>XmNselectionMode</b></dt> 
<dd>Defines what effect keyboard navigations have on selection. The valid modes are:</dd>
</dl> <dl> 
<dt><b>XmADD_MODE</b></dt> 
<dd>Allows no navigation operations to have effect on selection, and <b>&lt;osfSelect&gt;</b> toggles the selection state of the item at the location cursor without deselecting any other selected items, except in Single Select. However, the widget cannot be put into add mode if the <b>XmNselectionPolicy</b> resource is an incompatible mode (<b>XmNselectionPolicy</b> cannot be <b>XmBROWSE_SELECT</b>).</dd> 
<dt><b>XmNORMAL_MODE</b></dt> 
<dd>Allows navigation operations and <b>&lt;osfSelect&gt;</b> to select the item at the location cursor and deselect any other selected items. However, the widget cannot be put into normal mode if the <b>XmNselectionPolicy</b> resource is an incompatible mode (<b>XmNselectionPolicy</b> cannot be <b>XmSINGLE_SELECT</b> or <b>XmMULTIPLE_SELECT</b>).</dd>
</dl> <dl> 
<dt><b>XmNselectionPolicy</b></dt> 
<dd>Defines the interpretation of the selection action. This can be one of the following:</dd>
</dl> <dl> 
<dt><b>XmSINGLE_SELECT</b></dt> 
<dd>Allows only single selections</dd> 
<dt><b>XmMULTIPLE_SELECT</b></dt> 
<dd>Allows multiple selections</dd> 
<dt><b>XmEXTENDED_SELECT</b></dt> 
<dd>Allows extended selections</dd> 
<dt><b>XmBROWSE_SELECT</b></dt> 
<dd>Allows drag-and-browse functionality</dd>
</dl> <dl> 
<dt><b>XmNsingleSelectionCallback</b></dt> 
<dd>Specifies a list of callbacks that is called when an item is selected in single selection mode. The reason is <b>XmCR_SINGLE_SELECT</b>.</dd> 
<dt><b>XmNstringDirection</b></dt> 
<dd>Is a synthetic resource for setting <b>XmNlayoutDirection</b>. The values for this resource are <b>XmSTRING_DIRECTION_L_TO_R</b> and <b>XmSTRING_DIRECTION_R_TO_L</b>. Refer to the <b>XmNlayoutDirection</b> resource description. The <b>XmNstringDirection</b> resource is obsoleted by <b>XmNlayoutDirection</b>, but is kept here for backward compatibility.</dd> 
<dt><b>XmNtopItemPosition</b></dt> 
<dd>Specifies the position of the item that is the first visible item in the list. Setting this resource is equivalent to calling the <b>XmListSetPos</b> function. The position of the first item in the list is 1; the position of the second item is 2; and so on. A position of 0 (zero) specifies the last item in the list. The value must not be negative.</dd> 
<dt><b>XmNvisibleItemCount</b></dt> 
<dd>Specifies the number of items that can fit in the visible space of the list work area. The List uses this value to determine its height. The value must be greater than 0 (zero).</dd>
</dl> <h3>Inherited Resources</h3>
<p>List inherits behavior and resources from the superclasses described in the following tables. For a complete description of each resource, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmPrimitive Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNconvertCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightOnEnter</td> <td style="border-right-style: solid;">XmCHighlightOnEnter</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightThickness</td> <td style="border-right-style: solid;">XmCHighlightThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpopupHandlerCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen *</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table> <h3>Callback Information</h3>
<p>List defines a new callback structure. The application must first look at the reason field and use only the structure members that are valid for that particular reason, because not all fields are relevant for every possible reason. The callback structure is defined as follows:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        XmString <i>item</i>;
        int <i>item_length</i>;
        int <i>item_position</i>;
        XmString *<i>selected_items</i>;
        int <i>selected_item_count</i>;
        int *<i>selected_item_positions</i>;
        char <i>selection_type</i>;
        unsigned char <i>auto_selection_type</i>;
} XmListCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL.</dd> 
<dt><i>item</i></dt> 
<dd>The last item selected at the time of the <i>event</i> that caused the callback. <i>item</i> points to a temporary storage space that is reused after the callback is finished. Therefore, if an application needs to save the item, it should copy the item into its own data space.</dd> 
<dt><i>item_length</i></dt> 
<dd>The length in bytes of <i>item</i>. This member is obsolete and exists for compatibility with earlier releases.</dd> 
<dt><i>item_position</i></dt> 
<dd>The position (plus one) of <i>item</i> in the List's <b>XmNitems</b> array. An <i>item_position</i> value of one symbolizes the first element in the list.</dd> 
<dt><i>selected_items</i></dt> 
<dd>A list of items selected at the time of the <i>event</i> that caused the callback. <i>selected_items</i> points to a temporary storage space that is reused after the callback is finished. Therefore, if an application needs to save the selected list, it should copy the list into its own data space.</dd> 
<dt><i>selected_item_count</i></dt> 
<dd>The number of items in the <i>selected_items</i> list. This number must be non-negative.</dd> 
<dt><i>selected_item_positions</i></dt> 
<dd>An array of integers, one for each selected item, representing the position of each selected item in the List's <b>XmNitems</b> array. <i>selected_item_positions</i> points to a temporary storage space that is reused after the callback is finished. Therefore, if an application needs to save this array, it should copy the array into its own data space.</dd> 
<dt><i>selection_type</i></dt> 
<dd>Indicates that the most recent extended selection was the initial selection (<b>XmINITIAL</b>), a modification of an existing selection (<b>XmMODIFICATION</b>), or an additional noncontiguous selection (<b>XmADDITION</b>).</dd> 
<dt><b>auto_selection_type</b></dt> 
<dd>Indicates the type of automatic selection callback. The types of callbacks include the following:</dd>
</dl> <dl> 
<dt><b>XmAUTO_BEGIN</b></dt> 
<dd>Indicates the beginning of automatic selection.</dd> 
<dt><b>XmAUTO_MOTION</b></dt> 
<dd>Indicates that there is a button drag selection.</dd> 
<dt><b>XmAUTO_CANCEL</b></dt> 
<dd>Indicates that the new selection is cancelled.</dd> 
<dt><b>XmAUTO_NO_CHANGE</b></dt> 
<dd>Indicates that the currently selected item matches the initial item.</dd> 
<dt><b>XmAUTO_CHANGE</b></dt> 
<dd>Indicates that the currently selected item does not match the initial item.</dd>
</dl> <p>The following table describes the reasons for which the individual callback structure fields are valid.</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>Reason</b></td> <td><b>Valid Fields</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_SINGLE_SELECT</td> <td><i>reason, event, item, item_length, item_position</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_DEFAULT_ACTION</td> <td><i>reason, event, item, item_length, item_position, selected_items, selected_item_count, selected_item_positions</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_BROWSE_SELECT</td> <td><i>reason, event, item, item_length, item_position</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_MULTIPLE_SELECT</td> <td><i>reason, event, item, item_length, item_position, selected_items, selected_item_count, selected_item_positions</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_EXTENDED_SELECT</td> <td><i>reason, event, item, item_length, item_position, selected_items, selected_item_count, selected_item_positions, selection_type</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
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
<dd>Contains information about the location where data is to be transferred. The value is always NULL when the selection is <b>SECONDARY</b> or <b>CLIPBOARD</b>. If the value is NULL, the data is to be inserted at the widget's cursor position. Otherwise, the value is an integer representing the position in the List where the items are to be transferred. A value of 1 makes the first new item the first item in the list; a value of 2 makes it the second item; and so on. Once <b>XmTransferDone</b> procedures start to be called, <b>location_data</b> will no longer be stable.</dd> 
<dt><i>time</i></dt> 
<dd>Indicates the time when the transfer operation began.</dd>
</dl> <h3>Translations</h3>
<p><b>XmList</b> includes translations from Primitive. The <b>XmList</b> translations are described in the following list.</p>
<p>The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>&lt;Btn1&gt;</b><b>&lt;Motion&gt;</b>:</dt> 
<dd>ListButtonMotion()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ListBeginExtend()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ListEndExtend()</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ListBeginToggle()</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ListEndToggle()</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>ListBeginSelect()</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>ListEndSelect()</dd> 
<dt><b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>ListProcessDrag()</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>ListBeginDataExtend()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>ListBeginData()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>ListBeginLine()</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>ListEndDataExtend()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>ListEndData()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>ListEndLine()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageLeft&gt;</b>:</dt> 
<dd>ListLeftPage()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>ListLeftPage()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>ListPrevPage()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageRight&gt;</b>:</dt> 
<dd>ListRightPage()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>ListRightPage()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>ListNextPage()</dd> 
<dt><b>s</b> <b>&lt;KeyDown&gt;</b><b>&lt;osfSelect&gt;</b><b>:</b></dt> 
<dd>ListKbdBeginExtend()</dd> 
<dt><b>:</b><b>&lt;KeyDown&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>ListKbdBeginSelect()</dd> 
<dt><b>:s</b> <b>&lt;KeyUp&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>ListKbdEndExtend()</dd> 
<dt><b>:</b><b>&lt;KeyUp&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>ListKbdEndSelect()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfSelectAll&gt;</b>:</dt> 
<dd>ListKbdSelectAll()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDeselectAll&gt;</b>:</dt> 
<dd>ListKbdDeSelectAll()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfActivate&gt;</b>:</dt> 
<dd>ListKbdActivate()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfAddMode&gt;</b>:</dt> 
<dd>ListAddMode()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfHelp&gt;</b>:</dt> 
<dd>PrimitiveHelp()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCancel&gt;</b>:</dt> 
<dd>ListKbdCancel()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>ListLeftPage()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>ListLeftChar()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>ListRightPage()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>ListRightChar()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>ListExtendPrevItem()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>ListPrevItem()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>ListExtendNextItem()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>ListNextItem()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>ListCopyToClipboard()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCopy&gt;</b>:</dt> 
<dd>ListCopyToClipboard()</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>slash</b>:</dt> 
<dd>ListKbdSelectAll()</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>backslash</b>:</dt> 
<dd>ListKbdDeSelectAll()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>PrimitivePrevTabGroup()</dd> 
<dt><b>∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>PrimitiveNextTabGroup()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>ListKbdActivate()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;KeyDown&gt;</b><b>space</b>:</dt> 
<dd>ListKbdBeginSelect()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;KeyUp&gt;</b><b>space</b>:</dt> 
<dd>ListKbdEndSelect()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;KeyDown&gt;</b><b>space</b>:</dt> 
<dd>ListKbdBeginExtend()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;KeyUp&gt;</b><b>space</b>:</dt> 
<dd>ListKbdEndExtend()</dd> 
<dt><b>&lt;Key&gt;</b>:</dt> 
<dd>ListQuickNavigate()</dd>
</dl>
<p>The List button event translations are modified when Display's <b>XmNenableBtn1Transfer</b> resource does not have a value of <b>XmOFF</b> (in other words, it is either <b>XmBUTTON2_TRANSFER</b> or <b>XmBUTTON2_ADJUST</b>). This option allows the actions for selection and transfer to be integrated on <b>&lt;Btn1&gt;</b>, and the actions for extending the selection can be bound to <b>&lt;Btn2&gt;</b>. The actions for <b>&lt;Btn1&gt;</b> that are defined above still apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is not selected. The following actions apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is selected:</p>
<dl> 
<dt><b>&lt;Btn1Motion&gt;</b><b>:</b></dt> 
<dd>ListProcessBtn1(<b>ListButtonMotion</b>)</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b></dt> 
<dd>ListProcessBtn1(<b>ListBeginExtend</b>)</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b></dt> 
<dd>ListProcessBtn1(<b>ListEndExtend</b>)</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b></dt> 
<dd>ListProcessBtn1(<b>ListBeginToggle</b>)</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b></dt> 
<dd>ListProcessBtn1(<b>ListEndToggle</b>)</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b></dt> 
<dd>ListProcessBtn1(<b>ListBeginSelect</b>)</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b></dt> 
<dd>ListProcessBtn1(<b>ListEndSelect</b>)</dd>
</dl>
<p>When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_ADJUST</b>, the following actions apply:</p>
<dl> 
<dt><b>&lt;Btn2Down&gt;</b><b>:</b></dt> 
<dd>ListProcessBtn2(<b>ListBeginExtend</b>)</dd> 
<dt><b>&lt;Btn2Motion&gt;</b><b>:</b></dt> 
<dd>ListProcessBtn2(<b>ListButtonMotion</b>)</dd> 
<dt><b>&lt;Btn2Up&gt;</b><b>:</b></dt> 
<dd>ListProcessBtn2(<b>ListEndExtend</b>)</dd>
</dl> <h3>Action Routines</h3>
<p>The <b>XmList</b> action routines are described in the following list. The current selection is always shown with inverted colors.</p>
<dl> 
<dt>ListAddMode():</dt> 
<dd>Toggles the state of Add Mode for keyboard selection.</dd> 
<dt>ListBeginData():</dt> 
<dd>Moves the location cursor to the first item in the list. In Normal Mode, this also deselects any current selection, selects the first item in the list, and calls the appropriate selection callbacks (<b>XmNbrowseSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, <b>XmNextendedSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>).</dd> 
<dt>ListBeginDataExtend():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b> or <b>XmEXTENDED_SELECT</b>, this action moves the location cursor to the first item in the list.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action does the following: If an extended selection has been made from the current anchor point, restores the selection state of the items in that range to their state before the extended selection was done; changes the selection state of the first item and all items between it and the current anchor point to the state of the item at the current anchor point; calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
<dt>ListBeginExtend():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action does the following: If an extended selection has been made from the current anchor point, restores the selection state of the items in that range to their state before the extended selection was done, and changes the selection state of the item under the pointer and all items between it and the current anchor point to the state of the item at the current anchor point. If <b>XmNautomaticSelection</b> is set to True, this action calls the <b>XmNextendedSelectionCallback</b> callbacks. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>.</dd> 
<dt>ListBeginLine():</dt> 
<dd>Moves the horizontal scroll region to the beginning of the line.</dd> 
<dt>ListBeginSelect():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, deselects any current selection and toggles the selection state of the item under the pointer.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, deselects any current selection and selects the item under the pointer. If <b>XmNautomaticSelection</b> is set to True, calls the <b>XmNbrowseSelectionCallback</b> callbacks. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b>, toggles the selection state of the item under the pointer. Any previous selections remain.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action deselects any current selection, selects the item under the pointer, and sets the current anchor at that item. If <b>XmNautomaticSelection</b> is set to True, this action calls the <b>XmNextendedSelectionCallback</b> callbacks. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>.</dd> 
<dt>ListBeginToggle():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action moves the current anchor to the item under the pointer without changing the current selection. If the item is unselected, this action selects it; if the item is selected, this action unselects it. If <b>XmNautomaticSelection</b> is set to True, this action calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
 
<dd>Otherwise, the list takes keyboard focus. No other action occurs. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>.</dd> 
<dt>ListButtonMotion():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, this action deselects any current selection and selects the item under the pointer. If <b>XmNautomaticSelection</b> is set to True and the pointer has entered a new list item, this action calls the <b>XmNbrowseSelectionCallback</b> callbacks.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action does the following: If an extended selection is being made and an extended selection has previously been made from the current anchor point, restores the selection state of the items in that range to their state before the previous extended selection was done and changes the selection state of the item under the pointer and all items between it and the current anchor point to the state of the item at the current anchor point. If <b>XmNautomaticSelection</b> is set to True and the pointer has entered a new list item, calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
 
<dd>If the pointer leaves a scrolled list, this action scrolls the list in the direction of the pointer motion. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_MOTION</b>.</dd> 
<dt>ListCopyToClipboard()</dt> 
<dd>Copies the content of the selected items to the clipboard as a single compound string with each item separated by a newline. This action calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>CLIPBOARD</b> selection.</dd> 
<dt>ListEndData():</dt> 
<dd>Moves the location cursor to the last item in the list. In Normal Mode, this also deselects any current selection, selects the last item in the list, and calls the appropriate selection callbacks (<b>XmNbrowseSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, <b>XmNextendedSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>).</dd> 
<dt>ListEndDataExtend():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b> or <b>XmEXTENDED_SELECT</b>, this action moves the location cursor to the last item in the list.</dd> 
 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action does the following: If an extended selection has been made from the current anchor point, restores the selection state of the items in that range to their state before the extended selection was done; changes the selection state of the last item and all items between it and the current anchor point to the state of the item at the current anchor point; calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
<dt>ListEndExtend():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action moves the location cursor to the last item selected or deselected and calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
 
<dd>If <b>XmNautomaticSelection</b> is set to True, then the <b>auto_selection_type</b> field of the callback will be valid. If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b> and the currently selected item position matches the position of the item that was selected before the browse selection began, or if <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> and the set of currently selected item positions matches the set of item positions selected before the extended selection began, the callback will be called with <b>auto_selection_type</b> set to <b>XmAUTO_NO_CHANGE</b>. Otherwise, it will be set to <b>XmAUTO_CHANGE</b>.</dd> 
<dt>ListEndLine():</dt> 
<dd>Moves the horizontal scroll region to the end of the line.</dd> 
<dt>ListEndSelect():</dt> 
<dd>This action moves the location cursor to the last item selected or deselected and calls the appropriate selection callbacks (<b>XmNsingleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, <b>XmNbrowseSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, <b>XmNmultipleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b>, <b>XmNextendedSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>).</dd> 
 
<dd>If <b>XmNautomaticSelection</b> is set to True, then the <b>auto_selection_type</b> field of the callback will be valid. If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b> and the currently selected item position matches the position of the item that was selected before the brose selection began, or if <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> and the set of currently selected item positions matches the set of item positions selected before the extended selection began, the callback will be called with <b>auto_selection_type</b> set to <b>XmAUTO_NO_CHANGE</b>. Otherwise, it will be set to <b>XmAUTO_CHANGE</b>.</dd> 
<dt>ListEndToggle():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, moves the location cursor to the last item selected or deselected and calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
 
<dd>If <b>XmNautomaticSelection</b> is set to True, then the <b>auto_selection_type</b> field of the callback will be valid. If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b> and the currently selected item position matches the position of the item that was selected before the browse selection began, or if <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> and the set of currently selected item positions matches the set of item positions selected before the extended selection began, the callback will be called with <b>auto_selection_type</b> set to <b>XmAUTO_NO_CHANGE</b>. Otherwise, it will be set to <b>XmAUTO_CHANGE</b>.</dd> 
<dt>ListExtendNextItem():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action does the following: If an extended selection has been made from the current anchor point, restores the selection state of the items in that range to their state before the extended selection was done; moves the location cursor to the next item and changes the selection state of the item and all items between it and the current anchor point to the state of the item at the current anchor point; calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
<dt>ListExtendPrevItem():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action does the following: If an extended selection has been made from the current anchor point, restores the selection state of the items in that range to their state before the extended selection was done; moves the location cursor to the previous item and changes the selection state of the item and all items between it and the current anchor point to the state of the item at the current anchor point; calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
<dt>ListScrollCursorVertically(<i>percentage</i><b>)</b>:</dt> 
<dd>Scrolls the line containing the insertion cursor vertically to an intermediate position in the visible window based on an input percentage. A value of 0 (zero) indicates the top of the window; a value of 100, the bottom of the window. If this action is called with no argument, the line containing the insertion cursor is scrolled vertically to a new position designated by the <i>y</i> event passed to the routine.</dd> 
<dt>ListKbdActivate():</dt> 
<dd>Calls the callbacks for <b>XmNdefaultActionCallback</b>. If the List's parent is a manager, this action passes the event to the parent.</dd> 
<dt>ListKbdBeginExtend():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, does the following: If an extended selection has been made from the current anchor point, restores the selection state of the items in that range to their state before the extended selection was done; changes the selection state of the item at the location cursor and all items between it and the current anchor point to the state of the item at the current anchor point. If <b>XmNautomaticSelection</b> is set to True, this action calls the <b>XmNextendedSelectionCallback</b> callbacks. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>&quot;.</dd> 
<dt>ListKbdBeginSelect():</dt> 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, deselects any current selection and toggles the state of the item at the location cursor. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>&quot;.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, deselects any current selection and selects the item at the location cursor. If <b>XmNautomaticSelection</b> is set to True, calls the <b>XmNbrowseSelectionCallback</b> callbacks.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b>, toggles the selection state of the item at the location cursor. Any previous selections remain.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, moves the current anchor to the item at the location cursor. In Normal Mode, this action deselects any current selection and selects the item at the location cursor. In Add Mode, this action toggles the selection state of the item at the location cursor and leaves the current selection unchanged. If <b>XmNautomaticSelection</b> is set to True, this action calls the <b>XmNextendedSelectionCallback</b> callbacks. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_BEGIN</b>&quot;.</dd> 
<dt>ListKbdCancel():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> and an extended selection is being made from the current anchor point, this action cancels the new selection and restores the selection state of the items in that range to their state before the extended selection was done. If <b>XmNautomaticSelection</b> is set to True, this action calls the <b>XmNextendedSelectionCallback</b> callbacks; otherwise, if the parent is a manager, it passes the event to the parent. The <b>auto_selection_type</b> component of the callback structure will be set to <b>XmAUTO_CANCEL</b>&quot;.</dd> 
<dt>ListKbdDeSelectAll():</dt> 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, <b>XmMULTIPLE_SELECT</b>, or <b>XmEXTENDED_SELECT</b> in Add Mode, this action deselects all items in the list. If the <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> in Normal Mode, this action deselects all items in the list (except the item at the location cursor if the shell's <b>XmNkeyboardFocusPolicy</b> is <b>XmEXPLICIT</b>). This action also calls the appropriate selection callbacks (<b>XmNsingleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, <b>XmNmultipleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b>, <b>XmNextendedSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>).</dd> 
<dt>ListKbdEndExtend():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action calls the <b>XmNextendedSelectionCallback</b> callbacks.</dd> 
 
<dd>If <b>XmNautomaticSelection</b> is set to True, then the <b>auto_selection_type</b> field of the callback will be valid. If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b> and the currently selected item position matches the position of the item that was selected before the browse selection began, or if <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> and the set of currently selected item positions matches the set of item positions selected before the extended selection began, the callback will be called with <b>auto_selection_type</b> set to <b>XmAUTO_NO_CHANGE</b>. Otherwise, it will be set to <b>XmAUTO_CHANGE</b>.</dd> 
<dt>ListKbdEndSelect():</dt> 
<dd>Calls the appropriate selection callbacks (<b>XmNsingleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, <b>XmNbrowseSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, <b>XmNmultipleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b>, <b>XmNextendedSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>).</dd> 
 
<dd>If <b>XmNautomaticSelection</b> is set to True, then the <b>auto_selection_type</b> field of the callback will be valid. If <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b> and the currently selected item position matches the position of the item that was selected before the browse selection began, or if <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> and the set of currently selected item positions matches the set of item positions selected before the extended selection began, the callback will be called with <b>auto_selection_type</b> set to <b>XmAUTO_NO_CHANGE</b>. Otherwise, it will be set to <b>XmAUTO_CHANGE</b>.</dd> 
<dt>ListKbdSelectAll():</dt> 
<dd>If <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b> or <b>XmBROWSE_SELECT</b>, this action selects the item at the location cursor. If <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b> or <b>XmMULTIPLE_SELECT</b>, it selects all items in the list. This action also calls the appropriate selection callbacks (<b>XmNsingleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmSINGLE_SELECT</b>, <b>XmNbrowseSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, <b>XmNmultipleSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmMULTIPLE_SELECT</b>, <b>XmNextendedSelectionCallback</b> when <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>).</dd> 
<dt>ListLeftChar():</dt> 
<dd>Scrolls the list one character to the left.</dd> 
<dt>ListLeftPage():</dt> 
<dd>Scrolls the list one page to the left.</dd> 
<dt>ListNextItem():</dt> 
<dd>Moves the location cursor to the next item in the list.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, this action also selects the next item, deselects any current selection, and calls the <b>XmNbrowseSelectionCallback</b> callbacks.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action in Normal Mode also selects the next item, deselects any current selection, moves the current anchor to the next item, and calls the <b>XmNextendedSelectionCallback</b> callbacks. In Add Mode, this action does not affect the selection or the anchor.</dd> 
<dt>ListNextPage():</dt> 
<dd>Scrolls the list to the next page, moving the location cursor to a new item.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, this action also selects the new item, deselects any current selection, and calls the <b>XmNbrowseSelectionCallback</b> callbacks.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action in Normal Mode also selects the new item, deselects any current selection, moves the current anchor to the new item, and calls the <b>XmNextendedSelectionCallback</b> callbacks. In Add Mode, this action does not affect the selection or the anchor.</dd> 
<dt>ListPrevItem():</dt> 
<dd>Moves the location cursor to the previous item in the list.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, this action also selects the previous item, deselects any current selection, and calls the <b>XmNbrowseSelectionCallback</b> callbacks.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action in Normal Mode also selects the previous item, deselects any current selection, moves the current anchor to the previous item, and calls the <b>XmNextendedSelectionCallback</b> callbacks. In Add Mode, this action does not affect the selection or the anchor.</dd> 
<dt>ListPrevPage():</dt> 
<dd>Scrolls the list to the previous page, moving the location cursor to a new item.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmBROWSE_SELECT</b>, this action also selects the new item, deselects any current selection, and calls the <b>XmNbrowseSelectionCallback</b> callbacks.</dd> 
 
<dd>If the <b>XmNselectionPolicy</b> is set to <b>XmEXTENDED_SELECT</b>, this action in Normal Mode also selects the new item, deselects any current selection, moves the current anchor to the new item, and calls the <b>XmNextendedSelectionCallback</b> callbacks. In Add Mode this action does not affect the selection or the anchor.</dd> 
<dt>ListProcessBtn1(<i>string</i>)</dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource is not <b>XmOFF</b>, the actions for selection and transfer are integrated on <b>&lt;Btn1&gt;</b>. When the button is not performing a transfer or drag, the action that is performed depends on the value of <i>string</i>, which can be one of the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>ListButtonMotion</b></dd> 
<dt> •</dt> 
<dd><b>ListBeginExtend</b></dd> 
<dt> •</dt> 
<dd><b>ListEndExtend</b></dd> 
<dt> •</dt> 
<dd><b>ListBeginToggle</b></dd> 
<dt> •</dt> 
<dd><b>ListEndToggle</b></dd> 
<dt> •</dt> 
<dd><b>ListBeginSelect</b></dd> 
<dt> •</dt> 
<dd><b>ListEndSelect</b></dd>
</dl> <dl> 
<dt><b>ListProcessBtn2</b></dt> 
<dd>When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_TRANSFER</b>, the actions for extending selection are bound on <b>&lt;Btn2&gt;</b>, and a drag starts immediately. When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_ADJUST</b>, the action that is performed depends on the value of <i>string</i>, which can be one of the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>ListBeginExtend</b></dd> 
<dt> •</dt> 
<dd><b>ListButtonMotion</b></dd> 
<dt> •</dt> 
<dd><b>ListEndExtend</b></dd>
</dl> <dl> 
<dt>ListProcessDrag():</dt> 
<dd>Drags the content of one or more selected list items. Each item is separated by a newline. If <b>BTransfer</b> is pressed on an unselected item, it drags only that item, excluding any other selected items. This action sets the <b>XmNconvertProc</b> of the DragContext to a function that calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>_MOTIF_DROP</b> selection.</dd> 
<dt><b>ListQuickNavigate</b></dt> 
<dd>Navigates to an item. When List's <b>XmNmatchBehavior</b> resource is <b>XmQUICK_NAVIGATE</b>, this action uses 1-character navigation to navigate. Refer to the <b>XmNmatchBehavior</b> resource for a description of how this navigation works.</dd> 
<dt>ListRightChar():</dt> 
<dd>Scrolls the list one character to the right.</dd> 
<dt>ListRightPage():</dt> 
<dd>Scrolls the list one page to the right.</dd> 
<dt>PrimitiveHelp():</dt> 
<dd>Calls the callbacks for <b>XmNhelpCallback</b> if any exist. If there are no help callbacks for this widget, this action calls the help callbacks for the nearest ancestor that has them.</dd> 
<dt>PrimitiveNextTabGroup():</dt> 
<dd>Moves the focus to the first item contained within the next tab group. If the current tab group is the last entry in the tab group list, it wraps to the beginning of the tab group list.</dd> 
<dt>PrimitivePrevTabGroup():</dt> 
<dd>Moves the focus to the first item contained within the previous tab group. If the beginning of the tab group list is reached, it wraps to the end of the tab group list.</dd>
</dl> <h3>Additional Behavior</h3>
<p>The List widget has the following additional behavior:</p>
<dl> 
<dt><b>&lt;Double Click&gt;</b></dt> 
<dd>If a button click is followed by another button click within the time span specified by the display's multiclick time, the List interprets that as a double click and calls the callbacks for <b>XmNdefaultActionCallback</b>. The item's colors invert to indicate that it is selected. The <b>XmNdoubleClickInterval</b> resource can be used to specify a time span that overrides the display's multi-click time.</dd> 
<dt><b>&lt;FocusIn&gt;</b>:</dt> 
<dd>If the focus policy is Explicit, this action sets the focus and draw the location cursor.</dd> 
<dt><b>&lt;FocusOut&gt;</b>:</dt> 
<dd>If the focus policy is Explicit, this action removes the focus and erase the location cursor.</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatelist/">XmCreateList</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatescrolledlist/">XmCreateScrolledList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistcreate/">XmFontListCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmlistadditem/">XmListAddItem</a></b>(3), <b><a href="/docs/linux/man/3-xmlistadditems/">XmListAddItems</a></b>(3), <b><a href="/docs/linux/man/3-xmlistadditemunselected/">XmListAddItemUnselected</a></b>(3), <b><a href="/docs/linux/man/3-xmlistadditemsunselected/">XmListAddItemsUnselected</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeleteallitems/">XmListDeleteAllItems</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeleteitem/">XmListDeleteItem</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeleteitems/">XmListDeleteItems</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeleteitemspos/">XmListDeleteItemsPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeletepos/">XmListDeletePos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeletepositions/">XmListDeletePositions</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeselectallitems/">XmListDeselectAllItems</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeselectitem/">XmListDeselectItem</a></b>(3), <b><a href="/docs/linux/man/3-xmlistdeselectpos/">XmListDeselectPos</a></b>(3), <b>XmListGetKbdItemPos</b> <b><a href="/docs/linux/man/3-xmlistgetmatchpos/">XmListGetMatchPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistgetselectedpos/">XmListGetSelectedPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistitemexists/">XmListItemExists</a></b>(3), <b><a href="/docs/linux/man/3-xmlistitempos/">XmListItemPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistpostobounds/">XmListPosToBounds</a></b>(3), <b><a href="/docs/linux/man/3-xmlistreplaceitems/">XmListReplaceItems</a></b>(3), <b><a href="/docs/linux/man/3-xmlistreplaceitemspos/">XmListReplaceItemsPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistreplaceitemspos/">XmListReplaceItemsPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistreplaceitemsposunselected/">XmListReplaceItemsPosUnselected</a></b>(3), <b><a href="/docs/linux/man/3-xmlistreplaceitemsunselected/">XmListReplaceItemsUnselected</a></b>(3), <b><a href="/docs/linux/man/3-xmlistselectitem/">XmListSelectItem</a></b>(3), <b><a href="/docs/linux/man/3-xmlistselectpos/">XmListSelectPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsetaddmode/">XmListSetAddMode</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsetbottomitem/">XmListSetBottomItem</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsetbottompos/">XmListSetBottomPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsethorizpos/">XmListSetHorizPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsetitem/">XmListSetItem</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsetkbditempos/">XmListSetKbdItemPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistsetpos/">XmListSetPos</a></b>(3), <b><a href="/docs/linux/man/3-xmlistupdateselectedlist/">XmListUpdateSelectedList</a></b>(3), <b><a href="/docs/linux/man/3-xmlistytopos/">XmListYToPos</a></b>(3), <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3) <b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatelist/">XmVaCreateList</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedlist/">XmVaCreateManagedList</a></b>(3).</p>
