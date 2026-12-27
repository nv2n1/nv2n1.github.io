---
title: "ttk_entry(3)"
name: "ttk_entry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_entry/"
description: "ttk::entry – Editable text field widget"
---

<p>ttk::entry – Editable text field widget</p> <h2>SYNOPSIS</h2>
<p>ttk::entry pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>An <b>ttk::entry</b> widget displays a one-line text string and allows that string to be edited by the user. The value of the string may be linked to a Tcl variable with the <b>-textvariable</b> option. Entry widgets support horizontal scrolling with the standard <b>-xscrollcommand</b> option and <b>xview</b> widget command.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor</b>
<b>-font	-foreground</b>
<b>-style</b>
<b>-takefocus	-xscrollcommand</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-exportselection</b>
Database Name:	<b>exportSelection</b>
Database Class:	<b>ExportSelection</b></pre>
<dl> 
 
<dd>A boolean value specifying whether or not a selection in the widget should be linked to the X selection. If the selection is exported, then selecting in the widget deselects the current X selection, selecting outside the widget deselects any widget selection, and the widget will respond to selection retrieval requests when it has a selection.</dd>
</dl>

<pre>Command-Line Name:	<b>-invalidcommand</b>
Database Name:	<b>invalidCommand</b>
Database Class:	<b>InvalidCommand</b></pre>
<dl> 
 
<dd>A script template to evaluate whenever the <b>-validatecommand</b> returns 0. See <b>VALIDATION</b> below for more information.</dd>
</dl>

<pre>Command-Line Name:	<b>-justify</b>
Database Name:	<b>justify</b>
Database Class:	<b>Justify</b></pre>
<dl> 
 
<dd>Specifies how the text is aligned within the entry widget. One of <b>left</b>, <b>center</b>, or <b>right</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-show</b>
Database Name:	<b>show</b>
Database Class:	<b>Show</b></pre>
<dl> 
 
<dd>If this option is specified, then the true contents of the entry are not displayed in the window. Instead, each character in the entry's value will be displayed as the first character in the value of this option, such as “*” or a bullet. This is useful, for example, if the entry is to be used to enter a password. If characters in the entry are selected and copied elsewhere, the information copied will be what is displayed, not the true contents of the entry.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Compatibility option; see <i>ttk::widget(3tk)</i> for details. Specifies one of three states for the entry, <b>normal</b>, <b>disabled</b>, or <b>readonly</b>. See <b>WIDGET STATES</b>, below.</dd>
</dl>

<pre>Command-Line Name:	<b>-textvariable</b>
Database Name:	<b>textVariable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>Specifies the name of a global variable whose value is linked to the entry widget's contents. Whenever the variable changes value, the widget's contents are updated, and vice versa.</dd>
</dl>

<pre>Command-Line Name:	<b>-validate</b>
Database Name:	<b>validate</b>
Database Class:	<b>Validate</b></pre>
<dl> 
 
<dd>Specifies the mode in which validation should operate: <b>none</b>, <b>focus</b>, <b>focusin</b>, <b>focusout</b>, <b>key</b>, or <b>all</b>. Default is <b>none</b>, meaning that validation is disabled. See <b>VALIDATION</b> below.</dd>
</dl>

<pre>Command-Line Name:	<b>-validatecommand</b>
Database Name:	<b>validateCommand</b>
Database Class:	<b>ValidateCommand</b></pre>
<dl> 
 
<dd>A script template to evaluate whenever validation is triggered. If set to the empty string (the default), validation is disabled. The script must return a boolean value. See <b>VALIDATION</b> below.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies an integer value indicating the desired width of the entry window, in average-size characters of the widget's font.</dd>
</dl> <h2>NOTES</h2>
<p>A portion of the entry may be selected as described below. If an entry is exporting its selection (see the <b>-exportselection</b> option), then it will observe the standard X11 protocols for handling the selection; entry selections are available as type <b>STRING</b>. Entries also observe the standard Tk rules for dealing with the input focus. When an entry has the input focus it displays an <i>insert cursor</i> to indicate where new characters will be inserted.</p>
<p>Entries are capable of displaying strings that are too long to fit entirely within the widget's window. In this case, only a portion of the string will be displayed; commands described below may be used to change the view in the window. Entries use the standard <b>-xscrollcommand</b> mechanism for interacting with scrollbars (see the description of the <b>-xscrollcommand</b> option for details).</p> <h2>INDICES</h2>
<p>Many of the <b>entry</b> widget commands take one or more indices as arguments. An index specifies a particular character in the entry's string, in any of the following ways:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the character as a numerical index, where 0 corresponds to the first character in the string.</dd> 
<dt><b>@</b><i>number</i></dt> 
<dd>In this form, <i>number</i> is treated as an x-coordinate in the entry's window; the character spanning that x-coordinate is used. For example, “<b>@0</b>” indicates the left-most character in the window.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the character just after the last one in the entry's string. This is equivalent to specifying a numerical index equal to the length of the entry's string.</dd> 
<dt><b>insert</b></dt> 
<dd>Indicates the character adjacent to and immediately following the insert cursor.</dd> 
<dt><b>sel.first</b></dt> 
<dd>Indicates the first character in the selection. It is an error to use this form if the selection is not in the entry window.</dd> 
<dt><b>sel.last</b></dt> 
<dd>Indicates the character just after the last one in the selection. It is an error to use this form if the selection is not in the entry window.</dd>
</dl>
<p>Abbreviations may be used for any of the forms above, e.g. “<b>e</b>” or “<b>sel.l</b>”. In general, out-of-range indices are automatically rounded to the nearest legal value.</p> <h2>WIDGET COMMAND</h2>
<p>The following subcommands are possible for entry widgets:</p>
<dl> 
<dt><i>pathName </i><b>bbox </b><i>index</i></dt> 
<dd>Returns a list of four numbers describing the bounding box of the character given by <i>index</i>. The first two elements of the list give the x and y coordinates of the upper-left corner of the screen area covered by the character (in pixels relative to the widget) and the last two elements give the width and height of the character, in pixels. The bounding box may refer to a region outside the visible area of the window.</dd> 
<dt><i>pathName </i><b>delete </b><i>first </i>?<i>last</i>?</dt> 
<dd>Delete one or more elements of the entry. <i>First</i> is the index of the first character to delete, and <i>last</i> is the index of the character just after the last one to delete. If <i>last</i> is not specified it defaults to <i>first</i>+1, i.e. a single character is deleted. This command returns the empty string.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the entry's string.</dd> 
<dt><i>pathName </i><b>icursor </b><i>index</i></dt> 
<dd>Arrange for the insert cursor to be displayed just before the character given by <i>index</i>. Returns the empty string.</dd> 
<dt><i>pathName </i><b>index</b><i> index</i></dt> 
<dd>Returns the numerical index corresponding to <i>index</i>.</dd> 
<dt><i>pathName </i><b>insert </b><i>index string</i></dt> 
<dd>Insert <i>string</i> just before the character indicated by <i>index</i>. Returns the empty string.</dd> 
<dt><i>pathName </i><b>selection </b><i>option arg</i></dt> 
<dd>This command is used to adjust the selection within an entry. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>selection clear</b></dt> 
<dd>Clear the selection if it is currently in this widget. If the selection is not in this widget then the command has no effect. Returns the empty string.</dd> 
<dt><i>pathName </i><b>selection present</b></dt> 
<dd>Returns 1 if there is are characters selected in the entry, 0 if nothing is selected.</dd> 
<dt><i>pathName </i><b>selection range </b><i>start</i> <i>end</i></dt> 
<dd>Sets the selection to include the characters starting with the one indexed by <i>start</i> and ending with the one just before <i>end</i>. If <i>end</i> refers to the same character as <i>start</i> or an earlier one, then the entry's selection is cleared.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>validate</b></dt> 
<dd>Force revalidation, independent of the conditions specified by the <b>-validate</b> option. Returns 0 if validation fails, 1 if it succeeds. Sets or clears the <b>invalid</b> state accordingly. See <b>VALIDATION</b> below for more details.</dd>
</dl>
<p>The entry widget also supports the following generic <b>ttk::widget</b> widget subcommands (see <i>ttk::widget(3tk)</i> for details):</p> <pre><b>cget</b>	<b>configure</b>	<b>identify</b>
<b>instate</b>	<b>state</b>	<b>xview</b></pre>  <h2>VALIDATION</h2>
<p>The <b>-validate</b>, <b>-validatecommand</b>, and <b>-invalidcommand</b> options are used to enable entry widget validation.</p> <h3>VALIDATION MODES</h3>
<p>There are two main validation modes: <i>prevalidation</i>, in which the <b>-validatecommand</b> is evaluated prior to each edit and the return value is used to determine whether to accept or reject the change; and <i>revalidation</i>, in which the <b>-validatecommand</b> is evaluated to determine whether the current value is valid.</p>
<p>The <b>-validate</b> option determines when validation occurs; it may be set to any of the following values:</p> <dl> 
<dt><b>none</b></dt> 
<dd>Default. This means validation will only occur when specifically requested by the <b>validate</b> widget command.</dd> 
<dt><b>key</b></dt> 
<dd>The entry will be prevalidated prior to each edit (specifically, whenever the <b>insert</b> or <b>delete</b> widget commands are called). If prevalidation fails, the edit is rejected.</dd> 
<dt><b>focus</b></dt> 
<dd>The entry is revalidated when the entry receives or loses focus.</dd> 
<dt><b>focusin</b></dt> 
<dd>The entry is revalidated when the entry receives focus.</dd> 
<dt><b>focusout</b></dt> 
<dd>The entry is revalidated when the entry loses focus.</dd> 
<dt><b>all</b></dt> 
<dd>Validation is performed for all above conditions.</dd>
</dl> <p>The <b>-invalidcommand</b> is evaluated whenever the <b>-validatecommand</b> returns a false value.</p>
<p>The <b>-validatecommand</b> and <b>-invalidcommand</b> may modify the entry widget's value via the widget <b>insert</b> or <b>delete</b> commands, or by setting the linked <b>-textvariable</b>. If either does so during prevalidation, then the edit is rejected regardless of the value returned by the <b>-validatecommand</b>.</p>
<p>If <b>-validatecommand</b> is empty (the default), validation always succeeds.</p> <h3>VALIDATION SCRIPT SUBSTITUTIONS</h3>
<p>It is possible to perform percent substitutions on the <b>-validatecommand</b> and <b>-invalidcommand</b>, just as in a <b>bind</b> script. The following substitutions are recognized:</p> <dl> 
<dt><b>%d</b></dt> 
<dd>Type of action: 1 for <b>insert</b> prevalidation, 0 for <b>delete</b> prevalidation, or -1 for revalidation.</dd> 
<dt><b>%i</b></dt> 
<dd>Index of character string to be inserted/deleted, if any, otherwise -1.</dd> 
<dt><b>%P</b></dt> 
<dd>In prevalidation, the new value of the entry if the edit is accepted. In revalidation, the current value of the entry.</dd> 
<dt><b>%s</b></dt> 
<dd>The current value of entry prior to editing.</dd> 
<dt><b>%S</b></dt> 
<dd>The text string being inserted/deleted, if any, {} otherwise.</dd> 
<dt><b>%v</b></dt> 
<dd>The current value of the <b>-validate</b> option.</dd> 
<dt><b>%V</b></dt> 
<dd>The validation condition that triggered the callback (<b>key</b>, <b>focusin</b>, <b>focusout</b>, or <b>forced</b>).</dd> 
<dt><b>%W</b></dt> 
<dd>The name of the entry widget.</dd>
</dl> <h3>DIFFERENCES FROM TK ENTRY WIDGET VALIDATION</h3>
<p>The standard Tk entry widget automatically disables validation (by setting <b>-validate</b> to <b>none</b>) if the <b>-validatecommand</b> or <b>-invalidcommand</b> modifies the entry's value. The Tk themed entry widget only disables validation if one of the validation scripts raises an error, or if <b>-validatecommand</b> does not return a valid boolean value. (Thus, it is not necessary to re-enable validation after modifying the entry value in a validation script).</p>
<p>In addition, the standard entry widget invokes validation whenever the linked <b>-textvariable</b> is modified; the Tk themed entry widget does not.</p> <h2>DEFAULT BINDINGS</h2>
<p>The entry widget's default bindings enable the following behavior. In the descriptions below, “word” refers to a contiguous group of letters, digits, or “_” characters, or any single character other than these.</p>
<dl> 
<dt> •</dt> 
<dd>Clicking mouse button 1 positions the insert cursor just before the character underneath the mouse cursor, sets the input focus to this widget, and clears any selection in the widget. Dragging with mouse button 1 down strokes out a selection between the insert cursor and the character under the mouse.</dd> 
<dt> •</dt> 
<dd>Double-clicking with mouse button 1 selects the word under the mouse and positions the insert cursor at the end of the word. Dragging after a double click strokes out a selection consisting of whole words.</dd> 
<dt> •</dt> 
<dd>Triple-clicking with mouse button 1 selects all of the text in the entry and positions the insert cursor at the end of the line.</dd> 
<dt> •</dt> 
<dd>The ends of the selection can be adjusted by dragging with mouse button 1 while the Shift key is down. If the button is double-clicked before dragging then the selection will be adjusted in units of whole words.</dd> 
<dt> •</dt> 
<dd>Clicking mouse button 1 with the Control key down will position the insert cursor in the entry without affecting the selection.</dd> 
<dt> •</dt> 
<dd>If any normal printing characters are typed in an entry, they are inserted at the point of the insert cursor.</dd> 
<dt> •</dt> 
<dd>The view in the entry can be adjusted by dragging with the middle mouse button (button 2, or button 3 in TkAqua). If the middle mouse button is clicked without moving the mouse, the selection is copied into the entry at the position of the mouse cursor.</dd> 
<dt> •</dt> 
<dd>If the mouse is dragged out of the entry on the left or right sides while button 1 is pressed, the entry will automatically scroll to make more text visible (if there is more text off-screen on the side where the mouse left the window).</dd> 
<dt> •</dt> 
<dd>The Left and Right keys move the insert cursor one character to the left or right; they also clear any selection in the entry. If Left or Right is typed with the Shift key down, then the insertion cursor moves and the selection is extended to include the new character. Control-Left and Control-Right move the insert cursor by words, and Control-Shift-Left and Control-Shift-Right move the insert cursor by words and also extend the selection. Control-b and Control-f behave the same as Left and Right, respectively.</dd> 
<dt> •</dt> 
<dd>The Home key and Control-a move the insert cursor to the beginning of the entry and clear any selection in the entry. Shift-Home moves the insert cursor to the beginning of the entry and extends the selection to that point.</dd> 
<dt> •</dt> 
<dd>The End key and Control-e move the insert cursor to the end of the entry and clear any selection in the entry. Shift-End moves the cursor to the end and extends the selection to that point.</dd> 
<dt> •</dt> 
<dd>Control-/ selects all the text in the entry.</dd> 
<dt> •</dt> 
<dd>Control-\ clears any selection in the entry.</dd> 
<dt> •</dt> 
<dd>The standard Tk &lt;&lt;Cut&gt;&gt;, &lt;&lt;Copy&gt;&gt;, &lt;&lt;Paste&gt;&gt;, and &lt;&lt;Clear&gt;&gt; virtual events operate on the selection in the expected manner.</dd> 
<dt> •</dt> 
<dd>The Delete key deletes the selection, if there is one in the entry. If there is no selection, it deletes the character to the right of the insert cursor.</dd> 
<dt> •</dt> 
<dd>The BackSpace key and Control-h delete the selection, if there is one in the entry. If there is no selection, it deletes the character to the left of the insert cursor.</dd> 
<dt> •</dt> 
<dd>Control-d deletes the character to the right of the insert cursor.</dd> 
<dt> •</dt> 
<dd>Control-k deletes all the characters to the right of the insertion cursor.</dd>
</dl> <h2>WIDGET STATES</h2>
<p>In the <b>disabled</b> state, the entry cannot be edited and the text cannot be selected. In the <b>readonly</b> state, no insert cursor is displayed and the entry cannot be edited (specifically: the <b>insert</b> and <b>delete</b> commands have no effect). The <b>disabled</b> state is the same as <b>readonly</b>, and in addition text cannot be selected.</p>
<p>Note that changes to the linked <b>-textvariable</b> will still be reflected in the entry, even if it is disabled or readonly.</p>
<p>Typically, the text is “grayed-out” in the <b>disabled</b> state, and a different background is used in the <b>readonly</b> state.</p>
<p>The entry widget sets the <b>invalid</b> state if revalidation fails, and clears it whenever validation succeeds.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::entry</b> is <b>TEntry</b>.</p>
<p>Dynamic states: <b>disabled</b>, <b>focus</b>, <b>readonly</b>.</p>
<p><b>TEntry</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i></p>
<p>For backwards compatibility, when using the aqua theme (for macOS), this option behaves as an alias for the <b>-fieldbackground</b> provided that no value is specified for <b>-fieldbackground</b>. Otherwise it is ignored.</p><p><b>-bordercolor</b> <i>color</i>
<br/>
<b>-darkcolor</b> <i>color</i>
<br/>
<b>-fieldbackground</b> <i>color</i></p><p>Some themes use a graphical background and their field background colors cannot be changed.</p><p><b>-foreground</b> <i>color</i>
<br/>
<b>-insertcolor</b> <i>color</i>
<br/>
<b>-insertwidth</b> <i>amount</i>
<br/>
<b>-lightcolor</b> <i>color</i>
<br/>
<b>-padding</b> <i>padding</i>
<br/>
<b>-relief</b> <i>relief</i>
<br/>
<b>-selectbackground</b> <i>color</i>
<br/>
<b>-selectborderwidth</b> <i>amount</i>
<br/>
<b>-selectforeground</b> <i>color</i></p><p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), entry(3tk)</p> <h2>KEYWORDS</h2>
<p>entry, widget, text field</p>
