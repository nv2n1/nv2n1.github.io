---
title: "tixTList(3)"
name: "tixtlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixtlist/"
description: "tixTList – Create and manipulate Tix Tabular List widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixTList - Create and manipulate Tix Tabular List widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixTList pathName ?options? -background -borderWidth -cursor -foreground -font -height -highlightColor -highlightThickness -relief -selectBackground -selectForeground -xScrollCommand -yScrollCommand -width</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browsecmd</i>] Specifies a TCL command to be executed when the user browses through the entries in the TList widget. [<b>-command</b> <i>command</i>] Specifies the TCL command to be executed when the user invokes a list entry in the TList widget. Normally the user invokes a list entry by double-clicking it or pressing the Return key. [<b>-foreground</b> <i>foreground</i>] Specifies the default foreground color for the list entries. [<b>-height</b> <i>height</i>] Specifies the desired height for the window in number of characters. [<b>-itemtype</b> <i>itemType</i>] Specifies the default type of display item for this TList widget. When you call the <b>insert</b> widget commands, display items of this type will be created if the <b>-itemtype</b> option is not specified . [<b>-orient</b> <i>orient</i>] Specifies the order of tabularizing the list entries. When set to &quot;<b>vertical</b>&quot;, the entries are arranged in a column, from top to bottom. If the entries cannot be contained in one column, the remaining entries will go to the next column, and so on. When set to &quot;<b>horizontal</b>&quot;, the entries are arranged in a row, from left to right. If the entries cannot be contained in one row, the remaining entries will go to the next row, and so on. [<b>-padx</b> <i>padX</i>] The default horizontal padding for list entries. [<b>-padx</b> <i>padY</i>] The default vertical padding for list entries. [<b>-selectbackground</b> <i>selectBackground</i>] Specifies the background color for the selected list entries. [<b>-selectborderwidth</b> <i>selectBorderWidth</i>] Specifies a non-negative value indicating the width of the 3-D border to draw around selected items. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. [<b>-selectforeground</b> <i>selectForeground</i>] Specifies the foreground color for the selected list entries. [<b>-selectmode</b> <i>selectMode</i>] Specifies one of several styles for manipulating the selection. The value of the option may be arbitrary, but the default bindings expect it to be either <b>single</b>, <b>browse</b>, <b>multiple</b>, or <b>extended</b>; the default value is <b>single</b>. [<b>-sizecmd</b> <i>sizeCmd</i>] Specifies a TCL script to be called whenever the TList widget changes its size. This command can be useful to implement &quot;user scroll bars when needed&quot; features. [<b>-state</b> <i>state</i>] Specifies whether the TList command should react to user actions. When set to &quot;<b>normal</b>&quot;, the TList reacts to user actions in the normal way. When set to &quot;<b>disabled</b>&quot;, the TList can only be scrolled, but its entries cannot be selected or activated. [<b>-width</b> <i>width</i>] Specifies the desired width for the window in characters.</p> <h2>DESCRIPTION</h2>
<p>The <b>tixTList</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a TList widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the TList widget such as its cursor and relief.</p>
<p>The TList widget can be used to display data in a tabular format. The list entries of a TList widget are similar to the entries in the Tk listbox widget. The main differences are (1) the TList widget can display the list entries in a two dimensional format and (2) you can use graphical images as well as multiple colors and fonts for the list entries.</p>
<p>Each list entry is identified by an <b>index</b>, which can be in the following forms:</p> <dl> 
<dt><i>number</i></dt> 
<dd>An integer that indicates the position of the entry in the list. 0 means the first position, 1 means the second position, and so on.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the end of the listbox. For some commands this means just after the last entry; for other commands it means the last entry.</dd> 
<dt><b>@</b><i>x</i>,<i>y</i></dt> 
<dd>Indicates the element that covers the point in the listbox window specified by x and y (in pixel coordinates). If no element covers that point, then the closest element to that point is used.</dd>
</dl> <h2>DISPLAY ITEMS</h2>
<p>Each list entry in an TList widget is associated with a <b>display</b> <b>item</b>. The display item determines what visual information should be displayed for this list entry. Please see the <b>tixDisplayStyle</b> manual page for a list of all display items.</p>
<p>When a list entry is created by the <b>insert</b> command, the type of its display item is determined by the <b>-itemtype</b> option passed to these commands. If the <b>-itemtype</b> is omitted, then by default the type specified by this TList widget's <b>-itemtype</b> option is used.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>tixTList</b> command creates a new Tcl command whose name is the same as the path name of the TList widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the TList widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for TList widgets:</p><dl> 
<dt><i>pathName </i><b>anchor set </b><i>index</i></dt> 
<dd>Sets the anchor to the list entry identified by <i>index</i>. The anchor is the end of the selection that is fixed while dragging out a selection with the mouse.</dd> 
<dt><i>pathName </i><b>anchor clear</b></dt> 
<dd>Removes the anchor, if any, from this TList widget. This only removes the surrounding highlights of the anchor entry and does not affect its selection status.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixTList</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixTList</b> command.</dd> 
<dt><i>pathName </i><b>delete</b> <i>from</i> ?<i>to</i>?</dt> 
<dd>Deletes one or more list entries between the two entries specified by the indices <i>from</i> and <i>to</i>. If <i>to</i> is not specified, deletes the single entry specified by <i>from</i>.</dd> 
<dt><i>pathName </i><b>dragsite set </b><i>index</i></dt> 
<dd>Sets the dragsite to the list entry identified by <i>index</i>. The dragsite is used to indicate the source of a drag-and-drop action. Currently drag-and-drop functionality has not been implemented in Tix yet.</dd> 
<dt><i>pathName </i><b>dragsite clear</b></dt> 
<dd>Remove the dragsite, if any, from the this TList widget. This only removes the surrounding highlights of the dragsite entry and does not affect its selection status.</dd> 
<dt><i>pathName </i><b>dropsite set </b><i>index</i></dt> 
<dd>Sets the dropsite to the list entry identified by <i>index</i>. The dropsite is used to indicate the target of a grag-and-drop action. Currently drag-and-drop functionality has not been implemented in Tix yet.</dd> 
<dt><i>pathName </i><b>dropsite clear</b></dt> 
<dd>Remove the dropsite, if any, from the this TList widget. This only removes the surrounding highlights of the dropsite entry and does not affect its selection status.</dd> 
<dt><i>pathName </i><b>entrycget</b> <i>index option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> for the entry indentfied by <i>index</i>. <i>Option</i> may have any of the values accepted by the <b>insert</b> widget command.</dd> 
<dt><i>pathName </i><b>entryconfigure</b><i> index </i>?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the list entry indentfied by <i>index</i>. If no <i>option</i> is specified, returns a list describing all of the available options for <i>index</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>insert</b> widget command. The exact set of options depends on the value of the <b>-itemtype</b> option passed to the the <b>insert</b> widget command when this list entry is created.</dd> 
<dt><i>pathName </i><b>insert</b><i> index </i>?<i>option value ...</i>?</dt> 
<dd>Creates a new list entry at the position indicated by <i>index</i>. The following configuration options can be given to configure the list entry:</dd>
</dl> <dl> 
<dt><b>-itemtype</b><i> type</i></dt> 
<dd>Specifies the type of display item to be display for the new list entry. <i>type</i> must be a valid display item type. Currently the available display item types are <b>image</b>, <b>imagetext</b>, <b>text</b>, and <b>window</b>. If this option is not specified, then by default the type specified by this TList widget's <b>-itemtype</b> option is used.</dd> 
<dt><b>-state</b></dt> 
<dd>Specifies whether this entry can be selected or invoked by the user. Must be either <b>normal</b> or <b>disabled</b>.</dd>
</dl><p>The <b>insert</b> widget command accepts additional configuration options to configure the display item associated with this list entry. The set of additional configuration options depends on the type of the display item given by the <b>-itemtype</b> option. Please see the <b>tixDisplayStyle</b> manual page for a list of the configuration options for each of the display item types.</p><dl> 
<dt><i>pathName </i><b>info </b><i>option</i> <i>arg ...</i></dt> 
<dd>Query information about the TList widget. <i>option</i> can be one of the following:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>info anchor</b> <i>index</i></dt> 
<dd>; Returns the index of the current anchor, if any, of the TList widget. If the anchor is not set, returns the empty string.</dd> 
<dt><i>pathName </i><b>info dragsite</b> <i>index</i></dt> 
<dd>Returns the index of the current dragsite, if any, of the TList widget. If the dragsite is not set, returns the empty string.</dd> 
<dt><i>pathName </i><b>info dropsite</b> <i>index</i></dt> 
<dd>Returns the index of the current dropsite, if any, of the TList widget. If the dropsite is not set, returns the empty string.</dd> 
<dt><i>pathName </i><b>info selection</b></dt> 
<dd>Returns a list of selected elements in the TList widget. If no entries are selectd, returns an empty string.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>nearest </b><i>x y</i></dt> 
<dd>Given an (x,y) coordinate within the TList window, this command returns the index of the TList element nearest to that coordinate.</dd> 
<dt><i>pathName </i><b>see </b><i>index</i></dt> 
<dd>Adjust the view in the TList so that the entry given by <i>index</i> is visible. If the entry is already visible then the command has no effect; if the entry is near one edge of the window then the TList scrolls to bring the element into view at the edge; otherwise the TList widget scrolls to center the entry.</dd> 
<dt><i>pathName </i><b>selection </b><i>option</i> <i>arg ...</i></dt> 
<dd>This command is used to adjust the selection within a TList widget. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>selection clear </b>?<i>from</i>? ?<i>to</i>?</dt> 
<dd>When no extra arguments are given, deselects all of the list entrie(s) in this TList widget. When only <i>from</i> is given, only the list entry identified by <i>from</i> is deselected. When both <i>from</i> and <i>to</i> are given, deselects all of the list entrie(s) between between <i>from</i> and <i>to</i>, inclusive, without affecting the selection state of entries outside that range.</dd> 
<dt><i>pathName </i><b>selection includes </b><i>index</i></dt> 
<dd>Returns 1 if the list entry indicated by <i>index</i> is currently selected; returns 0 otherwise.</dd> 
<dt><i>pathName </i><b>selection set </b><i>from</i> ?<i>to</i>?</dt> 
<dd>Selects all of the list entrie(s) between between <i>from</i> and <i>to</i>, inclusive, without affecting the selection state of entries outside that range. When only <i>from</i> is given, only the list entry identified by <i>from</i> is selected.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>xview </b><i>args</i></dt> 
<dd>This command is used to query and change the horizontal position of the information in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the TList entry is off-screen to the left, the middle 40% is visible in the window, and 40% of the entry is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>xview</b> <i>index</i></dt> 
<dd>Adjusts the view in the window so that the list entry identified by <i>index</i> is aligned to the left edge of the window.</dd> 
<dt><i>pathName </i><b>xview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the TList is off-screen to the left. <i>fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>pathName </i><b>xview scroll </b><i>number what</i></dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> character units (the width of the <b>0</b> character) on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview </b><i>?args</i>?</dt> 
<dd>This command is used to query and change the vertical position of the entries in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the list element at the top of the window, relative to the TList as a whole (0.5 means it is halfway through the TList, for example). The second element gives the position of the list entry just after the last one in the window, relative to the TList as a whole. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>yview</b> <i>index</i></dt> 
<dd>Adjusts the view in the window so that the list entry given by <i>index</i> is displayed at the top of the window.</dd> 
<dt><i>pathName </i><b>yview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that the list entry given by <i>fraction</i> appears at the top of the window. <i>Fraction</i> is a fraction between 0 and 1; 0 indicates the first entry in the TList, 0.33 indicates the entry one-third the way through the TList, and so on.</dd> 
<dt><i>pathName </i><b>yview scroll </b><i>number what</i></dt> 
<dd>This command adjust the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> lines; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then earlier entries become visible; if it is positive then later entries become visible.</dd>
</dl> <h2>BINDINGS</h2>
<dl> 
<dt>[1]</dt> 
<dd>If the <b>-selectmode</b> is &quot;browse&quot;, when the user drags the mouse pointer over the list entries, the entry under the pointer will be highlighted and the <b>-browsecmd</b> procedure will be called with one parameter, the index of the highlighted entry. Only one entry can be highlighted at a time. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[2]</dt> 
<dd>If the <b>-selectmode</b> is &quot;single&quot;, the entries will only be highlighted by mouse &lt;ButtonRelease-1&gt; events. When a new list entry is highlighted, the <b>-browsecmd</b> procedure will be called with one parameter indicating the highlighted list entry. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[3]</dt> 
<dd>If the <b>-selectmode</b> is &quot;multiple&quot;, when the user drags the mouse pointer over the list entries, all the entries under the pointer will be highlighted. However, only a contiguous region of list entries can be selected. When the highlighted area is changed, the <b>-browsecmd</b> procedure will be called with an undefined parameter. It is the responsibility of the <b>-browsecmd</b> procedure to find out the exact highlighted selection in the TList. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[4]</dt> 
<dd>If the <b>-selectmode</b> is &quot;extended&quot;, when the user drags the mouse pointer over the list entries, all the entries under the pointer will be highlighted. The user can also make disjointed selections using &lt;Control-ButtonPress-1&gt;. When the highlighted area is changed, the <b>-browsecmd</b> procedure will be called with an undefined parameter. It is the responsibility of the <b>-browsecmd</b> procedure to find out the exact highlighted selection in the TList. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This example demonstrates how to use an TList to store a list of numbers:</p>
<p>set image [tix getimage folder] set t [tixTList .t -orient vertical] $t insert end -itemtype imagetext -image $image -text one $t insert end -itemtype imagetext -image $image -text two $t insert end -itemtype imagetext -image $image -text three $t insert end -itemtype imagetext -image $image -text four $t insert end -itemtype imagetext -image $image -text five $t insert end -itemtype imagetext -image $image -text six pack $t -expand yes -fill both</p> <h2>KEYWORDS</h2>
<p>Tix(n), Tabular Listbox, Display Items</p>
