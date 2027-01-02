---
title: "tixHList(3)"
name: "tixhlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixhlist/"
description: "tixHList – Create and manipulate Tix Hierarchial List widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixHList - Create and manipulate Tix Hierarchial List widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixHList pathName ?options? -background -borderWidth -cursor -foreground -font -height -highlightColor -highlightThickness -relief -selectBackground -selectForeground -xScrollCommand -yScrollCommand -width</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browsecmd</i>] Specifies a TCL command to be executed when the user browses through the entries in the HList widget. [<b>-columns</b> <i>columns</i>] Specifies the number of columns in this HList widget. This option can only be set during the creation of the HList widget and cannot be changed subsequently. [<b>-command</b> <i>command</i>] Specifies the TCL command to be executed when the user invokes a list entry in the HList widget. Normally the user invokes a list entry by double-clicking it or pressing the Return key. [<b>-drawbranch</b> <i>drawBranch</i>] A Boolean value to specify whether branch line should be drawn to connect list entries to their parents.</p>

<pre>Name:		<b>foreground</b>
Class:		<b>Foreground</b>
Switch:		<b>-foreground</b>
Alias:		<b>-fg</b></pre>
<dl> 
 
<dd><b>[OBSOLETE]</b> Specifies the default foreground color for the list entries. [<b>-gap</b> <i>gap</i>] <b>[OBSOLETE]</b> The default distance between the bitmap/image and the text in list entries. [<b>-header</b> <i>header</i>] A Boolean value specifying whether headers should be displayed for this HList widget (see the <b>header</b> widget command below). [<b>-height</b> <i>height</i>] Specifies the desired height for the window in number of characters. [<b>-indent</b> <i>indent</i>] Specifies the amount of horizontal indentation between a list entry and its children. Must be a valid screen distance value. [<b>-indicator</b> <i>indicator</i>] Specifies whether the indicators should be displayed inside the HList widget. See the <b>indicator</b> widget command below. [<b>-indicatorcmd</b> <i>indicatorCmd</i>] Specifies a TCL command to be executed when the user manipulates the indicator of an HList entry. The <b>-indicatorcmd</b> is triggered when the user press or releases the mouse button over the indicator in an HList entry. By default the TCL command specified by <b>-indicatorcmd</b> is executed with one additional argument, the entryPath of the entry whose indicator has been triggered. Additional information about the event can be obtained by the <b>tixEvent</b> command. [<b>-itemtype</b> <i>itemType</i>] Specifies the default type of display item for this HList widget. When you call the add and addchild widget commands, display items of this type will be created if the <b>-itemtype</b> option is not specified . [<b>-padx</b> <i>padX</i>] <b>[OBSOLETE]</b> The default horizontal padding for list entries. [<b>-padx</b> <i>padY</i>] <b>[OBSOLETE]</b> The default vertical padding for list entries. [<b>-selectbackground</b> <i>selectBackground</i>] Specifies the background color for the selected list entries. [<b>-selectborderwidth</b> <i>selectBorderWidth</i>] Specifies a non-negative value indicating the width of the 3-D border to draw around selected items. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. [<b>-selectforeground</b> <i>selectForeground</i>] Specifies the foreground color for the selected list entries. [<b>-selectmode</b> <i>selectMode</i>] Specifies one of several styles for manipulating the selection. The value of the option may be arbitrary, but the default bindings expect it to be either <b>single</b>, <b>browse</b>, <b>multiple</b>, or <b>extended</b>; the default value is <b>single</b>. [<b>-sizecmd</b> <i>sizeCmd</i>] Specifies a TCL script to be called whenever the HList widget changes its size. This command can be useful to implement &quot;user scroll bars when needed&quot; features. [<b>-separator</b> <i>separator</i>] Specifies the character to used as the separator character when interpreting the path-names of list entries. By default the character &quot;.&quot; is used. [<b>-width</b> <i>width</i>] Specifies the desired width for the window in characters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixHList</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a HList widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the HList widget such as its cursor and relief.</p>
<p>The HList widget can be used to display any data that have a hierarchical structure, for example, file system directory trees. The list entries are indented and connected by branch lines according to their places in the hierarchy.</p>
<p>Each list entry is identified by an <b>entryPath</b>. The entryPath is a sequence of <b>entry names</b> separated by the separator character (specified by the <b>-separator</b> option). An <b>entry name</b> can be any string that does not contain the separator character, or it can be the a string that contains only one separator character.</p>
<p>For example, when &quot;.&quot; is used as the separator character, &quot;one.two.three&quot; is the entryPath for a list entry whose parent is &quot;one.two&quot;, whose parent is &quot;one&quot;, which is a toplevel entry (has no parents).</p>
<p>Another examples: &quot;.two.three&quot; is the entryPath for a list entry whose parent is &quot;.two&quot;, whose parent is &quot;.&quot;, which is a toplevel entry.</p> <h2>DISPLAY ITEMS</h2>
<p>Each list entry in an HList widget is associated with a <b>display</b> <b>item</b>. The display item determines what visual information should be displayed for this list entry. Please see the <b>tixDisplayStyle</b> manual page for a list of all display items.</p>
<p>When a list entry is created by the <b>add</b> or <b>addchild</b> widget commands, the type of its display item is determined by the <b>-itemtype</b> option passed to these commands. If the <b>-itemtype</b> is omitted, then by default the type specified by this HList widget's <b>-itemtype</b> option is used.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>tixHList</b> command creates a new Tcl command whose name is the same as the path name of the HList widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the HList widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for HList widgets:</p><dl> 
<dt><i>pathName </i><b>add</b><i> entryPath </i>?<i>option value ...</i>?</dt> 
<dd>Creates a new list entry with the pathname <i>entryPath</i>. A list entry must be created after its parent is created (unless this entry is a top-level entry, which has no parent). This command returns the entryPath of the newly created list entry. The following configuration options can be given to configure the list entry:</dd>
</dl> <dl> 
<dt><b>-at</b><i> position</i></dt> 
<dd>Insert the new list at the position given by <i>position</i>. <i>position</i> must be a valid integer. the Position <b>0</b> indicates the first position, <b>1</b> indicates the second position, and so on.</dd> 
<dt><b>-after</b><i> afterWhich</i></dt> 
<dd>Insert the new list entry after the entry identified by <i>afterWhich</i>. <i>afterWhich</i> must be a valid list entry and it mush have the same parent as the new list entry</dd> 
<dt><b>-before</b><i> beforeWhich</i></dt> 
<dd>Insert the new list entry before the entry identified by <i>beforeWhich</i>. <i>beforeWhich</i> must be a valid list entry and it mush have the same parent as the new list entry</dd> 
<dt><b>-data</b><i> string</i></dt> 
<dd>Specifies a string to associate with this list entry. This string can be queried by the <b>info</b> widget command. The application programmer can use the <b>-data</b> option to associate the list entry with the data it represents.</dd> 
<dt><b>-itemtype</b><i> type</i></dt> 
<dd>Specifies the type of display item to be display for the new list entry. <b>type</b> must be a valid display item type. Currently the available display item types are <b>imagetext</b>, <b>text</b>, and <b>window</b>. If this option is not specified, then by default the type specified by this HList widget's <b>-itemtype</b> option is used.</dd> 
<dt><b>-state</b></dt> 
<dd>Specifies whether this entry can be selected or invoked by the user. Must be either <b>normal</b> or <b>disabled</b>.</dd>
</dl><p>The <b>add</b> widget command accepts additional configuration options to configure the display item associated with this list entry. The set of additional configuration options depends on the type of the display item given by the <b>-itemtype</b> option. Please see the <b>tixDisplayStyle</b> manual page for a list of the configuration options for each of the display item types.</p><dl> 
<dt><i>pathName </i><b>addchild</b><i> parentPath </i>?<i>option value ... </i>?</dt> 
<dd>Adds a new child entry to the children list of the list entry identified by <i>parentPath</i>. Or, if <i>parentPath</i> is set to be the empty string, then creates a new toplevel entry. The name of the new list entry will be a unique name automatically generated by the HList widget. Usually if <i>parentPath</i> is <b>foo</b>, then the entryPath of the new entry will be <b>foo.1</b>, <b>foo.2</b>, ... etc. This command returns the entryPath of the newly created list entry. <i>option</i> can be any option for the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>anchor set </b><i>entryPath</i></dt> 
<dd>Sets the anchor to the list entry identified by <i>entryPath</i>. The anchor is the end of the selection that is fixed while the user is dragging out a selection with the mouse.</dd> 
<dt><i>pathName </i><b>anchor clear</b></dt> 
<dd>Removes the anchor, if any, from this HList widget. This only removes the surrounding highlights of the anchor entry and does not affect its selection status.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixHList</b> command.</dd> 
<dt><i>pathName </i><b>column width </b><i>col</i> ?<i>-char</i>? ?<i>width</i>?</dt> 
<dd>Querys or sets the width of a the column <i>col</i> in the HList widget. The value of <i>col</i> is zero-based: 0 stands for the first column, 1 stands for the second, and so on. If no further parameters are given, returns the current width of this column (in number of pixels). Additional parameters can be given to set the width of this column:</dd>
</dl>
 <dl> 
<dt><i>pathName </i><b>column width </b><i>col</i> <b>{}</b></dt> 
<dd>An empty string indicates that the width of the column should be just wide enough to display the widest element in this column. In this case, the width of this column may change as a result of the elements in this column changing their sizes.</dd> 
<dt><i>pathName </i><b>column width </b><i>col</i> <i>width</i></dt> 
<dd><i>width</i> must be in a form accepted by <b><a href="/docs/linux/man/3-tk_getpixels/">Tk_GetPixels</a>(3)</b>.</dd> 
<dt><i>pathName </i><b>column width </b><i>col</i> <b>-char</b> <i>nChars</i></dt> 
<dd>The width is set to be the average width occupied by <i>nChars</i> number of characters of the font specified by the <b>-font</b> option of this HList widget.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixHList</b> command.</dd> 
<dt><i>pathName </i><b>delete</b> <i>option</i> ?<i>entryPath</i>?</dt> 
<dd>Delete one or more list entries. <i>option</i> may be one of the following:</dd>
</dl> <dl> 
<dt><b>all</b></dt> 
<dd>Delete all entries in the HList. In this case the <i>entryPath</i> does not need to be specified.</dd> 
<dt><b>entry</b></dt> 
<dd>Delete the entry specified by <i>entryPath</i> and all its offsprings, if any.</dd> 
<dt><b>offsprings</b></dt> 
<dd>Delete all the offsprings, if any, of the entry specified by <i>entryPath</i>. However, <i>entryPath</i> itself is not deleted.</dd> 
<dt><b>siblings</b></dt> 
<dd>Delete all the list entries that share the same parent with the entry specified by <i>entryPath</i>. However, <i>entryPath</i> itself is not deleted.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>dragsite set </b><i>entryPath</i></dt> 
<dd>Sets the dragsite to the list entry identified by <i>entryPath</i>. The dragsite is used to indicate the source of a drag-and-drop action. Currently drag-and-drop functionality has not been implemented in Tix yet.</dd> 
<dt><i>pathName </i><b>dragsite clear</b></dt> 
<dd>Remove the dragsite, if any, from the this HList widget. This only removes the surrounding highlights of the dragsite entry and does not affect its selection status.</dd> 
<dt><i>pathName </i><b>dropsite set </b><i>entryPath</i></dt> 
<dd>Sets the dropsite to the list entry identified by <i>entryPath</i>. The dropsite is used to indicate the target of a grag-and-drop action. Currently drag-and-drop functionality has not been implemented in Tix yet.</dd> 
<dt><i>pathName </i><b>dropsite clear</b></dt> 
<dd>Remove the dropsite, if any, from the this HList widget. This only removes the surrounding highlights of the dropsite entry and does not affect its selection status.</dd> 
<dt><i>pathName </i><b>entrycget</b> <i> entryPath option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> for the entry indentfied by <i>entryPath</i>. <i>Option</i> may have any of the values accepted by the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>entryconfigure</b><i> entryPath </i>?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the list entry indentfied by <i>entryPath</i>. If no <i>option</i> is specified, returns a list describing all of the available options for <i>entryPath</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list.) If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>add</b> or <b>addchild</b> widget command. The exact set of options depends on the value of the <b>-itemtype</b> option passed to the the <b>add</b> or <b>addchild</b> widget command when this list entry is created.</dd> 
<dt><i>pathName </i><b>header </b><i>option</i> <i>col</i> ?<i>args ...</i>?</dt> 
<dd>Manipulates the header items of this HList widget. If the <b>-header</b> option of this HList widget is set to true, then a header item is displayed at the top of each column. The <i>col</i> argument for this command must be a valid integer. 0 indicates the first column, 1 the second column, ... and so on. This command supports the following options:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>header cget</b> <i>col</i> <i>option</i></dt> 
<dd>If the <i>col</i>-th column has a header display item, returns the value of the specified <i>option</i> of the header item. If the header doesn't exist, returns an error.</dd> 
<dt><i>pathName </i><b>header configure</b> <i>col</i> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the header display item of the <i>col</i>-th column. The header item must exist, or an error will result. If no <i>option</i> is specified, returns a list describing all of the available options for the header display item (see <b><a href="/docs/linux/man/3-tk_configureinfo/">Tk_ConfigureInfo</a>(3)</b> for information on the format of this list.) If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>header create</b> widget command. The exact set of options depends on the value of the <b>-itemtype</b> option passed to the the <b>header</b> <b>create</b> widget command when this display item was created.</dd> 
<dt><i>pathName </i><b>header create</b> <i>col</i> ?<i>-itemtype type</i>? ?<i>option value ...</i>?</dt> 
<dd>Creates a new display item as the header for the <i>col</i>-th column. If an header display item already exists for this column, it will be replaced by the new item. An optional parameter <i>-itemtype</i> can be used to specify what type of display item should be created. If the <i>-itemtype</i> is not given, then by default the type specified by this HList widget's <b>-itemtype</b> option is used. Additional parameters, in <i>option-value</i> pairs, can be passed to configure the appearance of the display item. Each <i>option-value</i> pair must be a valid option for this type of display item or one of the following:</dd>
</dl> <dl> 
<dt><b>-borderwidth</b></dt> 
<dd>Specifies the border width of this header item.</dd> 
<dt><b>-headerbackground</b></dt> 
<dd>Specifies the background color of this header item.</dd> 
<dt><b>-relief</b></dt> 
<dd>Specifies the relief type of the border of this header item.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>header delete </b><i>col</i></dt> 
<dd>Deletes the header display item for the <i>col</i>-th column.</dd> 
<dt><i>pathName </i><b>header exists </b><i>col</i></dt> 
<dd>Return true if an header display item exists for the <i>col</i>-th column; return false otherwise.</dd> 
<dt><i>pathName </i><b>header size </b><i>entryPath</i></dt> 
<dd>If an header display item exists for the <i>col</i>-th column , returns its size in a two element list of the form {<i>width height</i>}; returns an error if the header display item does not exist.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>hide </b><i>option ?entryPath?</i></dt> 
<dd>Makes some of entries invisible invisible without deleting them. <i>Option</i> can be one of the following:</dd>
</dl> <dl> 
<dt><b>entry</b></dt> 
<dd>Hides the list entry identified by <i>entryPath</i>.</dd>
</dl>
<p>Currently only the <b>entry</b> option is supported. Other options will be added in the next release.</p> <dl> 
<dt><i>pathName </i><b>indicator </b><i>option</i> entryPath ?<i>args ...</i>?</dt> 
<dd>Manipulates the indicator on the list entries. An indicator is usually a small display item (such as an image) that is displayed to the left to an entry to indicate the status of the entry. For example, it may be used to indicator whether a directory is opened or closed. <i>option</i> can be one of the following:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>indicator cget</b> <i>entryPath</i> <i>option</i></dt> 
<dd>If the list entry given by <i>entryPath</i> has an indicator, returns the value of the specified <i>option</i> of the indicator. If the indicator doesn't exist, returns an error.</dd> 
<dt><i>pathName </i><b>indicator configure</b> <i>entryPath</i> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the indicator display item of the entry specified by <i>entryPath</i>. The indicator item must exist, or an error will result. If no <i>option</i> is specified, returns a list describing all of the available options for the indicator display item (see <b><a href="/docs/linux/man/3-tk_configureinfo/">Tk_ConfigureInfo</a>(3)</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>indicator create</b> widget command. The exact set of options depends on the value of the <b>-itemtype</b> option passed to the the <b>indicator create</b> widget command when this display item was created.</dd> 
<dt><i>pathName </i><b>indicator create</b> <i>entryPath</i> ?<i>-itemtype type</i>? ?<i>option value ...</i>?</dt> 
<dd>Creates a new display item as the indicator for the entry specified by <i>entryPath</i>. If an indicator display item already exists for this entry, it will be replaced by the new item. An optional parameter <i>-itemtype</i> can be used to specify what type of display item should be created. If the <i>-itemtype</i> is not given, then by default the type specified by this HList widget's <b>-itemtype</b> option is used. Additional parameters, in <i>option-value</i> pairs, can be passed to configure the appearance of the display item. Each <i>option-value</i> pair must be a valid option for this type of display item.</dd> 
<dt><i>pathName </i><b>indicator delete </b><i>entryPath</i></dt> 
<dd>Deletes the indicator display item for the entry given by <i>entryPath</i>.</dd> 
<dt><i>pathName </i><b>indicator exists </b><i>entryPath</i></dt> 
<dd>Return true if an indicator display item exists for the entry given by <i>entryPath</i>; return false otherwise.</dd> 
<dt><i>pathName </i><b>indicator size </b><i>entryPath</i></dt> 
<dd>If an indicator display item exists for the entry given by <i>entryPath</i>, returns its size in a two element list of the form {<i>width height</i>}; returns an error if the indicator display item does not exist.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>info </b><i>option</i> <i>arg ...</i></dt> 
<dd>Query information about the HList widget. <i>option</i> can be one of the following:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>info anchor</b></dt> 
<dd>Returns the entryPath of the current anchor, if any, of the HList widget. If the anchor is not set, returns the empty string.</dd> 
<dt><i>pathName </i><b>info bbox</b> <i>entryPath</i></dt> 
<dd>Returns a list of four numbers describing the visible bounding box of the entry given <i>entryPath</i>. The first two elements of the list give the x and y coordinates of the upper-left corner of the screen area covered by the entry (specified in pixels relative to the widget) and the last two elements give the lower-right corner of the area, in pixels. If no part of the entry given by index is visible on the screen then the result is an empty string; if the entry is partially visible, the result gives the only the visible area of the entry.</dd> 
<dt><i>pathName </i><b>info children</b> ?<i>entryPath</i>?</dt> 
<dd>If <i>entrpyPath</i> is given, returns a list of the entryPath's of its children entries. Otherwise returns a list of the toplevel entryPath's.</dd> 
<dt><i>pathName </i><b>info data</b> ?<i>entryPath</i>?</dt> 
<dd>Returns the data associated with <i>entryPath</i>.</dd> 
<dt><i>pathName </i><b>info dragsite</b></dt> 
<dd>Returns the entryPath of the current dragsite, if any, of the HList widget. If the dragsite is not set, returns the empty string.</dd> 
<dt><i>pathName </i><b>info dropsite</b></dt> 
<dd>Returns the entryPath of the current dropsite, if any, of the HList widget. If the dropsite is not set, returns the empty string.</dd> 
<dt><i>pathName </i><b>info exists</b> <i>entryPath</i></dt> 
<dd>Returns a boolean value indicating whether the list entry <i>entrpyPath</i> exists.</dd> 
<dt><i>pathName </i><b>info hidden</b> <i>entryPath</i></dt> 
<dd>Returns a boolean value indicating whether the list entry <b>entrpyPath</b> is hidden or not.</dd> 
<dt><i>pathName </i><b>info next</b> <i>entryPath</i></dt> 
<dd>Returns the entryPath of the list entry, if any, immediately below this list entry. If this entry is already at the bottom of the HList widget, returns an empty string.</dd> 
<dt><i>pathName </i><b>info parent</b> <i>entryPath</i></dt> 
<dd>Returns the name of the parent of the list entry identified by <i>entrpyPath</i>. If <i>entrpyPath</i> is a toplevel list entry, returns the empty string.</dd> 
<dt><i>pathName </i><b>info prev</b> <i>entryPath</i></dt> 
<dd>Returns the entryPath of the list entry, if any, immediately above this list entry. If this entry is already at the top of the HList widget, returns an empty string.</dd> 
<dt><i>pathName </i><b>info selection</b></dt> 
<dd>Returns a list of selected entries in the HList widget. If no entries are selectd, returns an empty string.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>item </b><i>option</i> ?<i>args ...</i>?</dt> 
<dd>Creates and configures the display items at individual columns the entries. The form of additional of arguments depends on the choice of <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>item cget </b><i>entryPath col option</i></dt> 
<dd>Returns the current value of the configure <i>option</i> of the display item at the column designated by <i>col</i> of the entry specified by <i>entryPath</i>.</dd> 
<dt><i>pathName </i><b>item configure </b><i>entryPath col</i> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the display item at the column designated by <i>col</i> of the entry specified by <i>entryPath</i>. If no <i>option</i> is specified, returns a list describing all of the available options for <i>entryPath</i> (see <b><a href="/docs/linux/man/3-tk_configureinfo/">Tk_ConfigureInfo</a>(3)</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>item</b> <b>create</b> widget command. The exact set of options depends on the value of the <b>-itemtype</b> option passed to the the <b>item</b> <b>create</b> widget command when this display item was created.</dd> 
<dt><i>pathName </i><b>item create </b><i>entryPath col</i> ?<i>-itemtype type</i>? ?<i>option value ...</i>?</dt> 
<dd>Creates a new display item at the column designated by <i>col</i> of the entry specified by <i>entryPath</i>. An optional parameter <i>-itemtype</i> can be used to specify what type of display items should be created. If the <i>-itemtype</i> is not specified, then by default the type specified by this HList widget's <b>-itemtype</b> option is used. Additional parameters, in <i>option-value</i> pairs, can be passed to configure the appearance of the display item. Each <i>option- value</i> pair must be a valid option for this type of display item.</dd> 
<dt><i>pathName </i><b>item delete </b><i>entryPath col</i></dt> 
<dd>Deletes the display item at the column designated by <i>col</i> of the entry specified by <i>entryPath</i>.</dd> 
<dt><i>pathName </i><b>item exists </b><i>entryPath col</i></dt> 
<dd>Returns true if there is a display item at the column designated by <i>col</i> of the entry specified by <i>entryPath</i>; returns false otherwise.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>nearest </b><i>y</i></dt> 
<dd>Given a y-coordinate within the HList window, this command returns the entryPath of the (visible) HList element nearest to that y-coordinate.</dd> 
<dt><i>pathName </i><b>see </b><i>entryPath</i></dt> 
<dd>Adjust the view in the HList so that the entry given by <i>entryPath</i> is visible. If the entry is already visible then the command has no effect; if the entry is near one edge of the window then the HList scrolls to bring the element into view at the edge; otherwise the HList widget scrolls to center the entry.</dd> 
<dt><i>pathName </i><b>selection </b><i>option</i> <i>arg ...</i></dt> 
<dd>This command is used to adjust the selection within a HList widget. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>selection clear </b>?<i>from</i>? ?<i>to</i>?</dt> 
<dd>When no extra arguments are given, deselects all of the list entrie(s) in this HList widget. When only <i>from</i> is given, only the list entry identified by <i>from</i> is deselected. When both <i>from</i> and <i>to</i> are given, deselects all of the list entrie(s) between between <i>from</i> and <i>to</i>, inclusive, without affecting the selection state of entries outside that range.</dd> 
<dt><i>pathName </i><b>selection get</b></dt> 
<dd>This is an alias for the <b>info selection</b> widget command. ,</dd> 
<dt><i>pathName </i><b>selection includes </b><i>entryPath</i></dt> 
<dd>Returns 1 if the list entry indicated by <i>entryPath</i> is currently selected; returns 0 otherwise.</dd> 
<dt><i>pathName </i><b>selection set </b><i>from</i> ?<i>to</i>?</dt> 
<dd>Selects all of the list entrie(s) between between <i>from</i> and <i>to</i>, inclusive, without affecting the selection state of entries outside that range. When only <i>from</i> is given, only the list entry identified by <i>from</i> is selected.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>show </b><i>option ?entryPath?</i></dt> 
<dd>Show the entries that are hidden by the <b>hide</b> command, <i>option</i> can be one of the following:</dd>
</dl> <dl> 
<dt><b>entry</b></dt> 
<dd>Shows the list entry identified by <i>entryPath</i>.</dd>
</dl>
<p>Currently only the <b>entry</b> option is supported. Other options will be added in future releases.</p> <dl> 
<dt><i>pathName </i><b>xview </b><i>args</i></dt> 
<dd>This command is used to query and change the horizontal position of the information in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the HList entry is off-screen to the left, the middle 40% is visible in the window, and 40% of the entry is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>xview</b> <i>entryPath</i></dt> 
<dd>Adjusts the view in the window so that the list entry identified by <i>entryPath</i> is aligned to the left edge of the window.</dd> 
<dt><i>pathName </i><b>xview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the HList is off-screen to the left. <i>fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>pathName </i><b>xview scroll </b><i>number what</i></dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> character units (the width of the <b>0</b> character) on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview </b><i>?args</i>?</dt> 
<dd>This command is used to query and change the vertical position of the entries in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the list element at the top of the window, relative to the HList as a whole (0.5 means it is halfway through the HList, for example). The second element gives the position of the list entry just after the last one in the window, relative to the HList as a whole. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>yview</b> <i>entryPath</i></dt> 
<dd>Adjusts the view in the window so that the list entry given by <i>entryPath</i> is displayed at the top of the window.</dd> 
<dt><i>pathName </i><b>yview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that the list entry given by <i>fraction</i> appears at the top of the window. <i>Fraction</i> is a fraction between 0 and 1; 0 indicates the first entry in the HList, 0.33 indicates the entry one-third the way through the HList, and so on.</dd> 
<dt><i>pathName </i><b>yview scroll </b><i>number what</i></dt> 
<dd>This command adjust the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> lines; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then earlier entries become visible; if it is positive then later entries become visible.</dd>
</dl> <h2>BINDINGS</h2>
<dl> 
<dt>[1]</dt> 
<dd>If the <b>-selectmode</b> is &quot;browse&quot;, when the user drags the mouse pointer over the list entries, the entry under the pointer will be highlighted and the <b>-browsecmd</b> procedure will be called with one parameter, the entryPath of the highlighted entry. Only one entry can be highlighted at a time. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[2]</dt> 
<dd>If the <b>-selectmode</b> is &quot;single&quot;, the entries will only be highlighted by mouse &lt;ButtonRelease-1&gt; events. When a new list entry is highlighted, the <b>-browsecmd</b> procedure will be called with one parameter indicating the highlighted list entry. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[3]</dt> 
<dd>If the <b>-selectmode</b> is &quot;multiple&quot;, when the user drags the mouse pointer over the list entries, all the entries under the pointer will be highlighted. However, only a contiguous region of list entries can be selected. When the highlighted area is changed, the <b>-browsecmd</b> procedure will be called with an undefined parameter. It is the responsibility of the <b>-browsecmd</b> procedure to find out the exact highlighted selection in the HList. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[4]</dt> 
<dd>If the <b>-selectmode</b> is &quot;extended&quot;, when the user drags the mouse pointer over the list entries, all the entries under the pointer will be highlighted. The user can also make disjointed selections using &lt;Control-ButtonPress-1&gt;. When the highlighted area is changed, the <b>-browsecmd</b> procedure will be called with an undefined parameter. It is the responsibility of the <b>-browsecmd</b> procedure to find out the exact highlighted selection in the HList. The <b>-command</b> procedure will be called when the user double-clicks on a list entry.</dd> 
<dt>[5]</dt> 
<dd><b>Arrow key bindings:</b> &lt;Up&gt; arrow key moves the anchor point to the item right on top of the current anchor item. &lt;Down&gt; arrow key moves the anchor point to the item right below the current anchor item. &lt;Left&gt; arrow key moves the anchor to the parent item of the current anchor item. &lt;Right&gt; moves the anchor to the first child of the current anchor item. If the current anchor item does not have any children, moves the anchor to the item right below the current anchor item.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This example demonstrates how to use an HList to store a file directory structure and respond to the user's browse events:</p>
<p> <br/> tixHList .h -separator &quot;/&quot; -browsecmd browse -selectmode single \ <br/> -itemtype text <br/> .h add / -text / <br/> .h add /home -text /home <br/> .h add /home/ioi -text /home/ioi <br/> .h add /home/foo -text /home/foo <br/> .h add /usr -text /usr <br/> .h add /usr/lib -text /usr/lib <br/> pack .h</p>
<p> <br/> proc browse {file} { <br/> puts &quot;$file browsed&quot; <br/> }</p> <h2>BUGS</h2>
<p>The fact that the display item at column 0 is implicitly associated with the whole entry is probably a design bug. This was done for backward compatibility purposes. The result is that there is a large overlap between the <b>item</b> command and the <b>add</b>, <b>addchild</b>, <b>entrycget</b> and <b>entryconfigure</b> commands. Whenever multiple columns exist, the programmer should use ONLY the <b>item</b> command to create and configure the display items in each column; the <b>add</b>, <b>addchild</b>, <b>entrycget</b> and <b>entryconfigure</b> should be used ONLY to create and configure entries.</p> <h2>KEYWORDS</h2>
<p>Tix(n), Hierarchical Listbox</p>
