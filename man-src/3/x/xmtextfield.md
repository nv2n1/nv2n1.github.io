---
title: "xmtextfield(3)"
name: "xmtextfield"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtextfield/"
description: "XmTextField – The TextField class"
---

<p><b>XmTextField</b> – The TextField class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The TextField widget provides a single line text editor for customizing both user and programmatic interfaces. It is used for single-line string entry, and forms entry with verification procedures. It provides an application with a consistent editing system for textual data.</p>
<p>TextField provides separate callback lists to verify movement of the insert cursor, modification of the text, and changes in input focus. Each of these callbacks provides the verification function with the widget instance, the event that caused the callback, and a data structure specific to the verification type. From this information, the function can verify if the application considers this to be a legitimate state change and can signal the widget whether to continue with the action.</p>
<p>The user interface tailors a new set of actions. The key bindings have been added for insert cursor movement, deletion, insertion, and selection of text.</p>
<p>TextField allows the user to select regions of text. Selection is based on the model specified in the <i>Inter-Client</i> <i>Communication Conventions Manual</i> (ICCCM). TextField supports primary and secondary selection.</p>
<p>TextField uses the <b>XmQTnavigator</b>, <b>XmQTspecifyRenderTable</b>, and <b>XmQTscrollFrame</b> traits, and holds the <b>XmQTaccessTextual</b> <b>XmQTtransfer</b> traits.</p>
<p>If an application or widget calls the <b>setValue</b> trait method of <b>XmQTaccessTextual</b>, then <b>XmTextField</b> will call <b>XmTextFieldSetString</b> to set the string value.</p> <h3>Data Transfer Behavior</h3>
<p>TextField supports transfer of the primary, secondary, and clipboard selections and dragging of selected text from the widget. TextField can also be the destination for the primary, secondary, and clipboard selections, and it supports dropping of data being dragged onto the widget.</p>
<p>When the <b>XmNconvertCallback</b> procedures are called, the <b>location_data</b> member of the <b>XmConvertCallbackStruct</b> member is NULL if the selected text is being transferred. If the entire text, not the selected text, is being transferred, the value of this member is the widget ID of the TextField widget.</p>
<p>As a source of data, TextField supports the following targets and associated conversions of data to these targets:</p>
<dl> 
<dt><b>UTF8_STRING</b></dt> 
<dd>The widget transfers the selected text as type <b>UTF8_STRING</b>.</dd> 
<dt><i>locale</i></dt> 
<dd>If the <i>locale</i> target matches the widget's locale, the widget transfers the selected text in the encoding of the locale.</dd> 
<dt><b>COMPOUND_TEXT</b></dt> 
<dd>The widget transfers the selected text as type <b>COMPOUND_TEXT</b>.</dd> 
<dt><b>STRING</b></dt> 
<dd>The widget transfers the selected text as type <b>STRING</b>.</dd> 
<dt><b>TEXT</b></dt> 
<dd>If the selected text is fully convertible to the encoding of the locale, the widget transfers the selected text in the encoding of the locale. Otherwise, the widget transfers the selected text as type <b>COMPOUND_TEXT</b>.</dd> 
<dt><b>DELETE</b></dt> 
<dd>The widget deletes the selected text.</dd> 
<dt><b>_MOTIF_CLIPBOARD_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets to which the widget can convert data to be placed on the clipboard immediately. These include the following targets:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>UTF8_STRING</b></dd> 
<dt> •</dt> 
<dd><b>COMPOUND_TEXT</b></dd> 
<dt> •</dt> 
<dd>The encoding of the locale, if the selected text is fully convertible to the encoding of the locale</dd> 
<dt> •</dt> 
<dd><b>STRING</b>, if the selected text is fully convertible to <b>STRING</b></dd>
</dl> <dl> 
<dt><b>_MOTIF_EXPORT_TARGETS</b></dt> 
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets to be used as the value of the DragContext's <b>XmNexportTargets</b> in a drag-and-drop transfer. These include <b>COMPOUND_TEXT</b>, the encoding of the locale, <b>STRING</b>, <b>TEXT</b>, <b>UTF8_STRING</b>, <b>BACKGROUND</b>, and <b>FOREGROUND</b>.</dd> 
<dt><b>_MOTIF_LOSE_SELECTION</b></dt> 
<dd>The widget takes the following actions:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd>When losing the <b>PRIMARY</b> selection, it unhighlights the selected text and calls the <b>XmNlosePrimaryCallback</b> procedures.</dd> 
<dt> •</dt> 
<dd>When losing the <b>SECONDARY</b> selection, it removes the secondary selection highlight.</dd> 
<dt> •</dt> 
<dd>When losing the <b>_MOTIF_DESTINATION</b> selection, if the widget does not have focus it changes the cursor to indicate that the widget is no longer the destination.</dd>
</dl> <p>As a source of data, TextField also supports the following standard Motif targets:</p>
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
<dd>The widget transfers, as type <b>ATOM</b>, a list of the targets it supports. These include the standard targets in this list. These also include <b>COMPOUND_TEXT</b>, the encoding of the locale, <b>STRING</b>, <b>TEXT</b> and <b>UTF8_STRING</b>.</dd> 
<dt><b>TIMESTAMP</b></dt> 
<dd>The widget transfers the timestamp used to acquire the selection as type <b>INTEGER</b>.</dd> 
<dt><b>_MOTIF_RENDER_TABLE</b></dt> 
<dd>The widget transfers <b>XmNrenderTable</b> if it exists, or else the default text render table, as type <b>STRING</b>.</dd> 
<dt><b>_MOTIF_ENCODING_REGISTRY</b></dt> 
<dd>The widget transfers its encoding registry as type <b>STRING</b>. The value is a list of NULL separated items in the form of tag encoding pairs. This target symbolizes the transfer target for the Motif Segment Encoding Registry. Widgets and applications can use this Registry to register text encoding formats for specified render table tags. Applications access this Registry by calling <b>XmRegisterSegmentEncoding</b> and <b>XmMapSegmentEncoding</b>.</dd>
</dl>
<p>As a destination for data, TextField chooses a target and requests conversion of the selection to that target. If the encoding of the locale is present in the list of available targets, TextField chooses a requested target from the available targets in the following order of preference:</p>
<dl> 
<dt> 1.</dt> 
<dd><b>TEXT</b></dd> 
<dt> 1.</dt> 
<dd><b>UTF8_STRING</b></dd> 
<dt> 2.</dt> 
<dd><b>COMPOUND_TEXT</b></dd> 
<dt> 3.</dt> 
<dd>The encoding of the locale</dd> 
<dt> 4.</dt> 
<dd><b>STRING</b></dd>
</dl>
<p>If the encoding of the locale is not present in the list of available targets, TextField chooses a requested target from the available targets in the following order of preference:</p>
<dl> 
<dt> 1.</dt> 
<dd><b>UTF8_STRING</b></dd> 
<dt> 1.</dt> 
<dd><b>COMPOUND_TEXT</b></dd> 
<dt> 2.</dt> 
<dd><b>STRING</b></dd>
</dl> <h3>Classes</h3>
<p>TextField widget inherits behavior, resources, and traits from <b>Core</b> and <i>Primitive</i>.</p>
<p>The class pointer is <b>xmTextFieldWidgetClass</b>.</p>
<p>The class name is <b>XmTextField</b>.</p> <h3>New Resources</h3>
<p>The following table defines a set of widget resources used by the programmer to specify data. The programmer can also set the resource values for the inherited classes to set attributes for this widget. To reference a resource by name or by class in a <b>.Xdefaults</b> file, remove the <b>XmN</b> or <b>XmC</b> prefix and use the remaining letters. To specify one of the defined values for a resource in a <b>.Xdefaults</b> file, remove the <b>Xm</b> prefix and use the remaining letters (in either lower case or upper case, but include any underscores between words). The codes in the access column indicate if the given resource can be set at creation time (C), set by using <b>XtSetValues</b> (S), retrieved by using <b>XtGetValues</b> (G), or is not applicable (N/A).</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmTextFieldResource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNactivateCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNblinkRate</td> <td style="border-right-style: solid;">XmCBlinkRate</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">500</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolumns</td> <td style="border-right-style: solid;">XmCColumns</td> <td style="border-right-style: solid;">short</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcursorPosition</td> <td style="border-right-style: solid;">XmCCursorPosition</td> <td style="border-right-style: solid;">XmTextPosition</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcursorPositionVisible</td> <td style="border-right-style: solid;">XmCCursorPositionVisible</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestinationCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNeditable</td> <td style="border-right-style: solid;">XmCEditable</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNfocusCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNfontList</td> <td style="border-right-style: solid;">XmCFontList</td> <td style="border-right-style: solid;">XmFontList</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNgainPrimaryCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlosePrimaryCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlosingFocusCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginHeight</td> <td style="border-right-style: solid;">XmCMarginHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">5</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmarginWidth</td> <td style="border-right-style: solid;">XmCMarginWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">5</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmaxLength</td> <td style="border-right-style: solid;">XmCMaxLength</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">largest integer</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmodifyVerifyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmodifyVerifyCallbackWcs</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmotionVerifyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpendingDelete</td> <td style="border-right-style: solid;">XmCPendingDelete</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNrenderTable</td> <td style="border-right-style: solid;">XmCRenderTable</td> <td style="border-right-style: solid;">XmRenderTable</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNresizeWidth</td> <td style="border-right-style: solid;">XmCResizeWidth</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionArray</td> <td style="border-right-style: solid;">XmCSelectionArray</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">default array</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectionArrayCount</td> <td style="border-right-style: solid;">XmCSelectionArrayCount</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">3</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNselectThreshold</td> <td style="border-right-style: solid;">XmCSelectThreshold</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">5</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalue</td> <td style="border-right-style: solid;">XmCValue</td> <td style="border-right-style: solid;">String</td> <td style="border-right-style: solid;">&quot;&quot;</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalueChangedCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNvalueWcs</td> <td style="border-right-style: solid;">XmCValueWcs</td> <td style="border-right-style: solid;">wchar_t *</td> <td style="border-right-style: solid;">(wchar_t *)&quot;&quot;</td> <td>CSG1</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNverifyBell</td> <td style="border-right-style: solid;">XmCVerifyBell</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<p>1 This resource cannot be specified in a resource file.</p>
<dl> 
<dt><b>XmNactivateCallback</b></dt> 
<dd>Specifies the list of callbacks that is called when the user invokes an event that calls the activate() action. The type of the structure whose address is passed to this callback is <b>XmAnyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_ACTIVATE</b>.</dd> 
<dt><b>XmNblinkRate</b></dt> 
<dd>Specifies the blink rate of the text cursor in milliseconds. The time indicated in the blink rate relates to the length of time the cursor is visible and the time the cursor is invisible (that is, the time it will take to blink the insertion cursor on and off will be two times the blink rate). The cursor will not blink when the blink rate is set to 0 (zero). The value must not be negative.</dd> 
<dt><b>XmNcolumns</b></dt> 
<dd>Specifies the initial width of the text window as an integer number of characters. The width equals the number of characters specified by this resource multiplied by the width as derived from the specified font. If the em-space value is available, it is used. If not, the width of the numeral &quot;0&quot; is used. If this is not available, the maximum width is used. For proportionate fonts, the actual number of characters that fit on a given line may be greater than the value specified.</dd> 
<dt><b>XmNcursorPosition</b></dt> 
<dd>Indicates the position in the text where the current insert cursor is to be located. Position is determined by the number of characters from the beginning of the text.</dd> 
<dt><b>XmNcursorPositionVisible</b></dt> 
<dd>If the text widget has an <b>XmPrintShell</b> as one of its ancestors (that is, the widget was created on a print server connection) then the default value is <b>False</b>; otherwise, it is <b>True</b>.</dd> 
<dt><b>XmNdestinationCallback</b></dt> 
<dd>Specifies a list of callbacks called when the widget is the destination of a transfer operation. The type of the structure whose address is passed to these callbacks is <b>XmDestinationCallbackStruct</b>. The reason is <b>XmCR_OK</b>.</dd> 
<dt><b>XmNeditable</b></dt> 
<dd>When set to True, indicates that the user can edit the text string. A false value will prohibit the user from editing the text.</dd> 
 
<dd>When <b>XmNeditable</b> is used on a widget it sets the dropsite to <b>XmDROP_SITE_ACTIVE</b>.</dd> 
<dt><b>XmNfocusCallback</b></dt> 
<dd>Specifies the list of callbacks called when TextField accepts input focus. The type of the structure whose address is passed to this callback is <b>XmAnyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_FOCUS</b>.</dd> 
<dt><b>XmNfontList</b></dt> 
<dd>Specifies the font list to be used for TextField. The font list is an obsolete structure, and is retained only for compatibility with earlier releases of Motif. Use the render table (<b>XmNrenderTable</b>) instead of font lists wherever possible. If both are specified, the render table will take precedence. If this value is NULL at initialization, the parent hierarchy of the widget is searched for an ancestor that holds the <b>XmQTspecifyRenderTable</b> trait. If such an ancestor is found, the font list is initialized to the <b>XmTEXT_RENDER_TABLE</b> value of the ancestor widget. If no such ancestor is found, the default is implementation dependent.</dd> 
 
<dd>TextField searches the font list for the first occurrence of a font set that has an <b>XmFONTLIST_DEFAULT_TAG</b>. If a default element is not found, the first font set in the font list is used. If the list contains no font sets, the first font in the font list will be used. Refer to <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3) for more information on a font list structure.</dd> 
<dt><b>XmNgainPrimaryCallback</b></dt> 
<dd>Specifies the list of callbacks that are called when the user invokes an event that causes the text widget to gain ownership of the primary selection. The callback reason for this callback is <b>XmCR_GAIN_PRIMARY</b>.</dd> 
<dt><b>XmNlosePrimaryCallback</b></dt> 
<dd>Specifies the list of callbacks that are called when the user invokes an event that cause the text widget to lose ownership of the primary selection. The callback reason for this callback is <b>XmCR_LOSE_PRIMARY</b>.</dd> 
<dt><b>XmNlosingFocusCallback</b></dt> 
<dd>Specifies the list of callbacks that are called before TextField widget loses input focus. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt><b>XmNmarginHeight</b></dt> 
<dd>Specifies the distance between the top edge of the widget window and the text, and the bottom edge of the widget window and the text.</dd> 
<dt><b>XmNmarginWidth</b></dt> 
<dd>Specifies the distance between the left edge of the widget window and the text, and the right edge of the widget window and the text.</dd> 
<dt><b>XmNmaxLength</b></dt> 
<dd>Specifies the maximum length of the text string that can be entered into text from the keyboard. This value must be nonnegative. Strings that are entered using the <b>XmNvalue</b> resource or the <b>XmTextFieldSetString</b> function ignore this resource.</dd> 
<dt><b>XmNmodifyVerifyCallback</b></dt> 
<dd>Specifies the list of callbacks that is called before text is deleted from or inserted into TextField. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_MODIFYING_TEXT_VALUE</b>. When multiple TextField widgets share the same source, only the widget that initiates the source change will generate the <b>XmNmodifyVerifyCallback</b>.</dd> 
 
<dd>If both <b>XmNmodifyVerifyCallback</b> and <b>XmNmodifyVerifyCallbackWcs</b> are registered callback lists, the procedure(s) in the <b>XmNmodifyVerifyCallback</b> list is always executed first; and the resulting data, which may have been modified, is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callback routines.</dd> 
<dt><b>XmNmodifyVerifyCallbackWcs</b></dt> 
<dd>Specifies the list of callbacks called before text is deleted from or inserted into Text. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStructWcs</b>. The reason sent by the callback is <b>XmCR_MODIFYING_TEXT_VALUE</b>. When multiple TextField widgets share the same source, only the widget that initiates the source change will generate the <b>XmNmodifyVerifyCallbackWcs</b>.</dd> 
 
<dd>If both <b>XmNmodifyVerifyCallback</b> and <b>XmNmodifyVerifyCallbackWcs</b> are registered callback lists, the procedure(s) in the <b>XmNmodifyVerifyCallback</b> list is always executed first; and the resulting data, which may have been modified, is passed to the <b>XmNmodifyVerifyCallbackWcs</b> callback routines.</dd> 
<dt><b>XmNmotionVerifyCallback</b></dt> 
<dd>Specifies the list of callbacks that is called before the insert cursor is moved to a new position. The type of the structure whose address is passed to this callback is <b>XmTextVerifyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_MOVING_INSERT_CURSOR</b>. It is possible for more than one <b>XmNmotionVerifyCallback</b>s to be generated from a single action.</dd> 
<dt><b>XmNpendingDelete</b></dt> 
<dd>Indicates that pending delete mode is on when the Boolean is True. Pending deletion is defined as deletion of the selected text when an insertion is made.</dd> 
<dt><b>XmNrenderTable</b></dt> 
<dd>Specifies the render table to be used in deriving a font set or font for displaying text. If both a render table and a font list are specified, the render table will take precedence. If the value of <b>XmNrenderTable</b> is NULL at initialization, the parent hierarchy of the widget is searched for an ancestor that holds the <b>XmQTspecifyRenderTable</b> trait. If such an ancestor is found, the font list is initialized to the <b>XmTEXT_RENDER_TABLE</b> value of the ancestor widget. If no such ancestor is found, the default is implementation dependent.</dd> 
 
<dd>TextField searches the render table for the first occurrence of a rendition that has the tag <b>_MOTIF_DEFAULT_LOCALE</b>. If a default element is not found, the first rendition in the table is used. Refer to <b><a href="/docs/linux/man/3-xmrendertable/">XmRenderTable</a></b>(3) for more information on the render table structure.</dd> 
<dt><b>XmNresizeWidth</b></dt> 
<dd>Indicates that the TextField widget will attempt to resize its width to accommodate all the text contained in the widget when Boolean is True.</dd> 
<dt><b>XmNselectionArray</b></dt> 
<dd>Defines the actions for multiple mouse clicks. Each mouse click performed within some time of the previous mouse click will increment the index into this array and perform the defined action for that index. (This &quot;multi-click&quot; time is specified by the operating environment, and varies among different systems. In general, it is usually set to some fraction of a second.) The possible actions are</dd>
</dl> <dl> 
<dt><b>XmSELECT_POSITION</b></dt> 
<dd>Resets the insert cursor position</dd> 
<dt><b>XmSELECT_WORD</b></dt> 
<dd>Selects a word</dd> 
<dt><b>XmSELECT_LINE</b></dt> 
<dd>Selects a line of text</dd>
</dl> <dl> 
<dt><b>XmNselectionArrayCount</b></dt> 
<dd>Specifies the number of actions that are defined in the <b>XmNselectionArray</b> resource. The value must not be negative.</dd> 
<dt><b>XmNselectThreshold</b></dt> 
<dd>Specifies the number of pixels of motion that is required to select the next character when selection is performed using the click-drag mode of selection. The value must not be negative. This resource also specifies whether a drag should be started and the number of pixels to start a drag when <b>Btn2Down</b> and <b>Btn1Down</b> are integrated.</dd> 
<dt><b>XmNvalue</b></dt> 
<dd>Specifies the string value of the TextField widget as a <b>char*</b> data value. Moves the cursor to position 0 unless a value of <b>XmNcursorPosition</b> was explicitly supplied in the argument list. If <b>XmNvalue</b> and <b>XmNvalueWcs</b> are both defined, the value of <b>XmNvalueWcs</b> supersedes that of <b>XmNvalue</b>. <b>XtGetValues</b> returns a copy of the value of the internal buffer and <b>XtSetValues</b> copies the string values into the internal buffer.</dd> 
<dt><b>XmNvalueChangedCallback</b></dt> 
<dd>Specifies the list of callbacks that is called after text is deleted from or inserted into TextField. The type of the structure whose address is passed to this callback is <b>XmAnyCallbackStruct</b>. The reason sent by the callback is <b>XmCR_VALUE_CHANGED</b>. The <b>XmNvalueChangedCallback</b> should occur only in pairs with a <b>XmNmodifyVerifyCallback</b>, assuming that the <i>doit</i> flag in the callback structure of the <b>XmNmodifyVerifyCallback</b> is not set to False.</dd> 
<dt><b>XmNvalueWcs</b></dt> 
<dd>Specifies the string value of the TextField widget as a <b>wchar_t*</b> data value. Moves the cursor to position 0 unless a value of <b>XmNcursorPosition</b> was explicitly supplied in the argument list.</dd> 
 
<dd>This resource cannot be specified in a resource file.</dd> 
 
<dd>If <b>XmNvalue</b> and <b>XmNvalueWcs</b> are both defined, the value of <b>XmNvalueWcs</b> supersedes that of <b>XmNvalue</b>. <b>XtGetValues</b> returns a copy of the value of the internal buffer encoded as a wide character string. <b>XtSetValues</b> copies the value of the wide character string into the internal buffer.</dd> 
<dt><b>XmNverifyBell</b></dt> 
<dd>Specifies whether a bell will sound when an action is reversed during a verification callback. The default depends on the value of the ancestor VendorShell's <b>XmNaudibleWarning</b> resource.</dd>
</dl> <h3>Inherited Resources</h3>
<p>TextField widget inherits behavior and resources from the superclasses in the following tables. For a complete description of these resources, refer to the reference page for that superclass.</p>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>XmPrimitive Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowColor</td> <td style="border-right-style: solid;">XmCBottomShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbottomShadowPixmap</td> <td style="border-right-style: solid;">XmCBottomShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNconvertCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNforeground</td> <td style="border-right-style: solid;">XmCForeground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhelpCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightColor</td> <td style="border-right-style: solid;">XmCHighlightColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightOnEnter</td> <td style="border-right-style: solid;">XmCHighlightOnEnter</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">False</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightPixmap</td> <td style="border-right-style: solid;">XmCHighlightPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNhighlightThickness</td> <td style="border-right-style: solid;">XmCHighlightThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNlayoutDirection</td> <td style="border-right-style: solid;">XmCLayoutDirection</td> <td style="border-right-style: solid;">XmDirection</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNnavigationType</td> <td style="border-right-style: solid;">XmCNavigationType</td> <td style="border-right-style: solid;">XmNavigationType</td> <td style="border-right-style: solid;">XmTAB_GROUP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNpopupHandlerCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNshadowThickness</td> <td style="border-right-style: solid;">XmCShadowThickness</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">2</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowColor</td> <td style="border-right-style: solid;">XmCTopShadowColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtopShadowPixmap</td> <td style="border-right-style: solid;">XmCTopShadowPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtraversalOn</td> <td style="border-right-style: solid;">XmCTraversalOn</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNunitType</td> <td style="border-right-style: solid;">XmCUnitType</td> <td style="border-right-style: solid;">unsigned char</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNuserData</td> <td style="border-right-style: solid;">XmCUserData</td> <td style="border-right-style: solid;">XtPointer</td> <td style="border-right-style: solid;">NULL</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>

<table style="border-style: solid;"> <tr> <td colspan="5" style="text-align: center;"><b>Core Resource Set</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>Name</b></td> <td style="border-right-style: solid;"><b>Class</b></td> <td style="border-right-style: solid;"><b>Type</b></td> <td style="border-right-style: solid;"><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNaccelerators</td> <td style="border-right-style: solid;">XmCAccelerators</td> <td style="border-right-style: solid;">XtAccelerators</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNancestorSensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">dynamic</td> <td>G</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackground</td> <td style="border-right-style: solid;">XmCBackground</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNbackgroundPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderColor</td> <td style="border-right-style: solid;">XmCBorderColor</td> <td style="border-right-style: solid;">Pixel</td> <td style="border-right-style: solid;">XtDefaultForeground</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderPixmap</td> <td style="border-right-style: solid;">XmCPixmap</td> <td style="border-right-style: solid;">Pixmap</td> <td style="border-right-style: solid;">XmUNSPECIFIED_PIXMAP</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNborderWidth</td> <td style="border-right-style: solid;">XmCBorderWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNcolormap</td> <td style="border-right-style: solid;">XmCColormap</td> <td style="border-right-style: solid;">Colormap</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdepth</td> <td style="border-right-style: solid;">XmCDepth</td> <td style="border-right-style: solid;">int</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNdestroyCallback</td> <td style="border-right-style: solid;">XmCCallback</td> <td style="border-right-style: solid;">XtCallbackList</td> <td style="border-right-style: solid;">NULL</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNheight</td> <td style="border-right-style: solid;">XmCHeight</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNinitialResourcesPersistent</td> <td style="border-right-style: solid;">XmCInitialResourcesPersistent</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>C</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNmappedWhenManaged</td> <td style="border-right-style: solid;">XmCMappedWhenManaged</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNscreen</td> <td style="border-right-style: solid;">XmCScreen</td> <td style="border-right-style: solid;">Screen *</td> <td style="border-right-style: solid;">dynamic</td> <td>CG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNsensitive</td> <td style="border-right-style: solid;">XmCSensitive</td> <td style="border-right-style: solid;">Boolean</td> <td style="border-right-style: solid;">True</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNtranslations</td> <td style="border-right-style: solid;">XmCTranslations</td> <td style="border-right-style: solid;">XtTranslations</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNwidth</td> <td style="border-right-style: solid;">XmCWidth</td> <td style="border-right-style: solid;">Dimension</td> <td style="border-right-style: solid;">dynamic</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNx</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmNy</td> <td style="border-right-style: solid;">XmCPosition</td> <td style="border-right-style: solid;">Position</td> <td style="border-right-style: solid;">0</td> <td>CSG</td> </tr> <tr> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td></td> </tr>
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
<p>The TextField widget defines a new callback structure for use with verification callbacks. Note that not all of the fields are relevant for every callback reason. The application must first look at the <i>reason</i> field and use only the structure members that are valid for the particular reason. The values <i>startPos</i>, <i>endPos</i>, and <i>text</i> in the callback structure <b>XmTextVerifyCallbackStruct</b> may be modified upon receiving the callback, and these changes will be reflected as the change made to the source of the TextField widget. (For example, all keystrokes can be converted to spaces or NULL characters when a password is entered into a TextField widget.) The application programmer should not overwrite the <i>text</i> field, but should attach data to that pointer.</p>
<p>A pointer to the following structure is passed to the callbacks for <b>XmNlosingFocusCallback</b>, <b>XmNmodifyVerifyCallback</b>, and <b>XmNmotionVerifyCallback</b>.</p>

<pre>typedef struct
{
        int <i>reason</i>;
        XEvent *<i>event</i>;
        Boolean <i>doit</i>;
        XmTextPosition <i>currInsert, newInsert</i>;
        XmTextPosition <i>startPos, endPos</i>;
        XmTextBlock <i>text</i>;
} XmTextVerifyCallbackStruct, *XmTextVerifyPtr;</pre>
<dl> 
<dt><i>reason</i></dt> 
<dd>Indicates why the callback was invoked.</dd> 
<dt><i>event</i></dt> 
<dd>Points to the <b>XEvent</b> the triggered the callback. It can be NULL. For example, changes made to the Text widget programmatically do not have an event that can be passed to the associated callback.</dd> 
<dt><i>doit</i></dt> 
<dd>Indicates whether the action that invoked the callback will be performed. Setting <i>doit</i> to False negates the action. Note that not all actions may be negated. For example, <b>XmCR_LOSING_FOCUS</b> callbacks may be beyond the control of the widget if they are produced by mouse clicks.</dd> 
<dt><i>currInsert</i></dt> 
<dd>Indicates the current position of the insert cursor.</dd> 
<dt><i>newInsert</i></dt> 
<dd>Indicates the position at which the user attempts to position the insert cursor.</dd> 
<dt><i>startPos</i></dt> 
<dd>Indicates the starting position of the text to modify. If the callback is not a modify verification callback, this value is the same as <i>currInsert</i>.</dd> 
<dt><i>endPos</i></dt> 
<dd>Indicates the ending position of the text to modify. If no text is replaced or deleted, then the value is the same as <i>startPos</i>. If the callback is not a modify verification callback, this value is the same as <i>currInsert</i>.</dd> 
<dt><i>text</i></dt> 
<dd>Points to the following structure of type <b>XmTextBlockRec</b>. This structure holds the textual information to be inserted.</dd>
</dl>

<pre>typedef struct
{
        char *<i>ptr</i>;
        int <i>length</i>;
        XmTextFormat <i>format</i>
} XmTextBlockRec, *XmTextBlock;</pre> <dl> 
<dt><i>ptr</i></dt> 
<dd>The text to be inserted. <i>ptr</i> points to a temporary storage space that is reused after the callback is finished. Therefore, if an application needs to save the text to be inserted, it should copy the text into its own data space.</dd> 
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
        XmWcsTextBlock <i>text</i>;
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
<dd>Points to the wide character text to be inserted</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the number of characters to be inserted</dd>
</dl> <p>The following table describes the reasons for which the individual verification callback structure fields are valid. Note that the <i>event</i> field will never be valid for <b>XmCR_MOVING_INSERT_CURSOR</b>.</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>Reason</b></td> <td><b>Valid Fields</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_LOSING_FOCUS</td> <td><i>reason, event, doit</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_MODIFYING_TEXT_VALUE</td> <td><i>reason, event, doit, currInsert, newInsert, startPos, endPos, text</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;">XmCR_MOVING_INSERT_CURSOR</td> <td><i>reason, doit, currInsert, newInsert</i></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr>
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
<dd>When the selection is <b>PRIMARY</b> or <b>SECONDARY</b>, possible values are <b>XmMOVE</b>, <b>XmCOPY</b>, and <b>XmLINK</b>.</dd> 
<dt> •</dt> 
<dd>When the selection is <b>CLIPBOARD</b>, possible values are <b>XmCOPY</b> and <b>XmLINK</b>.</dd> 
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
<dd>Contains information about the location where data is to be transferred. The value is always NULL when the selection is <b>CLIPBOARD</b>. If the value is NULL, the data is to be inserted at the widget's cursor position. Otherwise, the value is a pointer to an <b>XPoint</b> structure containing the x and y coordinates at the location where the data is to be transferred. Once <b>XmTransferDone</b> procedures start to be called, <b>location_data</b> will no longer be stable.</dd> 
<dt><i>time</i></dt> 
<dd>Indicates the time when the transfer operation began.</dd>
</dl> <h3>Translations</h3>
<p>The <b>XmTextField</b> translations are described in the following list. The actions represent the effective behavior of the associated events, and they may differ in a right-to-left language environment.</p>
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
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>beginning-of-line(<b>extend</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfBeginLine&gt;</b>:</dt> 
<dd>beginning-of-line()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>end-of-line(<b>extend</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfEndLine&gt;</b>:</dt> 
<dd>end-of-line()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfPageLeft&gt;</b>:</dt> 
<dd>page-left(<b>extend</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageLeft&gt;</b>:</dt> 
<dd>page-left()</dd> 
<dt><b>:s c</b><b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>page-left(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageUp&gt;</b>:</dt> 
<dd>page-left()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfPageRight&gt;</b>:</dt> 
<dd>page-right(<b>extend</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfPageRight&gt;</b>:</dt> 
<dd>page-right()</dd> 
<dt><b>s c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>page-right(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfPageDown&gt;</b>:</dt> 
<dd>page-right()</dd> 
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
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfInsert&gt;</b>:</dt> 
<dd>toggle-overstrike()</dd> 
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
<dd>backward-word(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>backward-word()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>key-select(<b>left</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfLeft&gt;</b>:</dt> 
<dd>backward-character()</dd> 
<dt><b>:s c</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>forward-word(<b>extend</b>)</dd> 
<dt><b>:c</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>forward-word()</dd> 
<dt><b>:s</b> <b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>key-select(<b>right</b>)</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfRight&gt;</b>:</dt> 
<dd>forward-character()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfUp&gt;</b>:</dt> 
<dd>traverse-prev()</dd> 
<dt><b>:</b><b>&lt;Key&gt;</b><b>&lt;osfDown&gt;</b>:</dt> 
<dd>traverse-next()</dd> 
<dt><b>c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>slash</b>:</dt> 
<dd>select-all()</dd> 
<dt><b>c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>backslash</b>:</dt> 
<dd>deselect-all()</dd> 
<dt><b>s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>prev-tab-group()</dd> 
<dt><b>∼m ∼a</b> <b>&lt;Key&gt;</b><b>Tab</b>:</dt> 
<dd>next-tab-group()</dd> 
<dt><b>∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>Return</b>:</dt> 
<dd>activate()</dd> 
<dt><b>c ∼s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>set-anchor()</dd> 
<dt><b>c s ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>key-select()</dd> 
<dt><b>s ∼c ∼m ∼a</b> <b>&lt;Key&gt;</b><b>space</b>:</dt> 
<dd>self-insert()</dd> 
<dt><b>&lt;Key&gt;</b>:</dt> 
<dd>self-insert()</dd>
</dl>
<p>The TextField button event translations are modified when Display's <b>XmNenableBtn1Transfer</b> resource does not have a value of <b>XmOFF</b> (in other words, it is either <b>XmBUTTON2_TRANSFER</b> or <b>XmBUTTON2_ADJUST</b>). This option allows the actions for selection and transfer to be integrated on <b>&lt;Btn1&gt;</b>. The actions for <b>&lt;Btn1&gt;</b> that are defined above still apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is not selected. The following actions apply when the <b>&lt;Btn1&gt;</b> event occurs over text that is selected:</p>
<dl> 
<dt><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>process-bdrag().</dd> 
<dt><b>&lt;Shift&gt;</b><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>process-bdrag().</dd> 
<dt><b>&lt;Btn1Down&gt;</b><b>&lt;Shift&gt;</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>grab-focus(), <b>extend-end</b>.</dd> 
<dt><b>&lt;Shift&gt;</b><b>&lt;Btn1Down&gt;</b><b>&lt;Shift&gt;</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>extend-start(), extend-end().</dd> 
<dt><b>&lt;Ctrl&gt;</b><b>&lt;Btn1Down&gt;</b><b>&lt;Shift&gt;</b><b>&lt;Btn1Up&gt;</b>:</dt> 
<dd>move-destination().</dd> 
<dt><b>&lt;Ctrl&gt;</b><b>&lt;Btn1Down&gt;</b>:</dt> 
<dd>process-bdrag().</dd>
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
<p>The <b>XmTextField</b> action routines are</p>
<dl> 
<dt>activate():</dt> 
<dd>Calls the callbacks for <b>XmNactivateCallback</b>. If the parent is a manager, passes the event to the parent.</dd> 
<dt>backward-character(<b>extend</b>):</dt> 
<dd>Moves the insertion cursor one character to the left. This action may have different behavior in a right-to-left language environment.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The backward-character() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the backward-character() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>backward-word(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the first non-whitespace character after the first whitespace character to the left or after the beginning of the line. If the insertion cursor is already at the beginning of a word, moves the insertion cursor to the beginning of the previous word. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The backward-word() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the backward-word() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>beginning-of-line(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the beginning of the line.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The beginning-of-line() action produces calls to the <b>XmNmotionVerifyCallback</b> with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the beginning-of-line() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>clear-selection():</dt> 
<dd>Clears the current selection by replacing each character except <b>&lt;Return&gt;</b> with a <b>&lt;space&gt;</b> character.</dd> 
 
<dd>The clear-selection() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b> and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>copy-clipboard():</dt> 
<dd>If this widget owns the primary selection, this action copies the selection to the clipboard. This action calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>CLIPBOARD</b> selection.</dd> 
<dt>copy-primary():</dt> 
<dd>Copies the primary selection to just before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmCOPY</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection.</dd> 
 
<dd>In addition, the copy-primary() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The copy-primary() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>copy-to():</dt> 
<dd>If a secondary selection exists, this action copies the secondary selection to the insertion position of the destination component. If the primary selection is in the destination widget, it will be deselected. Otherwise, there is no effect on the primary selection.</dd> 
 
<dd>This action calls the destination's <b>XmNdestinationCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>XmCOPY</b> operation. The destination's <b>XmNdestinationCallback</b> procedures or the destination component itself invokes the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>SECONDARY</b> selection.</dd> 
 
<dd>If no secondary selection exists, this action copies the primary selection to the pointer position. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmCOPY</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection.</dd> 
 
<dd>In addition, the copy-to() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If there is no secondary selection, the copy-to() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>cut-clipboard():</dt> 
<dd>If this widget owns the primary selection, this action cuts the selection to the clipboard. This action calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>CLIPBOARD</b> selection. If the transfer is successful, this action then calls the <b>XmNconvertCallback</b> procedures for the <b>CLIPBOARD</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>In addition, the cut-clipboard() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>cut-primary():</dt> 
<dd>Cuts the primary selection and pastes it just before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmMOVE</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>In addition, the cut-primary() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>, the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-next-character():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the character following the insertion cursor. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the character following the insertion cursor. This may impact the selection.</dd> 
 
<dd>The delete-next-character() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-next-word():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next space, tab or end-of-line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next space, tab or end-of-line character. This may impact the selection. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The delete-next-word() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-previous-character():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the character of text immediately preceding the insertion cursor. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the character of text immediately preceding the insertion cursor. This may impact the selection.</dd> 
 
<dd>The delete-previous-character() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>delete-previous-word():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the next space, tab or beginning-of-line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the next space, tab or beginning-of-line character. This may impact the selection. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The delete-previous-word() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>delete-selection():</dt> 
<dd>Deletes the current selection.</dd> 
 
<dd>The delete-selection() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>delete-to-end-of-line():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next end of line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters following the insertion cursor to the next end of line character. This may impact the selection.</dd> 
 
<dd>The delete-to-end-of-line() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, and the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>.</dd> 
<dt>delete-to-start-of-line():</dt> 
<dd>In normal mode, if there is a nonnull selection, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the previous beginning-of-line character. In add mode, if there is a nonnull selection, the cursor is not disjoint from the selection and <b>XmNpendingDelete</b> is set to True, deletes the selection; otherwise, deletes the characters preceding the insertion cursor to the previous beginning-of-line character. This may impact the selection.</dd> 
 
<dd>The delete-to-start-of-line() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>deselect-all():</dt> 
<dd>Deselects the current selection.</dd> 
 
<dd>The deselect-all() action produces no callbacks.</dd> 
<dt>end-of-line(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the end of the line. If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The end-of-line() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the end-of-line() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>extend-adjust():</dt> 
<dd>Selects text from the anchor to the pointer position and deselects text outside that range.</dd> 
 
<dd>The extend-adjust() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The extend-adjust() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>extend-end():</dt> 
<dd>Moves the insertion cursor to the position of the pointer. The extend-end() action is used to commit the selection. After this action has been done, process-cancel() will no longer cancel the selection.</dd> 
 
<dd>The extend-end() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The extend-end() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>extend-start():</dt> 
<dd>Adjusts the anchor using the balance-beam method. Selects text from the anchor to the pointer position and deselects text outside that range.</dd> 
 
<dd>The extend-start() action can produce no callbacks, however, it may produce calls to the <b>XmNgainPrimaryCallback</b> and <b>XmNmotionVerifyCallback</b> procedures. See callback description for more information.</dd> 
<dt>forward-character(<b>extend</b>):</dt> 
<dd>Moves the insertion cursor one character to the right. This action may have different behavior in a right-to-left language environment.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The forward-character() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the forward-character() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>forward-word(<b>extend</b>):</dt> 
<dd>If this action is called with no argument, moves the insertion cursor to the first whitespace character or end-of-line following the next non-whitespace character. If the insertion cursor is already at the end of a word, moves the insertion cursor to the end of the next word. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>If called with an argument of <i>extend</i>, moves the insertion cursor as in the case of no argument and extends the current selection.</dd> 
 
<dd>The forward-word() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. If called with the <i>extend</i> argument, the forward-word() action may produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>grab-focus():</dt> 
<dd>This key binding performs the action defined in the <b>XmNselectionArray</b>, depending on the number of multiple mouse clicks. The default selection array ordering is one click to move the insertion cursor to the pointer position, two clicks to select a word, and three clicks to select a line of text. A single click also deselects any selected text and sets the anchor at the pointer position. This action may have different behavior in a locale other than the C locale.</dd> 
 
<dd>The grab-focus() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>Help():</dt> 
<dd>Calls the callbacks for <b>XmNhelpCallback</b> if any exist. If there are no help callbacks for this widget, this action calls the help callbacks for the nearest ancestor that has them.</dd> 
<dt>key-select(<b>right|left</b>):</dt> 
<dd>If called with an argument of <i>right</i>, moves the insertion cursor one character to the right and extends the current selection. If called with an argument of <i>left</i>, moves the insertion cursor one character to the left and extends the current selection. If called with no argument, extends the current selection.</dd> 
 
<dd>Note that after a <b>key-select</b> action, the selection will still begin at the original anchor, and will extend to the position indicated in the action call. If this new position is on the opposite side of the selection anchor from the previous selection boundary, the original selection will be deselected.</dd> 
 
<dd>The key-select() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. The key-select() action may also produce calls to the <b>XmNgainPrimaryCallback</b> procedures. See callback description for more information.</dd> 
<dt>link-primary():</dt> 
<dd>Places a link to the primary selection just before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmLINK</b> operation. The TextField widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the link to the primary selection and for taking any related actions.</dd> 
<dt>link-to():</dt> 
<dd>If a secondary selection exists, this action places a link to the secondary selection at the insertion position of the destination component. This action calls the destination's <b>XmNdestinationCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>XmLINK</b> operation.</dd> 
 
<dd>If no secondary selection exists, this action places a link to the primary selection at the pointer position. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmLINK</b> operation.</dd> 
 
<dd>The TextField widget itself performs no transfers; the <b>XmNdestinationCallback</b> procedures are responsible for inserting the link to the primary or secondary selection and for taking any related actions.</dd> 
<dt>move-destination():</dt> 
<dd>Moves the insertion cursor to the pointer position without changing any existing current selection. If there is a current selection, sets the widget as the destination widget. This also moves the widget focus to match the insertion cursor.</dd> 
 
<dd>The move-destination() action produces calls to the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>move-to():</dt> 
<dd>If a secondary selection exists, this action moves the secondary selection to the insertion position of the destination component. If the secondary selection is in the destination widget, and the secondary selection and the primary selection overlap, the result is undefined. This action calls the destination's <b>XmNdestinationCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>XmCOPY</b> operation. The destination's <b>XmNdestinationCallback</b> procedures or the destination component itself invokes the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>SECONDARY</b> selection. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>SECONDARY</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>If no secondary selection exists, this action moves the primary selection to the pointer position. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>XmMOVE</b> operation. It calls the selection owner's <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>PRIMARY</b> selection. If the transfer is successful, this action then calls the selection owner's <b>XmNconvertCallback</b> procedures for the <b>PRIMARY</b> selection and the <b>DELETE</b> target.</dd> 
 
<dd>In addition, the move-to() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>. This action may also produce calls to the <b>XmNgainPrimaryCallback</b> procedures.</dd> 
<dt>next-tab-group():</dt> 
<dd>Traverses to the next tab group.</dd> 
 
<dd>The next-tab-group() action produces no callbacks, unless it results in the widget losing focus, in which case, the <b>XmNlosingFocusCallback</b> procedures are called with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt>page-left():</dt> 
<dd>Scrolls the viewing window left one page of text.</dd> 
 
<dd>The page-left() action produces no callbacks.</dd> 
<dt>page-right():</dt> 
<dd>Scrolls the viewing window right one page of text.</dd> 
 
<dd>The page-right() action produces no callbacks.</dd> 
<dt>paste-clipboard():</dt> 
<dd>Pastes the contents of the clipboard before the insertion cursor. This action calls the <b>XmNdestinationCallback</b> procedures for the <b>CLIPBOARD</b> selection and the <b>XmCOPY</b> operation.</dd> 
 
<dd>The paste-clipboard() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>prev-tab-group():</dt> 
<dd>Traverses to the previous tab group.</dd> 
 
<dd>The prev-tab-group() action produces no callbacks, unless it results in the widget losing focus, in which case, the <b>XmNlosingFocusCallback</b> procedures are called with reason value <b>XmCR_LOSING_FOCUS</b>.</dd> 
<dt>process-bdrag()</dt> 
<dd>If the pointer is within the selection, this action starts a drag operation for the selection. This action sets the <b>XmNconvertProc</b> of the DragContext to a function that calls the <b>XmNconvertCallback</b> procedures, possibly multiple times, for the <b>_MOTIF_DROP</b> selection.</dd> 
 
<dd>If no selection exists or the pointer is outside the selection, this action prepares to start a secondary selection at the pointer position.</dd> 
<dt>process-cancel():</dt> 
<dd>Cancels the current extend-adjust(), secondary-adjust() or process-bdrag() operation and leaves the selection state as it was before the operation; otherwise, and if the parent is a manager, it passes the event to the parent.</dd> 
<dt>secondary-adjust():</dt> 
<dd>Extends the secondary selection to the pointer position.</dd> 
 
<dd>The secondary-adjust() action produces no callbacks.</dd> 
<dt>secondary-start():</dt> 
<dd>Marks the beginning of a secondary selection.</dd> 
 
<dd>The secondary-start() action produces no callbacks.</dd> 
<dt>select-all():</dt> 
<dd>Selects all text.</dd> 
 
<dd>The select-all() action can produce no callbacks, however, it may produce calls to the <b>XmNgainPrimaryCallback</b> and <b>XmNmotionVerifyCallback</b> procedures. See callback description for more information.</dd> 
<dt>self-insert():</dt> 
<dd>If <b>XmNpendingDelete</b> is True and the cursor is not disjoint from the current selection, deletes the entire selection. Inserts the character associated with the key pressed before the insertion cursor.</dd> 
 
<dd>The self-insert() action produces calls to the <b>XmNmodifyVerifyCallback</b> procedures with reason value <b>XmCR_MODIFYING_TEXT_VALUE</b>, the <b>XmNvalueChangedCallback</b> procedures with reason value <b>XmCR_VALUE_CHANGED</b>, and the <b>XmNmotionVerifyCallback</b> procedures with reason value <b>XmCR_MOVING_INSERT_CURSOR</b>.</dd> 
<dt>set-anchor():</dt> 
<dd>Resets the anchor point for extended selections. Resets the destination of secondary selection actions.</dd> 
 
<dd>The set-anchor() action produces no callbacks.</dd> 
<dt>toggle-add-mode():</dt> 
<dd>Toggles the state of Add Mode.</dd> 
 
<dd>The toggle-add-mode() action produces no callbacks.</dd> 
<dt>toggle-overstrike():</dt> 
<dd>Toggles the state of the text insertion mode. By default, characters typed into the TextField widget are inserted before the position of the insertion cursor. In overstrike mode, characters entered into the TextField widget replace the characters that directly follow the insertion cursor. In overstrike mode, when the end of a line is reached, characters are appended to the end of the line.</dd> 
 
<dd>The following traversal actions generate no callbacks unless they result in the loss of focus by the widget in question, as when <b>XmNnavigationType</b> is <b>XmNONE</b>. In this case, they produce calls to the <b>XmNlosingFocusCallback</b> procedures, with reason value <b>XmCR_FOCUS_MOVED</b>.</dd> 
<dt>traverse-home():</dt> 
<dd>Traverses to the first widget in the tab group.</dd> 
<dt>traverse-next():</dt> 
<dd>Traverses to the next widget in the tab group.</dd> 
<dt>traverse-prev():</dt> 
<dd>Traverses to the previous widget in the tab group.</dd>
</dl> <h3>Additional Behavior</h3>
<p>This widget has the following additional behavior:</p>
<dl> 
<dt><b>&lt;FocusIn&gt;</b>:</dt> 
<dd>Draws the insertion cursor as solid and starts blinking the cursor.</dd> 
<dt><b>&lt;FocusOut&gt;</b>:</dt> 
<dd>Displays the insertion cursor as a stippled I-beam unless it is the destination widget.</dd>
</dl> <h3>Virtual Bindings</h3>
<p>The bindings for virtual keys are vendor specific. For information about bindings for virtual buttons and keys, see <b><a href="/docs/linux/man/3-virtualbindings/">VirtualBindings</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-core/">Core</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatetextfield/">XmCreateTextField</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlist/">XmFontList</a></b>(3), <b><a href="/docs/linux/man/3-xmfontlistappendentry/">XmFontListAppendEntry</a></b>(3), <b><a href="/docs/linux/man/3-xmprimitive/">XmPrimitive</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldclearselection/">XmTextFieldClearSelection</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldcopy/">XmTextFieldCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldcopylink/">XmTextFieldCopyLink</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldcut/">XmTextFieldCut</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetbaseline/">XmTextFieldGetBaseline</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgeteditable/">XmTextFieldGetEditable</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetinsertionposition/">XmTextFieldGetInsertionPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetlastposition/">XmTextFieldGetLastPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetmaxlength/">XmTextFieldGetMaxLength</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetselection/">XmTextFieldGetSelection</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetselectionposition/">XmTextFieldGetSelectionPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetselectionwcs/">XmTextFieldGetSelectionWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetstring/">XmTextFieldGetString</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetstringwcs/">XmTextFieldGetStringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetsubstring/">XmTextFieldGetSubstring</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldgetsubstringwcs/">XmTextFieldGetSubstringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldinsert/">XmTextFieldInsert</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldinsertwcs/">XmTextFieldInsertWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldpaste/">XmTextFieldPaste</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldpastelink/">XmTextFieldPasteLink</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldpostoxy/">XmTextFieldPosToXY</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldremove/">XmTextFieldRemove</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldreplace/">XmTextFieldReplace</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldreplacewcs/">XmTextFieldReplaceWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetaddmode/">XmTextFieldSetAddMode</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldseteditable/">XmTextFieldSetEditable</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsethighlight/">XmTextFieldSetHighlight</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetinsertionposition/">XmTextFieldSetInsertionPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetmaxlength/">XmTextFieldSetMaxLength</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetselection/">XmTextFieldSetSelection</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetstring/">XmTextFieldSetString</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldsetstringwcs/">XmTextFieldSetStringWcs</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldshowposition/">XmTextFieldShowPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmtextfieldxytopos/">XmTextFieldXYToPos</a></b>(3), <b><a href="/docs/linux/man/3-xmvacreatetextfield/">XmVaCreateTextField</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatemanagedtextfield/">XmVaCreateManagedTextField</a></b>(3).</p>
