---
title: "xmtext(3)"
name: "xmtext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtext/"
description: "XmText – The Text widget class \"XmText\" \"widget class\" \"Text\""
---

<p><b>XmText</b> – The Text widget class &quot;XmText&quot; &quot;widget class&quot; &quot;Text&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Text.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Text provides a single-line and multiline text editor for customizing both user and programmatic interfaces. It can be used for single-line string entry, forms entry with verification procedures, and full-window editing. It provides an application with a consistent editing system for textual data. The screen's textual data adjusts to the application writer's needs.</p>
<p>Text provides separate callback lists to verify movement of the insert cursor, modification of the text, and changes in input focus. Each of these callbacks provides the verification function with the widget instance, the event that caused the callback, and a data structure specific to the verification type. From this information, the function can verify if the application considers this to be a legitimate state change and can signal the widget whether to continue with the action.</p>
<p>The user interface tailors a new set of translations. The default translations provide key bindings for insert cursor movement, deletion, insertion, and selection of text.</p>
<p>Text allows the user to select regions of text. Selection is based on the model specified in the <i>Inter-Client</i> <i>Communication Conventions Manual</i> (ICCCM). Text supports primary and secondary selection.</p>
<p>In some Asian languages, texts are drawn vertically. Also, some characters are displayed with 90-degree clockwise rotation, and other characters are mapped to vertical glyphs that differ from the normal horizaontal glyphs. Information about which characters require rotation or mapping to vertical glyphs is specified in the X Locale Database (NLS databases) and handled by X library, depending on <b>XNOrientation</b> <b>XOC</b> values. <b>XmText</b> widget should also handle the vertically aligned lines as for editing, entering, or selecting texts.</p>
<p>The vertical writing feature of the <b>XmText</b> widget is enabled when the <b>XmTOP_TO_BOTTOM</b> value is specified for the <b>XmNlayoutDirection</b> resource of the <b>XmText</b> widget. In that case, the horizontal scroll bar is displayed on the bottom of the <b>XmText</b> widget and the vertical scroll bar is displayed on the left side.</p> <h3>Mouse Selection</h3>
<p>The Text widget allows text to be edited, inserted, and selected. The user can cut, copy, and paste text by using the clipboard, primary transfer, or secondary transfer. Text also provides a Drag and Drop facility that enables the user to copy or move data within Text or to a different widget. When keyboard focus policy is set to EXPLICIT, the widget that receives focus is the destination widget. In POINTER mode, any keyboard or mouse operation (except secondary selection) in an editable widget establishes that widget as the destination.</p>
<p>If a destination widget becomes insensitive or uneditable, it forfeits its destination status. In EXPLICIT mode, when a widget becomes insensitive, the focus moves to another widget. If that widget is editable, it becomes the destination widget; otherwise, there is no destination widget. The text of any insensitive Text widget is stippled, indicating its state to the user.</p>
<p>The insertion cursor, displayed as an I-beam, shows where input is inserted. Input is inserted just before the insertion cursor.</p>
<p>Text uses the <b>XmQTnavigator</b>, <b>XmQTspecifyRenderTable</b>, and <b>XmQTscrollFrame</b> traits, and holds the <b>XmQTaccessTextual</b> and <b>XmQTtransfer</b> traits. The widget checks its parent for the <b>XmQTscrollFrame</b> trait. If this trait does not exist, then the widget has no scrolling. If the trait does exist, and the ScrollFrame widget has not been initialized, the widget creates two navigators and sets up the scrollbars.</p>
<p>If an application or widget calls the <b>setValue</b> trait method of <b>XmQTaccessTextual</b>, then <b>XmText</b> will call <b>XmTextSetString</b> to set the string value.</p> <h3>Classes</h3>
<p>Text inherits behavior, resources, and traits from <b>Core</b> and <b>XmPrimitive</b>.</p>
<p>The class pointer is <b>xmTextWidgetClass</b>.</p>
<p>The class name is <b>XmText</b>.</p> <h3>Data Transfer Behavior</h3>
<p>Text supports transfer of the primary, secondary, and clipboard selections and dragging of selected text from the widget. Text can also be the destination for the primary, secondary, and clipboard selections, and it supports dropping of data being dragged onto the widget.</p>
<p>When the <b>XmNconvertCallback</b> procedures are called, the <b>location_data</b> member of the <b>XmConvertCallbackStruct</b> member is NULL if the selected text is being transferred. If the entire text, not the selected text, is being transferred, the value of this member is the widget ID of the Text widget.</p>
<p>As a source of data, Text supports the following targets and associated conversions of data to these targets:</p>
<dl> 
<dt><i>locale</i></dt> 
<dd>If the <i>locale</i> target matches the widget's locale, the widget transfers the selected text in the encoding of the locale.</dd> 
<dt><b>COMPOUND_TEXT</b></dt> 
<dd>The widget transfers the selected text as type <b>COMPOUND_TEXT</b>.</dd> 
<dt><b>STRING</b></dt> 
<dd>The widget transfers the selected text as type <b>STRING</b>.</dd> 
<dt><b>TEXT</b></dt> 
<dd>If the selected text is fully convertible to the encoding of the locale, the widget transfers the selected text in the encoding of the locale. Otherwise, the widget transfers the selected text as type <b>COMPOUND_TEXT</b>.</dd> 
<dt><b>UTF8_STRING</b></dt> 
<dd>The widget transfers the selected text as type <b>UTF8_STRING</b>.</dd> 
<dt><b>DELETE</b></dt> 
<dd>The widget deletes the selected text.</dd> 
<dt><b>_MOTIF_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets to which the widget can convert data to be placed on the clipboard immediately. If the selected text is fully convertible to <b>STRING</b>, these include <b>STRING</b>; otherwise, they include <b>COMPOUND_TEXT</b>.</dd> 
<dt><b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports for delayed transfer for the <b>CLIPBOARD</b> selection. This widget currently supplies no targets for <b>_MOTIF_DEFERRED_CLIPBOARD_TARGETS</b>.</dd> 
<dt><b>_MOTIF_EXPORT_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets to be used as the value of the DragContext's <b>XmNexportTargets</b> in a drag-and-drop transfer. These include <b>COMPOUND_TEXT</b>, <b>UTF8_STRING</b>, the encoding of the locale, <b>STRING</b>, <b>TEXT</b>, <b>BACKGROUND</b>, and <b>FOREGROUND</b>.</dd> 
<dt><b>_MOTIF_LOSE_SELECTION</b></dt> 
<dd>The widget takes the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>When losing the <b>PRIMARY</b> selection, it unhighlights the selected text and calls the <b>XmNlosePrimaryCallback</b> procedures.</dd> 
<dt> •</dt> 
<dd>When losing the <b>SECONDARY</b> selection, it removes the secondary selection highlight.</dd> 
<dt> •</dt> 
<dd>When losing the <b>_MOTIF_DESTINATION</b> selection, if the widget does not have focus, it changes the cursor to indicate that the widget is no longer the destination.</dd>
</dl> <p>As a source of data, Text also supports the following standard Motif targets:</p>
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
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports. These include the standard targets in this list. These also include <b>COMPOUND_TEXT</b>, <b>UTF8_STRING</b>, the encoding of the locale, <b>STRING</b>, and <b>TEXT</b>.</dd> 
<dt><b>TIMESTAMP</b></dt> 
<dd>The widget transfers the timestamp used to acquire the selection as type <b>INTEGER</b>.</dd> 
<dt><b>_MOTIF_RENDER_TABLE</b></dt> 
<dd>The widget transfers <b>XmNrenderTable</b> if it exists, or else the default text render table, as type <b>STRING</b>.</dd> 
<dt><b>_MOTIF_ENCODING_REGISTRY</b></dt> 
<dd>The widget transfers its encoding registry as type <b>STRING</b>. The value is a list of NULL separated items in the form of tag encoding pairs. This target symbolizes the transfer target for the Motif Segment Encoding Registry. Widgets and applications can use this Registry to register text encoding formats for specified render table tags. Applications access this Registry by calling <b>XmRegisterSegmentEncoding</b> and <b>XmMapSegmentEncoding</b>.</dd>
</dl>
<p>As a destination for data, Text chooses a target and requests conversion of the selection to that target. If the encoding of the locale is present in the list of available targets, Text chooses a requested target from the available targets in the following order of preference:</p>
<dl> 
<dt> 1.</dt> 
<dd>The encoding of the locale</dd> 
<dt> 2.</dt> 
<dd><b>TEXT</b></dd> 
<dt> 4.</dt> 
<dd><b>UTF8_STRING</b></dd> 
<dt> 3.</dt> 
<dd><b>COMPOUND_TEXT</b></dd> 
<dt> 4.</dt> 
<dd><b>STRING</b></dd>
</dl>
<p>If the encoding of the locale is not present in the list of available targets, Text chooses a requested target from the available targets in the following order of preference:</p>
<dl> 
<dt> 4.</dt> 
<dd><b>UTF8_STRING</b></dd> 
<dt> 1.</dt> 
<dd><b>COMPOUND_TEXT</b></dd> 
<dt> 2.</dt> 
<dd><b>STRING</b></dd>
</dl> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lowercase or uppercase, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmText Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNactivateCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNautoShowCursorPosition</td> <td style="border-right-style: solid;">XmCAutoShowCursorPosition</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcursorPosition</td> <td style="border-right-style: solid;">XmCCursorPosition</td> <td style="border-right-style: solid;">XmTextPosition</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcursorPositionVisible</td> <td style="border-right-style: solid;">XmCCursorPositionVisible</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestinationCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNeditable</td> <td style="border-right-style: solid;">XmCEditable</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNeditMode</td> <td style="border-right-style: solid;">XmCEditMode</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">XmSINGLE_LINE_EDIT</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNfocusCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNgainPrimaryCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlosePrimaryCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlosingFocusCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginHeight</td> <td style="border-right-style: solid;">XmCMarginHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">5</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginWidth</td> <td style="border-right-style: solid;">XmCMarginWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">5</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmaxLength</td> <td style="border-right-style: solid;">XmCMaxLength</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">largest integer</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmodifyVerifyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmodifyVerifyCallbackWcs</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmotionVerifyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmtotalLines</td> <td style="border-right-style: solid;">XmCTotalLines</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsource</td> <td style="border-right-style: solid;">XmCSource</td> <td style="border-right-style: solid;">XmTextSource</td> <td style="border-right-style: solid;">Default source</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopCharacter</td> <td style="border-right-style: solid;">XmCTopCharacter</td> <td style="border-right-style: solid;">XmTextPosition</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalue</td> <td style="border-right-style: solid;">XmCValue</td> <td style="border-right-style: solid;">String</td> <td style="border-right-style: solid;">&quot;&quot;</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalueChangedCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalueWcs</td> <td style="border-right-style: solid;">XmCvalueWcs</td> <td style="border-right-style: solid;">wchar_t *</td> <td style="border-right-style: solid;">(wchar_t *)&quot;&quot;</td> <td>CSG1</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNverifyBell</td> <td style="border-right-style: solid;">XmCVerifyBell</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr>
</table>
<p>1 This resource cannot be set in a resource file.</p>
<dl> 
<dt><b>XmNactivateCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when the user invokes an event that calls the activate() action. The type of the structure whose address is passed to this callback is <b>XmAnyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_ACTIVATE</b>.</dd> 
<dt><b>XmNautoShowCursorPosition</b></dt> 
<dd>Ensures that the visible text contains the insert cursor when set to True. If the insert cursor changes, the contents of Text may scroll in order to bring the insertion point into the window. Setting this resource to False, however, does not ensure that Text will not scroll.</dd> 
<dt><b>XmNcursorPosition</b></dt> 
<dd>Indicates the position in the text where the current insert cursor is to be located. Position is determined by the number of characters from the beginning of the text. The first character position is 0 (zero).</dd> 
<dt><b>XmNcursorPositionVisible</b></dt> 
<dd>If the widget has an <b>XmPrintShell</b> as one of its ancestors, then the default value is <b>False</b>; otherwise, it is <b>True</b>.</dd> 
<dt><b>XmNdestinationCallback</b></dt> 
<dd>Specifies a list of callbacks called when the widget is the destination of a transfer operation. The type of the structure whose address is passed to these callbacks is <b>XmDestinationCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNeditable</b></dt> 
<dd>When set to True, indicates that the user can edit the text string. Prohibits the user from editing the text when set to False.</dd> 
 
<dd>When <b>XmNeditable</b> is used on a widget it sets the dropsite to <b>XmDROP_SITE_ACTIVE</b>.</dd> 
<dt><b>XmNeditMode</b></dt> 
<dd>Specifies the set of keyboard bindings used in Text. The default, <b>XmSINGLE_LINE_EDIT</b>, provides the set of key bindings to be used in editing single-line text. <b>XmMULTI_LINE_EDIT</b> provides the set of key bindings to be used in editing multiline text.</dd> 
 
<dd>The results of placing a Text widget inside a ScrolledWindow when the Text's <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b> are undefined.</dd> 
<dt><b>XmNfocusCallback</b></dt> 
<dd>Specifies the list of callbacks called when Text accepts input focus. The type of the structure whose address is passed to this callback is <b>XmAnyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_FOCUS</b>.</dd> 
<dt><b>XmNgainPrimaryCallback</b></dt> 
<dd>Specifies the list of callbacks called when an event causes the Text widget to gain ownership of the primary selection. The reason sent by the callback is <b>XmCR_GAIN_PRIMARY</b>.</dd> 
<dt><b>XmNlosePrimaryCallback</b></dt> 
<dd>Specifies the list of callbacks called when an event causes the Text widget to lose ownership of the primary selection. The reason sent by the callback is <b>XmCR_LOSE_PRIMARY</b>.</dd> 
<dt><b>XmNlosingFocusCallback</b></dt> 
<dd>Specifies the list of callbacks called before Text loses input focus. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt><b>XmNmarginHeight</b></dt> 
<dd>Specifies the distance between the top edge of the widget window and the text, and between the bottom edge of the widget window and the text.</dd> 
<dt><b>XmNmarginWidth</b></dt> 
<dd>Specifies the distance between the left edge of the widget window and the text, and between the right edge of the widget window and the text.</dd> 
<dt><b>XmNmaxLength</b></dt> 
<dd>Specifies the maximum length of the text string that can be entered into text from the keyboard. This value must be nonnegative. Strings that are entered by using the <b>XmNvalue</b> resource or the <b>XmTextSetString</b> function ignore this resource.</dd> 
<dt><b>XmNmodifyVerifyCallback</b></dt> 
<dd>Specifies the list of callbacks called before text is deleted from or inserted into Text. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_MODIFYING_TEXT_VALUE</b>. When multiple Text widgets share the same source, only the widget that initiates the source change will generate <b>XmNmodifyVerifyCallback</b>.</dd> 
 
<dd>If both <b>XmNmodifyVerifyCallback</b> and <b>XmNmodifyVerifyCallbackWcs</b> are registered callback lists, the procedure(s) in the <b>XmNmodifyVerifyCallback</b> list is always executed first; and the resulting data, which may have been modified, is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callback routines.</dd> 
<dt><b>XmNmodifyVerifyCallbackWcs</b></dt> 
<dd>Specifies the list of callbacks called before text is deleted from or inserted into Text. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStructWcs</b>. The reason sent by the callback is <b>XmCR_MODIFYING_TEXT_VALUE</b>. When multiple Text widgets share the same source, only the widget that initiates the source change will generate the <b>XmNmodifyVerifyCallbackWcs</b>.</dd> 
 
<dd>If both <b>XmNmodifyVerifyCallback</b> and <b>XmNmodifyVerifyCallbackWcs</b> are registered callback lists, the procedure(s) in the <b>XmNmodifyVerifyCallback</b> list is always executed first; and the resulting data, which may have been modified, is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callback routines.</dd> 
<dt><b>XmNmotionVerifyCallback</b></dt> 
<dd>Specifies the list of callbacks called before the insert cursor is moved to a new position. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_MOVING_INSERT_CURSOR</b>. It is possible for more than one <b>XmNmotionVerifyCallback</b> to be generated from a single action.</dd> 
<dt><b>XmNsource</b></dt> 
<dd>Specifies the source with which the widget displays text. If no source is specified, the widget creates a default string source. This resource can be used to share text sources between Text widgets.</dd> 
<dt><b>XmNtopCharacter</b></dt> 
<dd>Displays the position of text at the top of the window. Position is determined by the number of characters from the beginning of the text. The first character position is 0 (zero).</dd> 
 
<dd>If the <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, the line of text that contains the top character is displayed at the top of the widget without shifting the text left or right. <b>XtGetValues</b> for <b>XmNtopCharacter</b> returns the position of the first character in the line that is displayed at the top of the widget.</dd> 
<dt><b>XmNtotalLines</b></dt> 
<dd>Indicates the number of lines in the text widget buffer (not necessarily visible). The initial value 1 means the text buffer is empty. The number of lines reported takes into account the <b>wordWrap</b> policy (that is, it's not simply the number of newline characters.</dd> 
<dt><b>XmNvalue</b></dt> 
<dd>Specifies the string value of the Text widget as a <b>char*</b> data value. Moves the cursor to position 0 unless a value of <b>XmNcursorPosition</b> was explicitly supplied in the argument list. If <b>XmNvalue</b> and <b>XmNvalueWcs</b> are both defined, the value of <b>XmNvalueWcs</b> supersedes that of <b>XmNvalue</b>. <b>XtGetValues</b> returns a copy of the value of the internal buffer and <b>XtSetValues</b> copies the string values into the internal buffer.</dd> 
<dt><b>XmNvalueChangedCallback</b></dt> 
<dd>Specifies the list of callbacks called after text is deleted from or inserted into Text. The type of the structure whose address is passed to this callback is <b>XmAnyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_VALUE_CHANGED</b>. When multiple Text widgets share the same source, only the widget that initiates the source change will generate the <b>XmNvalueChangedCallback</b>. This callback represents a change in the source in the Text, not in the Text widget. The <b>XmNvalueChangedCallback</b> should occur only in pairs with an <b>XmNmodifyVerifyCallback</b>, assuming that the <i>doit</i> flag in the callback structure of the <b>XmNmodifyVerifyCallback</b> is not set to False.</dd> 
<dt><b>XmNvalueWcs</b></dt> 
<dd>Specifies the string value of the Text widget as a <b>wchar_t*</b> data value. Moves the cursor to position 0 unless a value of <b>XmNcursorPosition</b> was explicitly supplied in the argument list.</dd> 
 
<dd>This resource cannot be specified in a resource file.</dd> 
 
<dd>If <b>XmNvalue</b> and <b>XmNvalueWcs</b> are both defined, the value of <b>XmNvalueWcs</b> supersedes that of <b>XmNvalue</b>. <b>XtGetValues</b> returns a copy of the value of the internal buffer encoded as a wide character string. <b>XtSetValues</b> copies the value of the wide character string into the internal buffer.</dd> 
<dt><b>XmNverifyBell</b></dt> 
<dd>Specifies whether the bell should sound when the verification returns without continuing the action. The default depends on the value of the ancestor VendorShell's <b>XmNaudibleWarning</b> resource. <table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmText Input Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNpendingDelete</td> <td>XmCPendingDelete</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNselectionArray</td> <td>XmCSelectionArray</td> <td>XtPointer</td> <td>default array</td> <td>CSG</td> </tr> <tr> <td>XmNselectionArrayCount</td> <td>XmCSelectionArrayCount</td> <td>int</td> <td>4</td> <td>CSG</td> </tr> <tr> <td>XmNselectThreshold</td> <td>XmCSelectThreshold</td> <td>int</td> <td>5</td> <td>CSG</td> </tr> </table> </dd> 
<dt><b>XmNpendingDelete</b></dt> 
<dd>Indicates that pending delete mode is on when the Boolean value is True. Pending deletion is defined as deletion of the selected text when an insertion is made.</dd> 
<dt><b>XmNselectionArray</b></dt> 
<dd>Defines the actions for multiple mouse clicks. The value of the resource is an array of <b>XmTextScanType</b> elements. <b>XmTextScanType</b> is an enumeration indicating possible actions. Each mouse click performed within some time of the previous mouse click increments the index into this array and performs the defined action for that index. (This &quot;multiclick&quot; time is specified by the operating environment, and varies among different systems. In general, it is usually set to some fraction of a second.) The possible actions in the order they occur in the default array are as follows:</dd>
</dl> <dl> 
<dt> 3.</dt> 
<dd><b>XmSELECT_POSITION</b>, which resets the insert cursor position.</dd> 
<dt> 4.</dt> 
<dd><b>XmSELECT_WORD</b>, which selects a word.</dd> 
<dt> 5.</dt> 
<dd><b>XmSELECT_LINE</b>, which selects a line of text. This action sees a line as delimited by <i>hard</i> newline characters. In other words, if the word wrap feature is on (<b>XmNwordWrap</b> is True), this will ignore the newlines automatically inserted by the widget. This is the default.</dd> 
<dt> 6.</dt> 
<dd><b>XmSELECT_OUT_LINE</b>, which selects a line of text. This action sees a line as delimited by <i>hard</i> or <i>soft</i> newline characters. In other words, if the word wrap feature is on (<b>XmNwordWrap</b> is True), the newlines automatically inserted by the widget will be treated as delimiting lines.</dd> 
<dt> 7.</dt> 
<dd><b>XmSELECT_ALL</b>, which selects all of the text.</dd>
</dl> <dl> 
<dt><b>XmNselectionArrayCount</b></dt> 
<dd>Indicates the number of elements in the <b>XmNselectionArray</b> resource. The value must not be negative.</dd> 
<dt><b>XmNselectThreshold</b></dt> 
<dd>Specifies the number of pixels of motion that is required to select the next character when selection is performed using the click-drag mode of selection. The value must not be negative. This resource also specifies whether a drag should be started and the number of pixels to start a drag when <b>Btn2Down</b> and <b>Btn1Down</b> are integrated. <table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmText Output Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNblinkRate</td> <td>XmCBlinkRate</td> <td>int</td> <td>500</td> <td>CSG</td> </tr> <tr> <td>XmNcolumns</td> <td>XmCColumns</td> <td>short</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNcursorPositionVisible</td> <td>XmCCursorPositionVisible</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNfontList</td> <td>XmCFontList</td> <td>XmFontList</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNrenderTable</td> <td>XmCRenderTable</td> <td>XmRenderTable</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNresizeHeight</td> <td>XmCResizeHeight</td> <td>Boolean</td> <td>False</td> <td>CSG</td> </tr> <tr> <td>XmNresizeWidth</td> <td>XmCResizeWidth</td> <td>Boolean</td> <td>False</td> <td>CSG</td> </tr> <tr> <td>XmNrows</td> <td>XmCRows</td> <td>short</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNwordWrap</td> <td>XmCWordWrap</td> <td>Boolean</td> <td>False</td> <td>CSG</td> </tr> </table> </dd> 
<dt><b>XmNblinkRate</b></dt> 
<dd>Specifies the blink rate of the text cursor in milliseconds. The time indicated in the blink rate relates to the time the cursor is visible and the time the cursor is invisible (that is, the time it takes to blink the insertion cursor on and off is twice the blink rate). The cursor does not blink when the blink rate is set to 0 (zero). The value must not be negative.</dd> 
<dt><b>XmNcolumns</b></dt> 
<dd>Specifies the initial width of the text window as an integer number of characters. The width equals the number of characters specified by this resource multiplied by the width as derived from the specified font. If the em-space value is available, it is used. If not, the width of the numeral &quot;0&quot; is used. If this is not available, the maximum width is used. For proportionate fonts, the actual number of characters that fit on a given line may be greater than the value specified. The value must be greater than 0 (zero). The default value depends on the value of the <b>XmNwidth</b> resource. If no width is specified the default is 20.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, and if the <b>XmText</b> widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>, this attribute is ignored. If no width is specified, the default is 1.</dd> 
<dt><b>XmNcursorPositionVisible</b></dt> 
<dd>Indicates that the insert cursor position is marked by a text cursor when the Boolean value is True.</dd> 
<dt><b>XmNfontList</b></dt> 
<dd>Specifies the font list to be used for Text. The font list is an obsolete structure and is retained only for compatibility with earlier releases of Motif. Use the render table (<b>XmNrenderTable</b>) instead of font lists wherever possible. If both are specified, the render table will take precedence. If this value is NULL at initialization, the parent hierarchy of the widget is searched for an ancestor that holds the <b>XmQTspecifyRenderTable</b> trait. If such an ancestor is found, the font list is initialized to the <b>XmTEXT_RENDER_TABLE</b> value of the ancestor widget. If no such ancestor is found, the default is implementation dependent.</dd> 
 
<dd>Text searches the font list for the first occurrence of a font set that has <b>XmFONTLIST_DEFAULT_TAG</b>. If a default element is not found, the first font set in the font list is used. If the list contains no font sets, the first font in the font list will be used. Refer to <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) for more information on a font list structure.</dd> 
<dt><b>XmNrenderTable</b></dt> 
<dd>Specifies the render table to be used in deriving a font set or font for rendering text. If both a render table and a font list are specified, the render table will take precedence. If the value of <b>XmNrenderTable</b> is NULL at initialization, the parent hierarchy of the widget is searched for an ancestor that holds the <b>XmQTspecifyRenderTable</b> trait. If such an ancestor is found, the font list is initialized to the <b>XmTEXT_RENDER_TABLE</b> value of the ancestor widget. If no such ancestor is found, the default is implementation dependent.</dd> 
 
<dd>Text searches the render table for the first occurrence of a rendition that has the tag <b>_MOTIF_DEFAULT_LOCALE</b>. If a default element is not found, the first rendition in the table is used. Refer to <b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3) for more information on the render table structure.</dd> 
<dt><b>XmNresizeHeight</b></dt> 
<dd>Indicates that Text will attempt to resize its height to accommodate all the text contained in the widget when the Boolean value is True. If the Boolean value is set to True, the text is always displayed, starting from the first position in the source, even if instructed otherwise. This attribute is ignored when the application uses a Text widget whose parent is a ScrolledWindow and when <b>XmNscrollVertical</b> is True.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this resource indicates that the text attempts to resize its height to accommodate all the text contained in the widget when the Boolean value is <b>True</b>. This attribute is ignored if <b>XmNwordWrap</b> is <b>True</b>.</dd> 
<dt><b>XmNresizeWidth</b></dt> 
<dd>Indicates that Text attempts to resize its width to accommodate all the text contained in the widget when the Boolean value is True. This attribute is ignored if <b>XmNwordWrap</b> is True.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this attribute is still effective even if <b>XmNwordWrap</b> is <b>True</b>. Also, this attribute is ignored when the application uses a text widget whose parent is a <b>ScrolledWindow</b> and <b>XmNscrollHorizaontal</b> is <b>True</b>.</dd> 
<dt><b>XmNrows</b></dt> 
<dd>Specifies the initial height of the text window measured in character heights. This attribute is ignored if the text widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>. The value must be greater than 0 (zero). The default value depends on the value of the <b>XmNheight</b> resource. If no height is specified, the default is 1.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this attribute is still effective, even if the <b>XmText</b> widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>. If no height is specified, the default is 20.</dd> 
<dt><b>XmNwordWrap</b></dt> 
<dd>Indicates that lines are to be broken at word breaks (that is, the text does not go off the right edge of the window) when the Boolean value is True. Words are defined as a sequence of characters separated by whitespace. Whitespace is defined as a space, tab, or newline. This attribute is ignored if the text widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>. Note that this resource is only valid when the widget is not a scroll one, or, if the widget is a scroll widget, that the <b>XmNscrollHorizontal</b> resource is False.</dd> 
 
<dd>Indicates that lines are to be broken at word breaks (that is, when the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, the text does not go off the bottom edge of the window) when the Boolean value is <b>True</b>.</dd>
</dl>
<p>The following resources are used only when text is created in a ScrolledWindow. See the reference page for <b>XmCreateScrolledText</b>.</p>
<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmText Scrolling Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNscrollHorizontal</td> <td>XmCScroll</td> <td>Boolean</td> <td>True</td> <td>CG</td> </tr> <tr> <td>XmNscrollLeftSide</td> <td>XmCScrollSide</td> <td>Boolean</td> <td>False</td> <td>CG</td> </tr> <tr> <td>XmNscrollTopSide</td> <td>XmCScrollSide</td> <td>Boolean</td> <td>False</td> <td>CG</td> </tr> <tr> <td>XmNscrollVertical</td> <td>XmCScroll</td> <td>Boolean</td> <td>True</td> <td>CG</td> </tr>
</table>
<p>Note in connection with this table that if the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, the default is <b>True</b>.</p>
<dl> 
<dt><b>XmNscrollHorizontal</b></dt> 
<dd>Adds a ScrollBar that allows the user to scroll horizontally through text when the Boolean value is True. This resource is forced to False when the Text widget is placed in a ScrolledWindow with <b>XmNscrollingPolicy</b> set to <b>XmAUTOMATIC</b>.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this attribute is ignored if the <b>XmText</b> widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>.</dd> 
<dt><b>XmNscrollLeftSide</b></dt> 
<dd>Indicates that the vertical ScrollBar should be placed on the left side of the scrolled text window when the Boolean value is True. This attribute is ignored if <b>XmNscrollVertical</b> is False or the Text resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this resource is still effective, even if the XmText widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>.</dd> 
<dt><b>XmNscrollTopSide</b></dt> 
<dd>Indicates that the horizontal ScrollBar should be placed on the top side of the scrolled text window when the Boolean value is True.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this attribute is ignored if <b>XmNscrollHorizontal</b> is <b>False</b> or the <b>Xmtext</b> resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>.</dd> 
<dt><b>XmNscrollVertical</b></dt> 
<dd>Adds a ScrollBar that allows the user to scroll vertically through text when the Boolean value is True. This attribute is ignored if the Text resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>. This resource is forced to False when the Text widget is placed in a ScrolledWindow with <b>XmNscrollingPolicy</b> set to <b>XmAUTOMATIC</b>.</dd> 
 
<dd>When the <b>XmNlayoutDirection</b> resource is <b>XmTOP_TO_BOTTOM</b>, this resource is still effective, even if the <b>XmText</b> widget resource <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>.</dd>
</dl> <h3>Inherited Resources</h3>
<p>Text inherits behavior and resources from the superclasses described in the following tables. For a complete description of each resource, refer to the reference page for that superclass.</p>
<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmPrimitive Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNbottomShadowColor</td> <td>XmCBottomShadowColor</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNbottomShadowPixmap</td> <td>XmCBottomShadowPixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td>XmNconvertCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNforeground</td> <td>XmCForeground</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNhelpCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNhighlightColor</td> <td>XmCHighlightColor</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNhighlightOnEnter</td> <td>XmCHighlightOnEnter</td> <td>Boolean</td> <td>False</td> <td>CSG</td> </tr> <tr> <td>XmNhighlightPixmap</td> <td>XmCHighlightPixmap</td> <td>Pixmap</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNhighlightThickness</td> <td>XmCHighlightThickness</td> <td>Dimension</td> <td>2</td> <td>CSG</td> </tr> <tr> <td>XmNlayoutDirection</td> <td>XmCLayoutDirection</td> <td>XmDirection</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNnavigationType</td> <td>XmCNavigationType</td> <td>XmNavigationType</td> <td>XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td>XmNpopupHandlerCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNshadowThickness</td> <td>XmCShadowThickness</td> <td>Dimension</td> <td>2</td> <td>CSG</td> </tr> <tr> <td>XmNtopShadowColor</td> <td>XmCTopShadowColor</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNtopShadowPixmap</td> <td>XmCTopShadowPixmap</td> <td>Pixmap</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNtraversalOn</td> <td>XmCTraversalOn</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNunitType</td> <td>XmCUnitType</td> <td>unsigned char</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNuserData</td> <td>XmCUserData</td> <td>XtPointer</td> <td>NULL</td> <td>CSG</td> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td>XmNaccelerators</td> <td>XmCAccelerators</td> <td>XtAccelerators</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNancestorSensitive</td> <td>XmCSensitive</td> <td>Boolean</td> <td>dynamic</td> <td>G</td> </tr> <tr> <td>XmNbackground</td> <td>XmCBackground</td> <td>Pixel</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNbackgroundPixmap</td> <td>XmCPixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td>XmNborderColor</td> <td>XmCBorderColor</td> <td>Pixel</td> <td>XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td>XmNborderPixmap</td> <td>XmCPixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td>XmNborderWidth</td> <td>XmCBorderWidth</td> <td>Dimension</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNcolormap</td> <td>XmCColormap</td> <td>Colormap</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNdepth</td> <td>XmCDepth</td> <td>int</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNdestroyCallback</td> <td>XmCCallback</td> <td>XtCallbackList</td> <td>NULL</td> <td>C</td> </tr> <tr> <td>XmNheight</td> <td>XmCHeight</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNinitialResourcesPersistent</td> <td>XmCInitialResourcesPersistent</td> <td>Boolean</td> <td>True</td> <td>C</td> </tr> <tr> <td>XmNmappedWhenManaged</td> <td>XmCMappedWhenManaged</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNscreen</td> <td>XmCScreen</td> <td>Screen *</td> <td>dynamic</td> <td>CG</td> </tr> <tr> <td>XmNsensitive</td> <td>XmCSensitive</td> <td>Boolean</td> <td>True</td> <td>CSG</td> </tr> <tr> <td>XmNtranslations</td> <td>XmCTranslations</td> <td>XtTranslations</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNwidth</td> <td>XmCWidth</td> <td>Dimension</td> <td>dynamic</td> <td>CSG</td> </tr> <tr> <td>XmNx</td> <td>XmCPosition</td> <td>Position</td> <td>0</td> <td>CSG</td> </tr> <tr> <td>XmNy</td> <td>XmCPosition</td> <td>Position</td> <td>0</td> <td>CSG</td> </tr>
</table> <h3>Callback Information</h3>
<p>A pointer to the following structure is passed to each callback:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
} XmAnyCallbackStruct;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback</dd>
</dl>
<p>The Text widget defines a new callback structure for use with verification callbacks. Note that not all fields are relevant for every callback reason. The application must first look at the <i>reason</i> field and use only the structure members that are valid for the particular reason. The values <i>startPos</i>, <i>endPos</i>, and <i>text</i> in the callback structure <b>XmTextVerifyCallbackStruct</b> may be modified when the callback is received, and these changes will be reflected as changes made to the source of the Text widget. (For example, all keystrokes can be converted to spaces or NULL characters when a password is entered into a Text widget.) The application programmer should not overwrite the <i>text</i> field, but should attach data to that pointer.</p>
<p>A pointer to the following structure is passed to callbacks for <b>XmNlosingFocusCallback</b>, <b>XmNmodifyVerifyCallback</b>, and <b>XmNmotionVerifyCallback</b>:</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent <i>* event</i>;
        Boolean <i>doit</i>;
        XmTextPosition <i>currInsert, newInsert</i>;
        XmTextPosition <i>startPos, endPos</i>;
        XmTextBlock <i>text</i>;
} XmTextVerifyCallbackStruct, *XmTextVerifyPtr;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL. For example, changes made to the Text widget programmatically do not have an event that can be passed to the associated callback.</dd> 
<dt><i>doit</i></dt> 
<dd>Indicates whether the action that invoked the callback is performed. Setting <i>doit</i> to False negates the action. Note that not all actions may be negated. For example, <b>XmCR_LOSING_FOCUS</b> callbacks may be beyond the control of the widget if they are produced by mouse clicks.</dd> 
<dt><i>currInsert</i></dt> 
<dd>Indicates the current position of the insert cursor.</dd> 
<dt><i>newInsert</i></dt> 
<dd>Indicates the position at which the user attempts to position the insert cursor.</dd> 
<dt><i>startPos</i></dt> 
<dd>Indicates the starting position of the text to modify. If the callback is not a modify verification callback, this value is the same as <i>currInsert</i>.</dd> 
<dt><i>endPos</i></dt> 
<dd>Indicates the ending position of the text to modify. If no text is replaced or deleted, the value is the same as <i>startPos</i>. If the callback is not a modify verification callback, this value is the same as <i>currInsert</i>.</dd> 
<dt><i>text</i></dt> 
<dd>Points to a structure of type <b>XmTextBlockRec</b>. This structure holds the textual information to be inserted.</dd>
</dl>

<pre>typedef struct
{
        char *<i>ptr</i>;
        int <i>length</i>;
        XmTextFormat <i>format</i>;
} XmTextBlockRec, *XmTextBlock;</pre> <dl> 
<dt><i>ptr</i></dt> 
<dd>Points to the text to be inserted.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length of the text to be inserted.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the text, either <b>XmFMT_8_BIT</b> or <b>XmFMT_16_BIT</b>.</dd>
</dl> <p>A pointer to the following structure is passed to callbacks for <b>XmNmodifyVerifyCallbackWcs</b>.</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Boolean <i>doit</i>;
        XmTextPosition <i>currInsert, newInsert</i>;
        XmTextPosition <i>startPos, endPos</i>;
        XmTextBlockWcs <i>text</i>;
} XmTextVerifyCallbackStructWcs, *XmTextVerifyPtrWcs;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> that triggered the callback. It can be NULL. For example, changes made to the Text widget programmatically do not have an event that can be passed to the associated callback.</dd> 
<dt><i>doit</i></dt> 
<dd>Indicates whether the action that invoked the callback is performed. Setting <i>doit</i> to False negates the action. Note that not all actions may be negated. For example, <b>XmCR_LOSING_FOCUS</b> callbacks may be beyond the control of the widget if they are produced by mouse clicks.</dd> 
<dt><i>currInsert</i></dt> 
<dd>Indicates the current position of the insert cursor.</dd> 
<dt><i>newInsert</i></dt> 
<dd>Indicates the position at which the user attempts to position the insert cursor.</dd> 
<dt><i>startPos</i></dt> 
<dd>Indicates the starting position of the text to modify. If the callback is not a modify verification callback, this value is the same as <i>currInsert</i>.</dd> 
<dt><i>endPos</i></dt> 
<dd>Indicates the ending position of the text to modify. If no text is replaced or deleted, the value is the same as <i>startPos</i>. If the callback is not a modify verification callback, this value is the same as <i>currInsert</i>.</dd> 
<dt><i>text</i></dt> 
<dd>Points to the following structure of type <b>XmTextBlockRecWcs</b>. This structure holds the textual information to be inserted.</dd>
</dl>

<pre>typedef struct
{
        wchar_t *<i>wcsptr</i>;
        int <i>length</i>;
} XmTextBlockRecWcs, *XmTextBlockWcs;</pre> <dl> 
<dt><i>wcsptr</i></dt> 
<dd>Points to the wide character text to be inserted.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the number of characters to be inserted.</dd>
</dl> <p>The following table describes the reasons for which the individual verification callback structure fields are valid. Note that the <i>event</i> field will never be valid for <b>XmCR_MOVING_INSERT_CURSOR</b>.</p>
<table style="border-style: solid;"> <tr> <td><b>Reason</b></td> <td><b>Valid Fields</b></td> </tr> <tr> <td>XmCR_LOSING_FOCUS</td> <td><i>reason, event, doit, currInsert, newInsert, startPos, endPos</i></td> </tr> <tr> <td>XmCR_MODIFYING_TEXT_VALUE</td> <td><i>reason, event, doit, currInsert, newInsert, startPos, endPos, text</i></td> </tr> <tr> <td>XmCR_MOVING_INSERT_CURSOR</td> <td><i>reason, doit, currInsert, newInsert</i></td> </tr>
</table>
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
<dd>When the selection is <b>PRIMARY</b> or <b>SECONDARY</b>, possible values are <b>XmMOVE</b>, <b>XmCOPY</b>, and <b>XmLINK</b>.</dd> 
<dt> •</dt> 
<dd>When the selection is <b>CLIPBOARD</b>, possible values are <b>XmCOPY</b> and <b>XmLINK</b>.</dd> 
<dt> •</dt> 
<dd>When the selection is <b>_MOTIF_DROP</b>, possible values are <b>XmMOVE</b>, <b>XmCOPY</b>, <b>XmLINK</b>, and <b>XmOTHER</b>. A value of <b>XmOTHER</b> means that the callback procedure must get further information from the <b>XmDropProcCallbackStruct</b> structure in the <i>destination_data</i> member.</dd>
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
<dd>Contains information about the destination. When the selection is <b>_MOTIF_DROP</b>, the callback procedures are called by the drop site's <b>XmNdropProc</b>, and <i>destination_data</i> is a pointer to the <b>XmDropProcCallbackStruct</b> structure passed to the <b>XmNdropProc</b> procedure. When the selection is <b>SECONDARY</b>, <i>destination_data</i> is an Atom representing a target recommended by the selection owner for use in converting the selection. Otherwise, <i>destination_data</i> is NULL.</dd> 
<dt><b>location_data</b></dt> 
<dd>Contains information about the location where data is to be transferred. The value is always NULL when the selection is <b>CLIPBOARD</b>. If the value is NULL, the data is to be inserted at the widget's cursor position. Otherwise, the value is a pointer to an <b>XPoint</b> structure containing the x- and y- coordinates at the location where the data is to be transferred. Once <b>XmTransferDone</b> procedures start to be called, <b>location_data</b> will no longer be stable.</dd> 
<dt><i>time</i></dt> 
<dd>Indicates the time when the transfer operation began.</dd>
</dl> <h3>Translations</h3>
<p>The <b>XmText</b> translations are described in the following list. The actions represent the effective behavior of the associated events, and they may differ in a right-to-left language environment.</p>
<p>The following key names are listed in the X standard key event translation table syntax. This format is the one used by Motif to specify the widget actions corresponding to a given key. A brief overview of the format is provided under <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3). For a complete description of the format, please refer to the X Toolkit Instrinsics Documentation.</p>
<dl> 
<dt><b>∼c s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>extend-start()</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>move-destination()</dd> 
<dt><b>∼c ∼s ∼m ∼a</b> <b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>grab-focus()</dd> 
<dt><b>∼c ∼m ∼a</b> <b>&lt;Btn1Motion&gt;</b>:</dt> 
<dd>extend-adjust()</dd> 
<dt><b>∼c ∼m ∼a</b> <b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>extend-end()</dd> 
<dt><b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>process-bdrag()</dd> 
<dt><b>m ∼a</b> <b>&lt;Btn2Motion&gt;</b>:</dt> 
<dd>secondary-adjust()</dd> 
<dt><b>∼m a</b> <b>&lt;Btn2Motion&gt;</b>:</dt> 
<dd>secondary-adjust()</dd> 
<dt><b>s c &lt;Btn2Up&gt;</b>:</dt> 
<dd>link-to()</dd> 
<dt><b>∼s</b> <b>&lt;Btn2Up&gt;</b>:</dt> 
<dd>copy-to()</dd> 
<dt><b>∼c</b> <b>&lt;Btn2Up&gt;</b>:</dt> 
<dd>move-to()</dd> 
<dt><b>:m</b> <b>&lt;Key&gt;</b><b>&lt;osfPrimaryPaste&gt;</b>:</dt> 
<dd>cut-primary()</dd> 
<dt><b>:a</b> <b>&lt;Key&gt;</b><b>&lt;osfPrimaryPaste&gt;</b>:</dt> 
<dd>cut-primary()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPrimaryPaste&gt;</b>:</dt> 
<dd>copy-primary()</dd> 
<dt><b>:m</b> <b>&lt;Key&gt;</b><b>&lt;osfCut&gt;</b>:</dt> 
<dd>cut-primary()</dd> 
<dt><b>:a</b> <b>&lt;Key&gt;</b><b>&lt;osfCut&gt;</b>:</dt> 
<dd>cut-primary()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCut&gt;</b>:</dt> 
<dd>cut-clipboard()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPaste&gt;</b>:</dt> 
<dd>paste-clipboard()</dd> 
<dt><b>:m</b> <b>&lt;Key&gt;</b><b>&lt;osfCopy&gt;</b>:</dt> 
<dd>copy-primary()</dd> 
<dt><b>:a</b> <b>&lt;Key&gt;</b><b>&lt;osfCopy&gt;</b>:</dt> 
<dd>copy-primary()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCopy&gt;</b>:</dt> 
<dd>copy-clipboard()</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>beginning-of-file(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>beginning-of-file()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>beginning-of-line(<b>extend</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>beginning-of-line()</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>end-of-file(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>end-of-file()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>end-of-line(<b>extend</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>end-of-line()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfPageLeft&gt;</b>:</dt> 
<dd>page-left(<b>extend</b>) (ignored in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageLeft&gt;</b>:</dt> 
<dd>page-left() (next-page() in vertical writing)</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>page-left(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>page-left()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>previous-page(<b>extend</b>) (ignored in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>previous-page() (page-up() in vertical writing)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfPageRight&gt;</b>:</dt> 
<dd>page-right(<b>extend</b>) (ignored in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageRight&gt;</b>:</dt> 
<dd>page-right() (previous-page() in vertical writing)</dd> 
<dt><b>s c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>page-right(<b>extend</b>) (ignored in vertical writing)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>page-right()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>next-page(<b>extend</b>) (ignored in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>next-page() (page-down() in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfClear&gt;</b>:</dt> 
<dd>clear-selection()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBackSpace&gt;</b>:</dt> 
<dd>delete-previous-character()</dd> 
<dt><b>:s m</b> <b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>cut-primary()</dd> 
<dt><b>:s a</b> <b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>cut-primary()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>cut-clipboard()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>delete-to-end-of-line()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDelete&gt;</b>:</dt> 
<dd>delete-next-character()</dd> 
<dt><b>:c m</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>copy-primary()</dd> 
<dt><b>:c a</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>copy-primary()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>paste-clipboard()</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>copy-clipboard()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>key-select()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfSelect&gt;</b>:</dt> 
<dd>set-anchor()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfSelectAll&gt;</b>:</dt> 
<dd>select-all()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDeselectAll&gt;</b>:</dt> 
<dd>deselect-all()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfActivate&gt;</b>:</dt> 
<dd>activate()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfAddMode&gt;</b>:</dt> 
<dd>toggle-add-mode()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfHelp&gt;</b>:</dt> 
<dd>Help()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfCancel&gt;</b>:</dt> 
<dd>process-cancel()</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>backward-word(<b>extend</b>) ( forward-paragraph(<b>extend</b>) in vertical writing)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>backward-word() (forward-paragraph() in vertical writing)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>key-select(<b>left</b>) (process-shift-left() in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>backward-character() (process-left() in vertical writing)</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>forward-word(<b>extend</b>) (backward-paragraph(<b>extend</b>) in vertical writing)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>forward-word() (backward-paragraph() in vertical writing)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>key-select(<b>right</b>) (process-shift-right in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>forward-character() (process-right() in vertical writing)</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>backward-paragraph(<b>extend</b>) (backward-word(<b>extend</b>) in vertical writing)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>backward-paragraph() (backward-word() in vertical writing)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>process-shift-up() (key-select(<b>up</b>) in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>process-up() (backward-character() in vertical writing)</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>forward-paragraph(<b>extend</b>) (forward-word(<b>extend</b>) in vertical writing)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>forward-paragraph() (forward-word() in vertical writing)</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>process-shift-down() (key-select(<b>down</b>) in vertical writing)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>process-down() (forward-character() in vertical writing)</dd> 
<dt><b>c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>slash</b>:</dt> 
<dd>select-all()</dd> 
<dt><b>c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>backslash</b>:</dt> 
<dd>deselect-all()</dd> 
<dt><b>s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>prev-tab-group()</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>next-tab-group()</dd> 
<dt><b>s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>process-tab(<b>Prev</b>)</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>process-tab(<b>Next</b>)</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>activate()</dd> 
<dt><b>∼s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>process-return()</dd> 
<dt><b>∼s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>set-anchor()</dd> 
<dt><b>s c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>key-select()</dd> 
<dt><b>s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>self-insert()</dd> 
<dt><b>&lt;Key&gt;</b>:</dt> 
<dd>self-insert()</dd>
</dl>
<p>The Text button event translations are modified when Display's <b>XmNenableBtn1Transfer</b> resource does not have a value of <b>XmOFF</b> (in other words, it is either <b>XmBUTTON2_TRANSFER</b> or <b>XmBUTTON2_ADJUST</b>). This option allows the actions for selection and transfer to be integrated on <b>&lt;Btn1&gt;</b>, and the actions for extending the selection can be bound to <b>&lt;Btn2&gt;</b>. The actions for <b>&lt;Btn1&gt;</b> that are defined above still apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is not selected. The following actions apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is selected:</p>
<dl> 
<dt><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>process-bdrag().</dd> 
<dt><b>&lt;Shift&gt;</b><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>process-bdrag().</dd> 
<dt><b>&lt;Ctrl&gt;</b><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>process-bdrag().</dd> 
<dt><b>&lt;Btn1Down&gt;</b><b>&lt;Shift&gt;</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>grab-focus(), <b>extend-end</b>.</dd> 
<dt><b>&lt;Shift&gt;</b><b>&lt;Btn1Down&gt;</b><b>&lt;Shift&gt;</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>extend-start(), extend-end().</dd> 
<dt><b>&lt;Ctrl&gt;</b><b>&lt;Btn1Down&gt;</b><b>&lt;Shift&gt;</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>move-destination().</dd>
</dl>
<p>When Display's <b>XmNenableBtn1Transfer</b> resource has a value of <b>XmBUTTON2_ADJUST</b>, the following actions apply:</p>
<dl> 
<dt><b>&lt;Btn2Down&gt;</b>:</dt> 
<dd>extend-start().</dd> 
<dt><b>&lt;Btn2Motion&gt;</b>:</dt> 
<dd>extend-adjust().</dd> 
<dt><b>&lt;Btn2Up&gt;</b>:</dt> 
<dd>extend-end().</dd>
</dl> <h3>Action Routines</h3>
<p>The <b>XmText</b> action routines are</p>
<dl> 
<dt>activate():</dt> 
<dd>Calls the callbacks for <b>XmNactivateCallback</b>. Passes the event to the parent.</dd> 
<dt>backward-character(<b>extend</b>):</dt> 
<dd>Moves the insertion cursor one character to the left. This action may have different behavior in a right-to-left language environment.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The backward-character() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the backward-character() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
 
<dd>In vertical writing, if <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b> and <b>XmNnavigationType</b> is <b>XmNONE</b>, traverses to the widget to the left in the tab group. If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor to the next line in the same column.</dd> 
<dt>backward-paragraph(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with no argument, moves the insertion cursor to the first non-whitespace character following the first previous blank line or beginning of the text. If the insertion cursor is already at the beginning of a paragraph, moves the insertion cursor to the beginning of the previous paragraph.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The backward-paragraph() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the backward-paragraph() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>backward-word(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the first non-whitespace character after the first whitespace character to the left or after the beginning of the line. If the insertion cursor is already at the beginning of a word, moves the insertion cursor to the beginning of the previous word. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The backward-word() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the backward-word() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>beep():</dt> 
<dd>Causes the terminal to beep. The beep() action produces no callbacks.</dd> 
<dt>beginning-of-file(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the beginning of the text.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The beginning-of-file() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the beginning-of-file() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>beginning-of-line(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the beginning of the line.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The beginning-of-line() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the beginning-of-line() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>clear-selection():</dt> 
<dd>Clears the current selection by replacing each character except <b>&lt;Return&gt;</b> with a <b>&lt;space&gt;</b> character.</dd> 
 
<dd>The clear-selection() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b> and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>copy-clipboard():</dt> 
<dd>If this widget owns the primary selection, this action copies the selection to the clipboard. This action calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>CLIPBOARD</b> selection.</dd> 
<dt>copy-primary():</dt> 
<dd>Copies the primary selection to just before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmCOPY</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection.</dd> 
 
<dd>In addition, the copy-primary() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, to the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>copy-to():</dt> 
<dd>If a secondary selection exists, this action copies the secondary selection to the insertion position of the destination component. If the primary selection is in the destination widget, it will be deselected. Otherwise, there is no effect on the primary selection.</dd> 
 
<dd>This action calls the destination's <b>XmNdestinationCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>XmCOPY</b> operation. The destination's <b>XmNdestinationCallback</b> procedures or the destination component itself invokes the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>SECONDARY</b> selection.</dd> 
 
<dd>If no secondary selection exists, this action copies the primary selection to the pointer position. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmCOPY</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection.</dd> 
 
<dd>In addition, the copy-to() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, to the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If there is no secondary selection, the copy-to() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>cut-clipboard():</dt> 
<dd>If this widget owns the primary selection, this action cuts the selection to the clipboard. This action calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>CLIPBOARD</b> selection. If the transfer is successful, this action then calls the <b>XmNconvertCallback</b> procedures for the <b>CLIPBOARD</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>In addition, the cut-clipboard() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>cut-primary():</dt> 
<dd>Cuts the primary selection and pastes it just before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmMOVE</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>DELETE</b> target. The cut-primary() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
 
<dd>In addition, the cut-primary() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>, the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-next-character():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the character following the insertion cursor. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the character following the insertion cursor. This may impact the selection.</dd> 
 
<dd>The delete-next-character() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-next-word():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next space, tab or end-of-line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next space, tab or end-of-line character. This may impact the selection. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The delete-next-word() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-previous-character():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the character of text immediately preceding the insertion cursor. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the character of text immediately preceding the insertion cursor. This may impact the selection.</dd> 
 
<dd>The delete-previous-character() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>delete-previous-word():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the next space, tab or beginning-of-line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the next space, tab or beginning-of-line character. This may impact the selection. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The delete-previous-word() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>delete-selection():</dt> 
<dd>Deletes the current selection.</dd> 
 
<dd>The delete-selection() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>delete-to-end-of-line():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next end of line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next end of line character. This may impact the selection.</dd> 
 
<dd>The <b>delete-to-end-of-line()</b> action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-to-start-of-line():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the previous beginning-of-line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the previous beginning-of-line character. This may impact the selection.</dd> 
 
<dd>The delete-to-start-of-line() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>deselect-all():</dt> 
<dd>Deselects the current selection. The deselect-all() action produces no callbacks.</dd> 
<dt>end-of-file(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the end of the text.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The end-of-file() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the end-of-file() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>end-of-line(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the end of the line. If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The end-of-line() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the end-of-line() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>extend-adjust():</dt> 
<dd>Selects text from the anchor to the pointer position and deselects text outside that range. Moving the pointer over several lines selects text from the anchor to the end of each line the pointer moves over and up to the pointer position on the current line.</dd> 
 
<dd>The extend-adjust() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The extend-adjust() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>extend-end():</dt> 
<dd>Moves the insertion cursor to the position of the pointer. The extend-end() action is used to commit the selection. After this action has been done, process-cancel() will no longer cancel the selection.</dd> 
 
<dd>The extend-end() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The extend-end() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>extend-start():</dt> 
<dd>Adjusts the anchor using the balance-beam method. Selects text from the anchor to the pointer position and deselects text outside that range. The extend-start() action may produce no callbacks, however, the extend-start() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>forward-character(<b>extend</b>):</dt> 
<dd>Moves the insertion cursor one character to the right. This action may have different behavior in a right-to-left language environment.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The forward-character() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the forward-character() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
 
<dd>In vertical writing, if <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b> and <b>XmNnavigationType</b> is <b>XmNONE</b>, traverses to the widget to the right in the tab group. If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor to the previous line in the same column.</dd> 
<dt>forward-paragraph(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, and this action is called with no argument, moves the insertion cursor to the first non-whitespace character following the next blank line. If the insertion cursor is already at the beginning of a paragraph, moves the insertion cursor to the beginning of the next paragraph.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The forward-paragraph() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the forward-paragraph() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>forward-word(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the first whitespace character or end-of-line following the next non-whitespace character. If the insertion cursor is already at the end of a word, moves the insertion cursor to the end of the next word. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The forward-word() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the forward-word() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>grab-focus():</dt> 
<dd>This key binding performs the action defined in the <b>XmNselectionArray</b>, depending on the number of multiple mouse clicks. The default selection array ordering is one click to move the insertion cursor to the pointer position, two clicks to select a word, three clicks to select a line of text, and four clicks to select all text. A single click also deselects any selected text and sets the anchor at the pointer position. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The grab-focus() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>Help():</dt> 
<dd>Calls the callbacks for <b>XmNhelpCallback</b> if any exist. If there are no help callbacks for this widget, this action calls the help callbacks for the nearest ancestor that has them.</dd> 
<dt>insert-string(<i>string</i><b>)</b>:</dt> 
<dd>If <b>XmNpendingDelete</b> is True and the cursor is not disjoint from the current selection, deletes the entire selection. Inserts <i>string</i> before the insertion cursor.</dd> 
 
<dd>The insert-string() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. Note that, in the case of an empty string, no callbacks will be called, since no modification will have been done. However, if the insertion position is inside the current selection, <b>insert-string</b> with an empty string will cause the selection to be deselected, and the <b>XmNmotionVerifyCallback</b> procedures to be called with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>, <b>XmCR_MODIFYING_TEXT_VALUE</b>, and <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>key-select(<b>right|left</b>):</dt> 
<dd>If called with an argument of <i>right</i>, moves the insertion cursor one character to the right and extends the current selection. If called with an argument of <i>left</i>, moves the insertion cursor one character to the left and extends the current selection. If called with no argument, extends the current selection.</dd> 
 
<dd>Note that after a <b>key-select</b> action, the selection will still begin at the original anchor, and will extend to the position indicated in the action call. If this new position is on the opposite side of the selection anchor from the previous selection boundary, the original selection will be deselected.</dd> 
 
<dd>The key-select() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The key-select() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
 
<dd>In vertical writing, if called with the argument <b>left</b>, and if <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor to the next line in the same column. In vertical writing, if called with the argument <b>right</b>, and if <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor to the previous line in the same column.)</dd> 
<dt>kill-next-character():</dt> 
<dd>In normal mode, if there is a nonnull selection, kills the selection; otherwise, kills the character following the insertion cursor and stores the character in the cut buffer. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, kills the character following the insertion cursor and stores the character in the cut buffer. This may impact the selection.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-next-character() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>kill-next-word():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, kills the characters following the insertion cursor to the next space, tab or end-of-line character, and stores the characters in the cut buffer. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, kills the characters following the insertion cursor to the next space, tab or end-of-line character, and stores the characters in the cut buffer. This may impact the selection. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-next-word() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>kill-previous-character():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, kills the character immediately preceding the insertion cursor and stores the character in the cut buffer. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, kills the character immediately preceding the insertion cursor and stores the character in the cut buffer. This may impact the selection.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-previous-character() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>kill-previous-word():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, kills the characters preceding the insertion cursor up to the next space, tab or beginning-of-line character, and stores the characters in the cut buffer. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, kills the characters preceding the insertion cursor up to the next space, tab or beginning-of-line character, and stores the characters in the cut buffer. This may impact the selection. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-previous-word() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>kill-selection():</dt> 
<dd>Kills the currently selected text and stores the text in the cut buffer.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-selection() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>kill-to-end-of-line():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, kills the characters following the insertion cursor to the next end-of-line character and stores the characters in the cut buffer. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, kills the characters following the insertion cursor to the next end of line character and stores the characters in the cut buffer. This may impact the selection.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-to-end-of-line() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>. In the case where there is a non-null selection to be deleted, this action may also produce calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>kill-to-start-of-line():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, kills the characters preceding the insertion cursor to the next beginning-of-line character and stores the characters in the cut buffer. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection, and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, kills the characters preceding the insertion cursor to the next beginning-of-line character and stores the characters in the cut buffer. This may impact the selection.</dd> 
 
<dd>The killed text is stored in <b>CUT_BUFFER0</b>.</dd> 
 
<dd>The kill-to-start-of-line() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>link-primary():</dt> 
<dd>Places a link to the primary selection just before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmLINK</b> operation. The Text widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the link to the primary selection and for taking any related actions.</dd> 
<dt>link-to():</dt> 
<dd>If a secondary selection exists, this action places a link to the secondary selection at the insertion position of the destination component. This action calls the destination's <b>XmNdestinationCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>XmLINK</b> operation.</dd> 
 
<dd>If no secondary selection exists, this action places a link to the primary selection at the pointer position. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmLINK</b> operation.</dd> 
 
<dd>The Text widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the link to the primary or secondary selection and for taking any related actions.</dd> 
<dt>move-destination():</dt> 
<dd>Moves the insertion cursor to the pointer position without changing any existing current selection. If there is a current selection, sets the widget as the destination widget. This also moves the widget focus to match the insertion cursor.</dd> 
 
<dd>The move-destination() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>move-to():</dt> 
<dd>If a secondary selection exists, this action moves the secondary selection to the insertion position of the destination component. If the secondary selection is in the destination widget, and the secondary selection and the primary selection overlap, the result is undefined. This action calls the destination's <b>XmNdestinationCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>XmMOVE</b> operation. The destination's <b>XmNdestinationCallback</b> procedures or the destination component itself invokes the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>SECONDARY</b> selection. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>If no secondary selection exists, this action moves the primary selection to the pointer position. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmMOVE</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>The move-to() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If there is no secondary selection, the move-to() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>newline():</dt> 
<dd>If <b>XmNpendingDelete</b> is True and the cursor is not disjoint from the current selection, deletes the entire selection. Inserts a newline before the insertion cursor.</dd> 
 
<dd>The newline() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>newline-and-backup():</dt> 
<dd>If <b>XmNpendingDelete</b> is True and the cursor is not disjoint from the current selection, deletes the entire selection. Inserts a newline just before the insertion cursor and repositions the insertion cursor to the end of the line before the newline.</dd> 
 
<dd>The newline-and-backup() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>newline-and-indent():</dt> 
<dd>If <b>XmNpendingDelete</b> is True and the cursor is not disjoint from the current selection, deletes the entire selection. Inserts a newline and then the same number of whitespace characters as at the beginning of the previous line.</dd> 
 
<dd>The newline-and-indent() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>next-line():</dt> 
<dd>Moves the insertion cursor to the next line.</dd> 
 
<dd>The next-line() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>next-page(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with no argument, moves the insertion cursor forward one page.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, it moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The next-page() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the next-page() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
 
<dd>In vertical writing, scrolls the viewing window down one page of text.</dd> 
<dt>next-tab-group():</dt> 
<dd>Traverses to the next tab group.</dd> 
 
<dd>The next-tab-group() action produces no callbacks, unless it results in the widget losing focus, in which case, the <b>XmNlosingFocusCallback</b> procedures are called with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt>page-left(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with no argument, moves the insertion cursor back one page.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, it moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The page-left() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the page-left() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>page-right(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with no argument, moves the insertion cursor forward one page.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, it moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The page-right() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the page-right() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>paste-clipboard():</dt> 
<dd>Pastes the contents of the clipboard before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>CLIPBOARD</b> selection and the <b>XmCOPY</b> operation.</dd> 
 
<dd>The paste-clipboard() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>prev-tab-group():</dt> 
<dd>Traverses to the previous tab group.</dd> 
 
<dd>The prev-tab-group() action produces no callbacks, unless it results in the widget losing focus, in which case, the <b>XmNlosingFocusCallback</b> procedures are called with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt>previous-line():</dt> 
<dd>Moves the insertion cursor to the previous line.</dd> 
 
<dd>The previous-line() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>previous-page(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with no argument, moves the insertion cursor back one page.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, it moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The previous-page() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the previous-page() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
 
<dd>In vertical writing, if called without an argument, scrolls the viewing window up one page of text.</dd> 
<dt>process-bdrag()</dt> 
<dd>If the pointer is within the selection, this action starts a drag operation for the selection. This action sets the <b>XmNconvertProc</b> of the DragContext to a function that calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>_MOTIF_DROP</b> selection.</dd> 
 
<dd>If no selection exists or the pointer is outside the selection, this action prepares to start a secondary selection at the pointer position.</dd>
</dl>

<p><b>Note:</b></p><dl> 
 
<dd>Note that when dragging a secondary selection to a different widget, focus will shift momentarily to the second widget, and then back to the original widget. This will generate callbacks to the <b>XmNlosingFocusCallback</b> procedures as focus is lost (by each widget) as well as callbacks to the <b>XmNfocusCallback</b> procedures as focus is regained.</dd>
</dl> <dl> 
<dt>process-cancel():</dt> 
<dd>Cancels the current extend-adjust(), secondary-adjust() or process-bdrag() operation and leaves the selection state as it was before the operation; otherwise, and if the parent is a manager, passes the event to the parent.</dd> 
<dt>process-down(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>, and <b>XmNnavigationType</b> is <b>XmNONE</b>, traverses to the widget below the current one in the tab group.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>In this case, the action will produce the <b>XmNlosingFocusCallback</b> callbacks with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor down one line.</dd> 
 
<dd>The process-down() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
 
<dd>In vertical writing, moves the insertion cursor one character down.</dd> 
<dt>process-home():</dt> 
<dd>Moves the insertion cursor to the beginning of the line.</dd> 
 
<dd>The process-home() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>process-return():</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>, calls the callbacks for <b>XmNactivateCallback</b>, and if the parent is a manager, passes the event to the parent. If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, inserts a newline.</dd> 
 
<dd>The process-return() action during single-line edit produces calls to the <b>XmNactivateCallback</b> procedures with reason value <b>XmCR_ACTIVATE</b>. During multi-line editing, the process-return() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>process-shift-down():</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor down one line and selects. If <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>, this action behaves like process-up() in <b>XmSINGLE_LINE_EDIT</b>. Refer to the process-up() action.</dd> 
 
<dd>The process-shift-down() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
 
<dd>In vertical writing, if called with the argument <b>up</b>, moves the insertion cursor one character up and extends the current selection. If called with the argument <b>down</b>, moves the insertion cursor one character down and extends the current selection.</dd> 
<dt>process-shift-up():</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor up one line and selects. If <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>, this action behaves like process-up() in <b>XmSINGLE_LINE_EDIT</b>. Refer to the process-up() action.</dd> 
 
<dd>The process-shift-up() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
 
<dd>In vertical writing, if called with the argument <b>up</b>, moves the insertion cursor one character up and extends the current selection. If called with the argument <b>down</b>, moves the insertion cursor one character down and extends the current selection.</dd> 
<dt>process-tab(<b>Prev|Next</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b>, traverses to the next tab group if the direction argument is <b>Next</b>, or to the previous tab group if the direction is <b>Prev</b>. If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, and the direction is <b>Next</b>, the action inserts a tab. The <b>Prev</b> direction has no effect with <b>XmMULTI_LINE_EDIT</b>. In the Text widget, there is a preset tab stop at every eighth columns.</dd> 
 
<dd>The process-tab() action under multi-line editing produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. Under single-line editing, the action produces no callbacks, unless it results in the widget losing focus, in which case, the <b>XmNlosingFocusCallback</b> procedures are called with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt>process-up(<b>extend</b>):</dt> 
<dd>If <b>XmNeditMode</b> is <b>XmSINGLE_LINE_EDIT</b> and <b>XmNnavigationType</b> is <b>XmNONE</b>, traverses to the widget above the current one in the tab group.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b>, moves the insertion cursor up one line.</dd> 
 
<dd>If <b>XmNeditMode</b> is <b>XmMULTI_LINE_EDIT</b> and this action is called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The process-up() action under multi-line editing produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. Under single-line editing, the action produces no callbacks unless it results in the widget losing focus, in which case, the <b>XmNlosingFocusCallback</b> procedures are called with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
 
<dd>In vertical writing, moves the insertion cursor one character up.</dd> 
<dt>redraw-display():</dt> 
<dd>Redraws the contents of the text window.</dd> 
 
<dd>The redraw-display() action produces no callbacks.</dd> 
<dt>scroll-cursor-vertically(<i>percentage</i><b>)</b>:</dt> 
<dd>Scrolls the line containing the insertion cursor vertically to an intermediate position in the visible window based on an input percentage. A value of 0 indicates the top of the window; a value of 100, the bottom of the window. If this action is called with no argument, the line containing the insertion cursor is scrolled vertically to a new position designated by the <i>y</i> position of the event passed to the routine.</dd> 
 
<dd>The <b>scroll-cursor-vertically</b> action produces no callbacks.</dd> 
<dt>scroll-one-line-down():</dt> 
<dd>Scrolls the text area down one line.</dd> 
 
<dd>The scroll-one-line-down() action produces no callbacks.</dd> 
<dt>scroll-one-line-up():</dt> 
<dd>Scrolls the text area up one line.</dd> 
 
<dd>The scroll-one-line-up() action produces no callbacks.</dd> 
<dt>secondary-adjust():</dt> 
<dd>Extends the secondary selection to the pointer position.</dd> 
 
<dd>The secondary-adjust() action produces no callbacks.</dd> 
<dt>secondary-notify():</dt> 
<dd>Copies the secondary selection to the insertion cursor of the destination widget.</dd> 
 
<dd>The secondary-notify() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>secondary-start():</dt> 
<dd>Marks the beginning of a secondary selection.</dd> 
 
<dd>The secondary-start() action produces no callbacks.</dd> 
<dt>select-adjust():</dt> 
<dd>Moves the current selection. The amount of text selected depends on the number of mouse clicks, as specified by the <b>XmNselectionArray</b> resource.</dd> 
 
<dd>The select-adjust() action may produce no callbacks, however, it may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>select-all():</dt> 
<dd>Selects all text.</dd> 
 
<dd>The select-all() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures.</dd> 
<dt>select-end():</dt> 
<dd>Moves the current selection. The amount of text selected depends on the number of mouse clicks, as specified by the <b>XmNselectionArray</b> resource.</dd> 
 
<dd>The select-end() action produces no callbacks.</dd> 
<dt>select-start():</dt> 
<dd>Marks the beginning of a new selection region.</dd> 
 
<dd>The select-start() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures.</dd> 
<dt>self-insert():</dt> 
<dd>If <b>XmNpendingDelete</b> is True and the cursor is not disjoint from the current selection, deletes the entire selection. Inserts the character associated with the key pressed at the insertion cursor.</dd> 
 
<dd>The self-insert() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>set-anchor():</dt> 
<dd>Resets the anchor point for extended selections. Resets the destination of secondary selection actions.</dd> 
 
<dd>The set-anchor() action produces no callbacks.</dd> 
<dt>set-insertion-point():</dt> 
<dd>Sets the insertion position to the position of the mouse pointer.</dd> 
 
<dd>The set-insertion-point() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. Note that if the mouse pointer is already over the position of the insertion cursor, the cursor will not be moved, and no callbacks will be produced.</dd> 
<dt>set-selection-hint():</dt> 
<dd>Sets the text source and location of the current selection.</dd> 
 
<dd>The set-selection-hint() action produces no callbacks.</dd> 
<dt>toggle-add-mode():</dt> 
<dd>Toggles the state of Add Mode.</dd> 
 
<dd>The toggle-add-mode() action produces no callbacks.</dd> 
<dt>toggle-overstrike():</dt> 
<dd>Toggles the state of the text insertion mode. By default, characters typed into the Text widget are inserted at the position of the insertion cursor. In overstrike mode, characters entered into the Text widget replace the characters that directly follow the insertion cursor. In overstrike mode, when the end of a line is reached, characters are appended to the end of the line.</dd> 
 
<dd>The following traversal actions generate no callbacks unless they result in the loss of focus by the widget in question, as when <b>XmNnavigationType</b> is <b>XmNONE</b>. In this case, they produce calls to the <b>XmNlosingFocusCallback</b> procedures, with reason value <b>XmCR_FOCUS_MOVED</b>.</dd> 
<dt>traverse-home():</dt> 
<dd>Traverses to the first widget in the tab group.</dd> 
<dt>traverse-next():</dt> 
<dd>Traverses to the next widget in the tab group.</dd> 
<dt>traverse-prev():</dt> 
<dd>Traverses to the previous widget in the tab group.</dd> 
<dt>unkill():</dt> 
<dd>Restores last killed text to the position of the insertion cursor (or whatever is currently in the <b>CUT_BUFFER0</b>). The inserted text appears before the insertion cursor.</dd> 
 
<dd>The unkill() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd>
</dl> <h3>Additional Behavior</h3>
<p>This widget has the following additional behavior:</p>
<dl> 
<dt><b>&lt;FocusIn&gt;</b>:</dt> 
<dd>Draws the insertion cursor as solid and starts blinking the cursor.</dd> 
<dt><b>&lt;FocusOut&gt;</b>:</dt> 
<dd>Displays the insertion cursor as a stippled I-beam unless it is the destination widget and stops the cursor from blinking.</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatescrolledtext/">XmCreateScrolledText</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatetext/">XmCreateText</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3), <b><a href="/docs/linux/man/3-xmtextclearselection/">XmTextClearSelection</a></b>(3), <b><a href="/docs/linux/man/3-xmtextcopy/">XmTextCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmtextcopylink/">XmTextCopyLink</a></b>(3), <b><a href="/docs/linux/man/3-xmtextcut/">XmTextCut</a></b>(3), <b><a href="/docs/linux/man/3-xmtextenableredisplay/">XmTextEnableRedisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmtextdisableredisplay/">XmTextDisableRedisplay</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfield/">XmTextField</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfindstring/">XmTextFindString</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfindstringwcs/">XmTextFindStringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetbaseline/">XmTextGetBaseline</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgeteditable/">XmTextGetEditable</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetinsertionposition/">XmTextGetInsertionPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetlastposition/">XmTextGetLastPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetmaxlength/">XmTextGetMaxLength</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetselection/">XmTextGetSelection</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetselectionwcs/">XmTextGetSelectionWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetselectionposition/">XmTextGetSelectionPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetsource/">XmTextGetSource</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetstring/">XmTextGetString</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetstringwcs/">XmTextGetStringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetsubstring/">XmTextGetSubstring</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgetsubstringwcs/">XmTextGetSubstringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextgettopcharacter/">XmTextGetTopCharacter</a></b>(3), <b><a href="/docs/linux/man/3-xmtextinsert/">XmTextInsert</a></b>(3), <b><a href="/docs/linux/man/3-xmtextinsertwcs/">XmTextInsertWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextpaste/">XmTextPaste</a></b>(3), <b><a href="/docs/linux/man/3-xmtextpastelink/">XmTextPasteLink</a></b>(3), <b><a href="/docs/linux/man/3-xmtextpostoxy/">XmTextPosToXY</a></b>(3), <b><a href="/docs/linux/man/3-xmtextposition/">XmTextPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextremove/">XmTextRemove</a></b>(3), <b><a href="/docs/linux/man/3-xmtextreplace/">XmTextReplace</a></b>(3), <b><a href="/docs/linux/man/3-xmtextreplacewcs/">XmTextReplaceWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextscroll/">XmTextScroll</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetaddmode/">XmTextSetAddMode</a></b>(3), <b><a href="/docs/linux/man/3-xmtextseteditable/">XmTextSetEditable</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsethighlight/">XmTextSetHighlight</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetinsertionposition/">XmTextSetInsertionPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetmaxlength/">XmTextSetMaxLength</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetselection/">XmTextSetSelection</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetsource/">XmTextSetSource</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetstring/">XmTextSetString</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsetstringwcs/">XmTextSetStringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextsettopcharacter/">XmTextSetTopCharacter</a></b>(3), <b><a href="/docs/linux/man/3-xmtextshowposition/">XmTextShowPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextxytopos/">XmTextXYToPos</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatetext/">XmVaCreateText</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedtext/">XmVaCreateManagedText</a></b>(3).</p>
