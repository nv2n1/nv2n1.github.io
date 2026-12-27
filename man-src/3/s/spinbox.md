---
title: "spinbox(3)"
name: "spinbox"
section: "3"
letter: "s"
url: "/docs/linux/man/3-spinbox/"
description: "spinbox – Create and manipulate 'spinbox' value spinner widgets"
---

<p>spinbox – Create and manipulate 'spinbox' value spinner widgets</p> <h2>SYNOPSIS</h2>
<pre><code>spinbox pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-activebackground	-highlightthickness	-repeatinterval</b>
<b>-background	-insertbackground	-selectbackground</b>
<b>-borderwidth	-insertborderwidth	-selectborderwidth</b>
<b>-cursor	-insertontime	-selectforeground</b>
<b>-exportselection	-insertwidth	-takefocus</b>
<b>-font	-insertofftime	-textvariable</b>
<b>-foreground	-justify	-xscrollcommand</b>
<b>-highlightbackground	-relief</b>
<b>-highlightcolor	-repeatdelay</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-buttonbackground</b>
Database Name:	<b>buttonBackground</b>
Database Class:	<b>Background</b></pre>
<dl> 
 
<dd>The background color to be used for the spin buttons.</dd>
</dl>

<pre>Command-Line Name:	<b>-buttoncursor</b>
Database Name:	<b>buttonCursor</b>
Database Class:	<b>Cursor</b></pre>
<dl> 
 
<dd>The cursor to be used when over the spin buttons. If this is empty (the default), a default cursor will be used.</dd>
</dl>

<pre>Command-Line Name:	<b>-buttondownrelief</b>
Database Name:	<b>buttonDownRelief</b>
Database Class:	<b>Relief</b></pre>
<dl> 
 
<dd>The relief to be used for the upper spin button.</dd>
</dl>

<pre>Command-Line Name:	<b>-buttonuprelief</b>
Database Name:	<b>buttonUpRelief</b>
Database Class:	<b>Relief</b></pre>
<dl> 
 
<dd>The relief to be used for the lower spin button.</dd>
</dl>

<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to invoke whenever a spinbutton is invoked. The command recognizes several percent substitutions: <b>%W</b> for the widget path, <b>%s</b> for the current value of the widget, and <b>%d</b> for the direction of the button pressed (<b>up</b> or <b>down</b>).</dd>
</dl>

<pre>Command-Line Name:	<b>-disabledbackground</b>
Database Name:	<b>disabledBackground</b>
Database Class:	<b>DisabledBackground</b></pre>
<dl> 
 
<dd>Specifies the background color to use when the spinbox is disabled. If this option is the empty string, the normal background color is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-disabledforeground</b>
Database Name:	<b>disabledForeground</b>
Database Class:	<b>DisabledForeground</b></pre>
<dl> 
 
<dd>Specifies the foreground color to use when the spinbox is disabled. If this option is the empty string, the normal foreground color is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-format</b>
Database Name:	<b>format</b>
Database Class:	<b>Format</b></pre>
<dl> 
 
<dd>Specifies an alternate format to use when setting the string value when using the <b>-from</b> and <b>-to</b> range. This must be a format specifier of the form <b>%&lt;pad&gt;.&lt;pad&gt;f</b>, as it will format a floating-point number.</dd>
</dl>

<pre>Command-Line Name:	<b>-from</b>
Database Name:	<b>from</b>
Database Class:	<b>From</b></pre>
<dl> 
 
<dd>A floating-point value corresponding to the lowest value for a spinbox, to be used in conjunction with <b>-to</b> and <b>-increment</b>. When all are specified correctly, the spinbox will use these values to control its contents. This value must be less than the <b>-to</b> option. If <b>-values</b> is specified, it supersedes this option.</dd>
</dl>

<pre>Command-Line Name:	<b>-invalidcommand or -invcmd</b>
Database Name:	<b>invalidCommand</b>
Database Class:	<b>InvalidCommand</b></pre>
<dl> 
 
<dd>Specifies a script to eval when <b>-validatecommand</b> returns 0. Setting it to an empty string disables this feature (the default). The best use of this option is to set it to <i>bell</i>. See <b>VALIDATION</b> below for more information.</dd>
</dl>

<pre>Command-Line Name:	<b>-increment</b>
Database Name:	<b>increment</b>
Database Class:	<b>Increment</b></pre>
<dl> 
 
<dd>A floating-point value specifying the increment. When used with <b>-from</b> and <b>-to</b>, the value in the widget will be adjusted by <b>-increment</b> when a spin button is pressed (up adds the value, down subtracts the value).</dd>
</dl>

<pre>Command-Line Name:	<b>-readonlybackground</b>
Database Name:	<b>readonlyBackground</b>
Database Class:	<b>ReadonlyBackground</b></pre>
<dl> 
 
<dd>Specifies the background color to use when the spinbox is readonly. If this option is the empty string, the normal background color is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Specifies one of three states for the spinbox: <b>normal</b>, <b>disabled</b>, or <b>readonly</b>. If the spinbox is readonly, then the value may not be changed using widget commands and no insertion cursor will be displayed, even if the input focus is in the widget; the contents of the widget may still be selected. If the spinbox is disabled, the value may not be changed, no insertion cursor will be displayed, the contents will not be selectable, and the spinbox may be displayed in a different color, depending on the values of the <b>-disabledforeground</b> and <b>-disabledbackground</b> options.</dd>
</dl>

<pre>Command-Line Name:	<b>-to</b>
Database Name:	<b>to</b>
Database Class:	<b>To</b></pre>
<dl> 
 
<dd>A floating-point value corresponding to the highest value for the spinbox, to be used in conjunction with <b>-from</b> and <b>-increment</b>. When all are specified correctly, the spinbox will use these values to control its contents. This value must be greater than the <b>-from</b> option. If <b>-values</b> is specified, it supersedes this option.</dd>
</dl>

<pre>Command-Line Name:	<b>-validate</b>
Database Name:	<b>validate</b>
Database Class:	<b>Validate</b></pre>
<dl> 
 
<dd>Specifies the mode in which validation should operate: <b>none</b>, <b>focus</b>, <b>focusin</b>, <b>focusout</b>, <b>key</b>, or <b>all</b>. It defaults to <b>none</b>. When you want validation, you must explicitly state which mode you wish to use. See <b>VALIDATION</b> below for more.</dd>
</dl>

<pre>Command-Line Name:	<b>-validatecommand or -vcmd</b>
Database Name:	<b>validateCommand</b>
Database Class:	<b>ValidateCommand</b></pre>
<dl> 
 
<dd>Specifies a script to evaluate when you want to validate the input in the widget. Setting it to an empty string disables this feature (the default). Validation occurs according to the value of <b>-validate</b>. This command must return a valid Tcl boolean value. If it returns 0 (or the valid Tcl boolean equivalent) then the value of the widget will not change and the <b>-invalidcommand</b> will be evaluated if it is set. If it returns 1, then value will be changed. See <b>VALIDATION</b> below for more information.</dd>
</dl>

<pre>Command-Line Name:	<b>-values</b>
Database Name:	<b>values</b>
Database Class:	<b>Values</b></pre>
<dl> 
 
<dd>Must be a proper list value. If specified, the spinbox will use these values as to control its contents, starting with the first value. This option has precedence over the <b>-from</b> and <b>-to</b> range.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies an integer value indicating the desired width of the spinbox window, in average-size characters of the widget's font. If the value is less than or equal to zero, the widget picks a size just large enough to hold its current text.</dd>
</dl>

<pre>Command-Line Name:	<b>-wrap</b>
Database Name:	<b>wrap</b>
Database Class:	<b>wrap</b></pre>
<dl> 
 
<dd>Must be a proper boolean value. If on, the spinbox will wrap around the values of data in the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>spinbox</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a spinbox widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the spinbox such as its colors, font, and relief. The <b>spinbox</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist.</p>
<p>A <b>spinbox</b> is an extended <b>entry</b> widget that allows he user to move, or spin, through a fixed set of ascending or descending values such as times or dates in addition to editing the value as in an <b>entry</b>. When first created, a spinbox's string is empty. A portion of the spinbox may be selected as described below. If a spinbox is exporting its selection (see the <b>-exportselection</b> option), then it will observe the standard protocols for handling the selection; spinbox selections are available as type <b>STRING</b>. Spinboxes also observe the standard Tk rules for dealing with the input focus. When a spinbox has the input focus it displays an <i>insertion cursor</i> to indicate where new characters will be inserted.</p>
<p>Spinboxes are capable of displaying strings that are too long to fit entirely within the widget's window. In this case, only a portion of the string will be displayed; commands described below may be used to change the view in the window. Spinboxes use the standard <b>-xscrollcommand</b> mechanism for interacting with scrollbars (see the description of the <b>-xscrollcommand</b> option for details). They also support scanning, as described below.</p> <h2>VALIDATION</h2>
<p>Validation works by setting the <b>-validatecommand</b> option to a script which will be evaluated according to the <b>-validate</b> option as follows:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>Default. This means no validation will occur.</dd> 
<dt><b>focus</b></dt> 
<dd>The <b>-validatecommand</b> will be called when the spinbox receives or loses focus.</dd> 
<dt><b>focusin</b></dt> 
<dd>The <b>-validatecommand</b> will be called when the spinbox receives focus.</dd> 
<dt><b>focusout</b></dt> 
<dd>The <b>-validatecommand</b> will be called when the spinbox loses focus.</dd> 
<dt><b>key</b></dt> 
<dd>The <b>-validatecommand</b> will be called when the spinbox is edited.</dd> 
<dt><b>all</b></dt> 
<dd>The <b>-validatecommand</b> will be called for all above conditions.</dd>
</dl>
<p>It is possible to perform percent substitutions on the <b>-validatecommand</b> and <b>-invalidcommand</b> scripts, just as you would in a <b>bind</b> script. The following substitutions are recognized:</p>
<dl> 
<dt><b>%d</b></dt> 
<dd>Type of action: 1 for <b>insert</b>, 0 for <b>delete</b>, or -1 for focus, forced or textvariable validation.</dd> 
<dt><b>%i</b></dt> 
<dd>Index of char string to be inserted/deleted, if any, otherwise -1.</dd> 
<dt><b>%P</b></dt> 
<dd>The value of the spinbox should edition occur. If you are configuring the spinbox widget to have a new textvariable, this will be the value of that textvariable.</dd> 
<dt><b>%s</b></dt> 
<dd>The current value of spinbox before edition.</dd> 
<dt><b>%S</b></dt> 
<dd>The text string being inserted/deleted, if any. Otherwise it is an empty string.</dd> 
<dt><b>%v</b></dt> 
<dd>The type of validation currently set.</dd> 
<dt><b>%V</b></dt> 
<dd>The type of validation that triggered the callback (key, focusin, focusout, forced).</dd> 
<dt><b>%W</b></dt> 
<dd>The name of the spinbox widget.</dd>
</dl>
<p>In general, the <b>-textvariable</b> and <b>-validatecommand</b> can be dangerous to mix. Any problems have been overcome so that using the <b>-validatecommand</b> will not interfere with the traditional behavior of the spinbox widget. Using the <b>-textvariable</b> for read-only purposes will never cause problems. The danger comes when you try set the <b>-textvariable</b> to something that the <b>-validatecommand</b> would not accept, which causes <b>-validate</b> to become <b>none</b> (the <b>-invalidcommand</b> will not be triggered). The same happens when an error occurs evaluating the <b>-validatecommand</b>.</p>
<p>Primarily, an error will occur when the <b>-validatecommand</b> or <b>-invalidcommand</b> encounters an error in its script while evaluating or <b>-validatecommand</b> does not return a valid Tcl boolean value. The <b>-validate</b> option will also set itself to <b>none</b> when you edit the spinbox widget from within either the <b>-validatecommand</b> or the <b>-invalidcommand</b>. Such editions will override the one that was being validated. If you wish to edit the value of the widget during validation and still have the <b>-validate</b> option set, you should include the command</p> <pre>     <i>%W config -validate %v</i></pre><p>in the <b>-validatecommand</b> or <b>-invalidcommand</b> (whichever one you were editing the spinbox widget from). It is also recommended to not set an associated <b>-textvariable</b> during validation, as that can cause the spinbox widget to become out of sync with the <b>-textvariable</b>.</p><p>Also, the <b>-validate</b> option will set itself to <b>none</b> when the spinbox value gets changed because of adjustment of <b>-from</b> or <b>-to</b> and the <b>-validatecommand</b> returns false. For instance</p> <pre>     <i>spinbox pathName -from 1 -to 10 -validate all -vcmd {return 0}</i></pre><p>will in fact set the <b>-validate</b> option to <b>none</b> because the default value for the spinbox gets changed (due to the <b>-from</b> and <b>-to</b> options) to a value not accepted by the validation script.</p><p>Moreover, forced validation is performed when invoking any spinbutton of the spinbox. If the validation script returns false in this situation, then the <b>-validate</b> option will be automatically set to <b>none</b>.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>spinbox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre><p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</p><h3>INDICES</h3>
<p>Many of the widget commands for spinboxes take one or more indices as arguments. An index specifies a particular character in the spinbox's string, in any of the following ways:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the character as a numerical index, where 0 corresponds to the first character in the string.</dd> 
<dt><b>anchor</b></dt> 
<dd>Indicates the anchor point for the selection, which is set with the <b>select from</b> and <b>select adjust</b> widget commands.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the character just after the last one in the spinbox's string. This is equivalent to specifying a numerical index equal to the length of the spinbox's string.</dd> 
<dt><b>insert</b></dt> 
<dd>Indicates the character adjacent to and immediately following the insertion cursor.</dd> 
<dt><b>sel.first</b></dt> 
<dd>Indicates the first character in the selection. It is an error to use this form if the selection is not in the spinbox window.</dd> 
<dt><b>sel.last</b></dt> 
<dd>Indicates the character just after the last one in the selection. It is an error to use this form if the selection is not in the spinbox window.</dd> 
<dt><b>@</b><i>number</i></dt> 
<dd>In this form, <i>number</i> is treated as an x-coordinate in the spinbox's window; the character spanning that x-coordinate is used. For example, “<b>@0</b>” indicates the left-most character in the window.</dd>
</dl>
<p>Abbreviations may be used for any of the forms above, e.g. “<b>e</b>” or “<b>sel.f</b>”. In general, out-of-range indices are automatically rounded to the nearest legal value.</p> <h3>SUBCOMMANDS</h3>
<p>The following commands are possible for spinbox widgets:</p>
<dl> 
<dt><i>pathName </i><b>bbox </b><i>index</i></dt> 
<dd>Returns a list of four numbers describing the bounding box of the character given by <i>index</i>. The first two elements of the list give the x and y coordinates of the upper-left corner of the screen area covered by the character (in pixels relative to the widget) and the last two elements give the width and height of the character, in pixels. The bounding box may refer to a region outside the visible area of the window.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>spinbox</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>spinbox</b> command.</dd> 
<dt><i>pathName </i><b>delete </b><i>first </i>?<i>last</i>?</dt> 
<dd>Delete one or more elements of the spinbox. <i>First</i> is the index of the first character to delete, and <i>last</i> is the index of the character just after the last one to delete. If <i>last</i> is not specified it defaults to <i>first</i>+1, i.e. a single character is deleted. This command returns an empty string.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the spinbox's string.</dd> 
<dt><i>pathName </i><b>icursor </b><i>index</i></dt> 
<dd>Arrange for the insertion cursor to be displayed just before the character given by <i>index</i>. Returns an empty string.</dd> 
<dt><i>pathName </i><b>identify</b><i> x y</i></dt> 
<dd>Returns the name of the window element corresponding to coordinates <i>x</i> and <i>y</i> in the spinbox. Return value is one of: <b>none</b>, <b>buttondown</b>, <b>buttonup</b>, <b>entry</b>.</dd> 
<dt><i>pathName </i><b>index</b><i> index</i></dt> 
<dd>Returns the numerical index corresponding to <i>index</i>.</dd> 
<dt><i>pathName </i><b>insert </b><i>index string</i></dt> 
<dd>Insert the characters of <i>string</i> just before the character indicated by <i>index</i>. Returns an empty string.</dd> 
<dt><i>pathName </i><b>invoke</b><i> element</i></dt> 
<dd>Causes the specified element, either <b>buttondown</b> or <b>buttonup</b>, to be invoked, triggering the action associated with it.</dd> 
<dt><i>pathName </i><b>scan</b> <i>option args</i></dt> 
<dd>This command is used to implement scanning on spinboxes. It has two forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>scan mark </b><i>x</i></dt> 
<dd>Records <i>x</i> and the current view in the spinbox window; used in conjunction with later <b>scan dragto</b> commands. Typically this command is associated with a mouse button press in the widget. It returns an empty string.</dd> 
<dt><i>pathName </i><b>scan dragto </b><i>x</i></dt> 
<dd>This command computes the difference between its <i>x</i> argument and the <i>x</i> argument to the last <b>scan mark</b> command for the widget. It then adjusts the view left or right by 10 times the difference in x-coordinates. This command is typically associated with mouse motion events in the widget, to produce the effect of dragging the spinbox at high speed through the window. The return value is an empty string.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>selection </b><i>option arg</i></dt> 
<dd>This command is used to adjust the selection within a spinbox. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>selection adjust </b><i>index</i></dt> 
<dd>Locate the end of the selection nearest to the character given by <i>index</i>, and adjust that end of the selection to be at <i>index</i> (i.e. including but not going beyond <i>index</i>). The other end of the selection is made the anchor point for future <b>select to</b> commands. If the selection is not currently in the spinbox, then a new selection is created to include the characters between <i>index</i> and the most recent selection anchor point, inclusive. Returns an empty string.</dd> 
<dt><i>pathName </i><b>selection clear</b></dt> 
<dd>Clear the selection if it is currently in this widget. If the selection is not in this widget then the command has no effect. Returns an empty string.</dd> 
<dt><i>pathName </i><b>selection element</b> ?<i>element</i>?</dt> 
<dd>Sets or gets the currently selected element. If a spinbutton element is specified, it will be displayed depressed.</dd> 
<dt><i>pathName </i><b>selection from </b><i>index</i></dt> 
<dd>Set the selection anchor point to just before the character given by <i>index</i>. Does not change the selection. Returns an empty string.</dd> 
<dt><i>pathName </i><b>selection present</b></dt> 
<dd>Returns 1 if there is are characters selected in the spinbox, 0 if nothing is selected.</dd> 
<dt><i>pathName </i><b>selection range </b><i>start end</i></dt> 
<dd>Sets the selection to include the characters starting with the one indexed by <i>start</i> and ending with the one just before <i>end</i>. If <i>end</i> refers to the same character as <i>start</i> or an earlier one, then the spinbox's selection is cleared.</dd> 
<dt><i>pathName </i><b>selection to </b><i>index</i></dt> 
<dd>If <i>index</i> is before the anchor point, set the selection to the characters from <i>index</i> up to but not including the anchor point. If <i>index</i> is the same as the anchor point, do nothing. If <i>index</i> is after the anchor point, set the selection to the characters from the anchor point up to but not including <i>index</i>. The anchor point is determined by the most recent <b>select from</b> or <b>select adjust</b> command in this widget. If the selection is not in this widget then a new selection is created using the most recent anchor point specified for the widget. Returns an empty string.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>set</b> ?<i>string</i>?</dt> 
<dd>If <i>string</i> is specified, the spinbox will try and set it to this value, otherwise it just returns the spinbox's string. If validation is on, it will occur when setting the string.</dd> 
<dt><i>pathName </i><b>validate</b></dt> 
<dd>This command is used to force an evaluation of the <b>-validatecommand</b> independent of the conditions specified by the <b>-validate</b> option. This is done by temporarily setting the <b>-validate</b> option to <b>all</b>. It returns 0 or 1.</dd> 
<dt><i>pathName </i><b>xview </b><i>args</i></dt> 
<dd>This command is used to query and change the horizontal position of the text in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the spinbox's text is off-screen to the left, the middle 40% is visible in the window, and 40% of the text is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>xview </b><i>index</i></dt> 
<dd>Adjusts the view in the window so that the character given by <i>index</i> is displayed at the left edge of the window.</dd> 
<dt><i>pathName </i><b>xview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that the character <i>fraction</i> of the way through the text appears at the left edge of the window. <i>Fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>pathName </i><b>xview scroll </b><i>number what</i></dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> average-width characters on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> <h2>DEFAULT BINDINGS</h2>
<p>Tk automatically creates class bindings for spinboxes that give them the following default behavior. In the descriptions below, “word” refers to a contiguous group of letters, digits, or “_” characters, or any single character other than these.</p>
<dl> 
<dt>[1]</dt> 
<dd>Clicking mouse button 1 positions the insertion cursor just before the character underneath the mouse cursor, sets the input focus to this widget, and clears any selection in the widget. Dragging with mouse button 1 strokes out a selection between the insertion cursor and the character under the mouse.</dd> 
<dt>[2]</dt> 
<dd>Double-clicking with mouse button 1 selects the word under the mouse and positions the insertion cursor at the beginning of the word. Dragging after a double click will stroke out a selection consisting of whole words.</dd> 
<dt>[3]</dt> 
<dd>Triple-clicking with mouse button 1 selects all of the text in the spinbox and positions the insertion cursor before the first character.</dd> 
<dt>[4]</dt> 
<dd>The ends of the selection can be adjusted by dragging with mouse button 1 while the Shift key is down; this will adjust the end of the selection that was nearest to the mouse cursor when button 1 was pressed. If the button is double-clicked before dragging then the selection will be adjusted in units of whole words.</dd> 
<dt>[5]</dt> 
<dd>Clicking mouse button 1 with the Control key down will position the insertion cursor in the spinbox without affecting the selection.</dd> 
<dt>[6]</dt> 
<dd>If any normal printing characters are typed in a spinbox, they are inserted at the point of the insertion cursor.</dd> 
<dt>[7]</dt> 
<dd>The view in the spinbox can be adjusted by dragging with the middle mouse button (button 2, or button 3 in TkAqua). If the middle mouse button is clicked without moving the mouse, the selection is copied into the spinbox at the position of the mouse cursor.</dd> 
<dt>[8]</dt> 
<dd>If the mouse is dragged out of the spinbox on the left or right sides while button 1 is pressed, the spinbox will automatically scroll to make more text visible (if there is more text off-screen on the side where the mouse left the window).</dd> 
<dt>[9]</dt> 
<dd>The Left and Right keys move the insertion cursor one character to the left or right; they also clear any selection in the spinbox and set the selection anchor. If Left or Right is typed with the Shift key down, then the insertion cursor moves and the selection is extended to include the new character. Control-Left and Control-Right move the insertion cursor by words, and Control-Shift-Left and Control-Shift-Right move the insertion cursor by words and also extend the selection. Control-b and Control-f behave the same as Left and Right, respectively. Meta-b and Meta-f behave the same as Control-Left and Control-Right, respectively.</dd> 
<dt>[10]</dt> 
<dd>The Home key, or Control-a, will move the insertion cursor to the beginning of the spinbox and clear any selection in the spinbox. Shift-Home moves the insertion cursor to the beginning of the spinbox and also extends the selection to that point.</dd> 
<dt>[11]</dt> 
<dd>The End key, or Control-e, will move the insertion cursor to the end of the spinbox and clear any selection in the spinbox. Shift-End moves the cursor to the end and extends the selection to that point.</dd> 
<dt>[12]</dt> 
<dd>The Select key and Control-Space set the selection anchor to the position of the insertion cursor. They do not affect the current selection. Shift-Select and Control-Shift-Space adjust the selection to the current position of the insertion cursor, selecting from the anchor to the insertion cursor if there was not any selection previously.</dd> 
<dt>[13]</dt> 
<dd>Control-/ selects all the text in the spinbox.</dd> 
<dt>[14]</dt> 
<dd>Control-\ clears any selection in the spinbox.</dd> 
<dt>[15]</dt> 
<dd>The F16 key (labelled Copy on many Sun workstations) or Meta-w copies the selection in the widget to the clipboard, if there is a selection.</dd> 
<dt>[16]</dt> 
<dd>The F20 key (labelled Cut on many Sun workstations) or Control-w copies the selection in the widget to the clipboard and deletes the selection. If there is no selection in the widget then these keys have no effect.</dd> 
<dt>[17]</dt> 
<dd>The F18 key (labelled Paste on many Sun workstations) or Control-y inserts the contents of the clipboard at the position of the insertion cursor.</dd> 
<dt>[18]</dt> 
<dd>The Delete key deletes the selection, if there is one in the spinbox. If there is no selection, it deletes the character to the right of the insertion cursor.</dd> 
<dt>[19]</dt> 
<dd>The BackSpace key and Control-h delete the selection, if there is one in the spinbox. If there is no selection, it deletes the character to the left of the insertion cursor.</dd> 
<dt>[20]</dt> 
<dd>Control-d deletes the character to the right of the insertion cursor.</dd> 
<dt>[21]</dt> 
<dd>Meta-d deletes the word to the right of the insertion cursor.</dd> 
<dt>[22]</dt> 
<dd>Control-k deletes all the characters to the right of the insertion cursor.</dd> 
<dt>[23]</dt> 
<dd>Control-t reverses the order of the two characters to the right of the insertion cursor.</dd>
</dl>
<p>If the spinbox is disabled using the <b>-state</b> option, then the spinbox's view can still be adjusted and text in the spinbox can still be selected, but no insertion cursor will be displayed and no text modifications will take place.</p>
<p>The behavior of spinboxes can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> <h2>SEE ALSO</h2>
<p>ttk::spinbox(3tk)</p> <h2>KEYWORDS</h2>
<p>spinbox, entry, widget</p>
