---
title: "ttk_widget(3)"
name: "ttk_widget"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_widget/"
description: "ttk::widget – Standard options and commands supported by Tk themed widgets"
---

<p>ttk::widget – Standard options and commands supported by Tk themed widgets</p>
 <h2>DESCRIPTION</h2>
<p>This manual describes common widget options and commands.</p> <h2>STANDARD OPTIONS</h2>
<p>The following options are supported by all Tk themed widgets:</p>

<pre>Command-Line Name:	<b>-class</b>
Database Name:	<b>undefined</b>
Database Class:	<b>undefined</b></pre>
<dl> 
 
<dd>Specifies the window class. The class is used when querying the option database for the window's other options, to determine the default bindtags for the window, and to select the widget's default layout and style. This is a read-only option: it may only be specified when the window is created, and may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-cursor</b>
Database Name:	<b>cursor</b>
Database Class:	<b>Cursor</b></pre>
<dl> 
 
<dd>Specifies the mouse cursor to be used for the widget. See <b>Tk_GetCursor</b> and <i>cursors(3tk)</i> in the Tk reference manual for the legal values. If set to the empty string (the default), the cursor is inherited from the parent widget.</dd>
</dl>

<pre>Command-Line Name:	<b>-takefocus</b>
Database Name:	<b>takeFocus</b>
Database Class:	<b>TakeFocus</b></pre>
<dl> 
 
<dd>Determines whether the window accepts the focus during keyboard traversal. Either <b>0</b>, <b>1</b>, a command prefix (to which the widget path is appended, and which should return <b>0</b> or <b>1</b>), or the empty string. See <i>options(3tk)</i> in the Tk reference manual for the full description.</dd>
</dl>

<pre>Command-Line Name:	<b>-style</b>
Database Name:	<b>style</b>
Database Class:	<b>Style</b></pre>
<dl> 
 
<dd>May be used to specify a custom widget style.</dd>
</dl> <h2>SCROLLABLE WIDGET OPTIONS</h2>
<p>The following options are supported by widgets that are controllable by a scrollbar. See <i>scrollbar(3tk)</i> for more information</p>

<pre>Command-Line Name:	<b>-xscrollcommand</b>
Database Name:	<b>xScrollCommand</b>
Database Class:	<b>ScrollCommand</b></pre>
<dl> 
 
<dd>A command prefix, used to communicate with horizontal scrollbars.</dd>
</dl>
<p>When the view in the widget's window changes, the widget will generate a Tcl command by concatenating the scroll command and two numbers. Each of the numbers is a fraction between 0 and 1 indicating a position in the document; 0 indicates the beginning, and 1 indicates the end. The first fraction indicates the first information in the widget that is visible in the window, and the second fraction indicates the information just after the last portion that is visible.</p><p>Typically the <b>-xscrollcommand</b> option consists of the path name of a <b>scrollbar</b> widget followed by “set”, e.g. “.x.scrollbar set”. This will cause the scrollbar to be updated whenever the view in the window changes.</p>
<p>If this option is set to the empty string (the default), then no command will be executed.</p> 
<pre>Command-Line Name:	<b>-yscrollcommand</b>
Database Name:	<b>yScrollCommand</b>
Database Class:	<b>ScrollCommand</b></pre>
<dl> 
 
<dd>A command prefix, used to communicate with vertical scrollbars. See the description of <b>-xscrollcommand</b> above for details.</dd>
</dl> <h2>LABEL OPTIONS</h2>
<p>The following options are supported by labels, buttons, and other button-like widgets:</p>

<pre>Command-Line Name:	<b>-compound</b>
Database Name:	<b>compound</b>
Database Class:	<b>Compound</b></pre>
<dl> 
 
<dd>Specifies how to display the image relative to the text, in the case both <b>-text</b> and <b>-image</b> are present. If set to the empty string (the default), the rules described in the &quot;Elements&quot; section of <i>ttk::intro(3tk)</i> explain which value is actually used. The other valid values are:</dd>
</dl> <dl> 
<dt>text</dt> 
<dd>Display text only.</dd> 
<dt>image</dt> 
<dd>Display image only.</dd> 
<dt>center</dt> 
<dd>Display text centered on top of image.</dd> 
<dt>top</dt> 
 
<dt>bottom</dt> 
 
<dt>left</dt> 
 
<dt>right</dt> 
<dd>Display image above, below, left of, or right of the text, respectively.</dd> 
<dt>none</dt> 
<dd>Display the image if present, otherwise the text.</dd>
</dl> 
<pre>Command-Line Name:	<b>-font</b>
Database Name:	<b>font</b>
Database Class:	<b>Font</b></pre>
<dl> 
 
<dd>Font to use for the text displayed by the widget.</dd>
</dl>

<pre>Command-Line Name:	<b>-foreground</b>
Database Name:	<b>textColor</b>
Database Class:	<b>TextColor</b></pre>
<dl> 
 
<dd>The widget's foreground color. If unspecified, the theme default is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-image</b>
Database Name:	<b>image</b>
Database Class:	<b>Image</b></pre>
<dl> 
 
<dd>Specifies an image to display. This is a list of 1 or more elements. The first element is the default image name. The rest of the list is a sequence of <i>statespec / value</i> pairs as per <b>style map</b>, specifying different images to use when the widget is in a particular state or combination of states. All images in the list should have the same size.</dd>
</dl>

<pre>Command-Line Name:	<b>-padding</b>
Database Name:	<b>padding</b>
Database Class:	<b>Padding</b></pre>
<dl> 
 
<dd>Specifies the internal padding for the widget. The padding is a list of up to four length specifications <i>left top right bottom</i>. If fewer than four elements are specified, <i>bottom</i> defaults to <i>top</i>, <i>right</i> defaults to <i>left</i>, and <i>top</i> defaults to <i>left</i>. In other words, a list of three numbers specify the left, vertical, and right padding; a list of two numbers specify the horizontal and the vertical padding; a single number specifies the same padding all the way around the widget.</dd>
</dl>

<pre>Command-Line Name:	<b>-text</b>
Database Name:	<b>text</b>
Database Class:	<b>Text</b></pre>
<dl> 
 
<dd>Specifies a text string to be displayed inside the widget (unless overridden by <b>-textvariable</b> for the widgets supporting this option).</dd>
</dl>

<pre>Command-Line Name:	<b>-textvariable</b>
Database Name:	<b>textVariable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>Specifies the name of a global variable whose value will be used in place of the <b>-text</b> resource.</dd>
</dl>

<pre>Command-Line Name:	<b>-underline</b>
Database Name:	<b>underline</b>
Database Class:	<b>Underline</b></pre>
<dl> 
 
<dd>If set, specifies the integer index (0-based) of a character to underline in the text string. The underlined character is used for mnemonic activation.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>If greater than zero, specifies how much space, in character widths, to allocate for the text label. If less than zero, specifies a minimum width. If zero or unspecified, the natural width of the text label is used.</dd>
</dl> <h2>COMPATIBILITY OPTIONS</h2>
<p>This option is only available for themed widgets that have “corresponding” traditional Tk widgets.</p>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>May be set to <b>normal</b> or <b>disabled</b> to control the <b>disabled</b> state bit. This is a write-only option: setting it changes the widget state, but the <b>state</b> widget command does not affect the <b>-state</b> option.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the named option: the elements of the list are the option name, database name, database class, default value, and current value. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i>.</dd> 
<dt><i>pathName </i><b>identify element </b><i>x y</i></dt> 
<dd>Returns the name of the element under the point given by <i>x</i> and <i>y</i>, or an empty string if the point does not lie within any element. <i>x</i> and <i>y</i> are pixel coordinates relative to the widget. Some widgets accept other <b>identify</b> subcommands described in these widgets documentation.</dd> 
<dt><i>pathName </i><b>instate </b><i>statespec</i> ?<i>script</i>?</dt> 
<dd>Test the widget's state. If <i>script</i> is not specified, returns 1 if the widget state matches <i>statespec</i> and 0 otherwise. If <i>script</i> is specified, equivalent to</dd>
</dl> <pre>if {[<i>pathName</i> instate <i>stateSpec</i>]} <i>script</i></pre> <dl> 
<dt><i>pathName </i><b>state</b> ?<i>stateSpec</i>?</dt> 
<dd>Modify or inquire widget state. If <i>stateSpec</i> is present, sets the widget state: for each flag in <i>stateSpec</i>, sets the corresponding flag or clears it if prefixed by an exclamation point.</dd>
</dl>
<p>Returns a new state spec indicating which flags were changed:</p>
<pre>set changes [<i>pathName </i>state <i>spec</i>]
<i>pathName </i>state $changes</pre>
<p>will restore <i>pathName</i> to the original state. If <i>stateSpec</i> is not specified, returns a list of the currently-enabled state flags.</p>
<dl> 
<dt><i>pathName </i><b>xview </b><i>args</i></dt> 
<dd>This command is used to query and change the horizontal position of the content in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the widget's content is off-screen to the left, the middle 40% is visible in the window, and 40% of the content is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>xview</b><i> index</i></dt> 
<dd>Adjusts the view in the window so that the content given by <i>index</i> is displayed at the left edge of the window.</dd> 
<dt><i>pathName </i><b>xview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that the character <i>fraction</i> of the way through the content appears at the left edge of the window. <i>Fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>pathName </i><b>xview scroll </b><i>number what</i></dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> average-width characters on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview </b><i>args</i></dt> 
<dd>This command is used to query and change the vertical position of the content in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the vertical span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the widget's content is off-screen to the top, the middle 40% is visible in the window, and 40% of the content is off-screen to the bottom. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>yview</b><i> index</i></dt> 
<dd>Adjusts the view in the window so that the content given by <i>index</i> is displayed at the top edge of the window.</dd> 
<dt><i>pathName </i><b>yview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that the item <i>fraction</i> of the way through the content appears at the top edge of the window. <i>Fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>pathName </i><b>yview scroll </b><i>number what</i></dt> 
<dd>This command shifts the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> average-width characters on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then items farther to the top become visible; if it is positive then items farther to the bottom become visible.</dd>
</dl> <h2>WIDGET STATES</h2>
<p>The widget state is a bitmap of independent state flags. Widget state flags include:</p>
<dl> 
<dt><b>active</b></dt> 
<dd>The mouse cursor is over the widget and pressing a mouse button will cause some action to occur. (aka “prelight” (Gnome), “hot” (Windows), “hover”).</dd> 
<dt><b>disabled</b></dt> 
<dd>Widget is disabled under program control (aka “unavailable”, “inactive”).</dd> 
<dt><b>focus</b></dt> 
<dd>Widget has keyboard focus.</dd> 
<dt><b>pressed</b></dt> 
<dd>Widget is being pressed (aka “armed” in Motif).</dd> 
<dt><b>selected</b></dt> 
<dd>“On”, “true”, or “current” for things like checkbuttons and radiobuttons.</dd> 
<dt><b>background</b></dt> 
<dd>Windows and the Mac have a notion of an “active” or foreground window. The <b>background</b> state is set for widgets in a background window, and cleared for those in the foreground window.</dd> 
<dt><b>readonly</b></dt> 
<dd>Widget should not allow user modification.</dd> 
<dt><b>alternate</b></dt> 
<dd>A widget-specific alternate display format. For example, used for checkbuttons and radiobuttons in the “tristate” or “mixed” state, and for buttons with <b>-default active</b>.</dd> 
<dt><b>invalid</b></dt> 
<dd>The widget's value is invalid. (Potential uses: scale widget value out of bounds, entry widget value failed validation.)</dd> 
<dt><b>hover</b></dt> 
<dd>The mouse cursor is within the widget. This is similar to the <b>active</b> state; it is used in some themes for widgets that provide distinct visual feedback for the active widget in addition to the active element within the widget.</dd> 
<dt><b>user1</b>-<b>user3</b></dt> 
<dd>Freely usable for other purposes</dd>
</dl>
<p>A <i>state specification</i> or <i>stateSpec</i> is a list of state names, optionally prefixed with an exclamation point (!) indicating that the bit is off.</p> <h2>EXAMPLES</h2> <pre>set b [ttk::button .b]
# Disable the widget:
$b <b>state</b> disabled
# Invoke the widget only if it is currently pressed and enabled:
$b <b>instate</b> {pressed !disabled} { .b invoke }
# Reenable widget:
$b <b>state</b> !disabled</pre> <h2>SEE ALSO</h2>
<p>ttk::intro(3tk), ttk::style(3tk)</p> <h2>KEYWORDS</h2>
<p>state, configure, option</p>
