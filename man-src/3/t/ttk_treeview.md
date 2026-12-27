---
title: "ttk_treeview(3)"
name: "ttk_treeview"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_treeview/"
description: "ttk::treeview – hierarchical multicolumn data display widget"
---

<p>ttk::treeview – hierarchical multicolumn data display widget</p> <h2>SYNOPSIS</h2>
<p>ttk::treeview pathname ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>ttk::treeview</b> widget displays a hierarchical collection of items. Each item has a textual label, an optional image, and an optional list of data values. The data values are displayed in successive columns after the tree label.</p>
<p>The order in which data values are displayed may be controlled by setting the <b>-displaycolumns</b> widget option. The tree widget can also display column headings. Columns may be accessed by number or by symbolic names listed in the <b>-columns</b> widget option; see <b>COLUMN IDENTIFIERS</b>.</p>
<p>Each item is identified by a unique name. The widget will generate item IDs if they are not supplied by the caller. There is a distinguished root item, named <b>{}</b>. The root item itself is not displayed; its children appear at the top level of the hierarchy.</p>
<p>Each item also has a list of <i>tags</i>, which can be used to associate event bindings with individual items and control the appearance of the item.</p>
<p>Treeview widgets support horizontal and vertical scrolling with the standard <b>-</b>[<b>xy</b>]<b>scrollcommand</b> options and [<b>xy</b>]<b>view</b> widget commands.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-takefocus</b>
<b>-style	-xscrollcommand	-yscrollcommand</b>
<b>-padding</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-columns</b>
Database Name:	<b>columns</b>
Database Class:	<b>Columns</b></pre>
<dl> 
 
<dd>A list of column identifiers, specifying the number of columns and their names.</dd>
</dl>

<pre>Command-Line Name:	<b>-displaycolumns</b>
Database Name:	<b>displayColumns</b>
Database Class:	<b>DisplayColumns</b></pre>
<dl> 
 
<dd>A list of column identifiers (either symbolic names or integer indices) specifying which data columns are displayed and the order in which they appear, or the string <b>#all</b>. If set to <b>#all</b> (the default), all columns are shown in the order given.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies the number of rows which should be visible. Note: the requested width is determined from the sum of the column widths.</dd>
</dl>

<pre>Command-Line Name:	<b>-selectmode</b>
Database Name:	<b>selectMode</b>
Database Class:	<b>SelectMode</b></pre>
<dl> 
 
<dd>Controls how the built-in class bindings manage the selection. One of <b>extended</b>, <b>browse</b>, or <b>none</b>.</dd>
</dl> <p>If set to <b>extended</b> (the default), multiple items may be selected. If <b>browse</b>, only a single item will be selected at a time. If <b>none</b>, the selection will not be changed.</p>
<p>Note that application code and tag bindings can set the selection however they wish, regardless of the value of <b>-selectmode</b>.</p> 
<pre>Command-Line Name:	<b>-show</b>
Database Name:	<b>show</b>
Database Class:	<b>Show</b></pre>
<dl> 
 
<dd>A list containing zero or more of the following values, specifying which elements of the tree to display.</dd>
</dl> <dl> 
<dt><b>tree</b></dt> 
<dd>Display tree labels in column #0.</dd> 
<dt><b>headings</b></dt> 
<dd>Display the heading row.</dd>
</dl>
<p>The default is <b>tree headings</b>, i.e., show all elements.</p>
<p><b>NOTE:</b> Column #0 always refers to the tree column, even if <b>-show tree</b> is not specified.</p> <h2>WIDGET COMMAND</h2>
<dl> 
<dt><i>pathname </i><b>bbox </b><i>item</i> ?<i>column</i>?</dt> 
<dd>Returns the bounding box (relative to the treeview widget's window) of the specified <i>item</i> in the form <i>x y width height</i>. If <i>column</i> is specified, returns the bounding box of that cell. If the <i>item</i> is not visible (i.e., if it is a descendant of a closed item or is scrolled offscreen), returns the empty list. If the element is partially visible, the result gives the full area of the element, including any parts that are not visible.</dd> 
<dt><i>pathname </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the specified <i>option</i>; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>children </b><i>item</i> ?<i>newchildren</i>?</dt> 
<dd>If <i>newchildren</i> is not specified, returns the list of children belonging to <i>item</i>.</dd>
</dl> <p>If <i>newchildren</i> is specified, replaces <i>item</i>'s child list with <i>newchildren</i>. Items in the old child list not present in the new child list are detached from the tree. None of the items in <i>newchildren</i> may be an ancestor of <i>item</i>.</p> <dl> 
<dt><i>pathname </i><b>column </b><i>column</i> ?<i>-option </i>?<i>value -option value...</i>?</dt> 
<dd>Query or modify the options for the specified <i>column</i>. If no <i>-option</i> is specified, returns a dictionary of option/value pairs. If a single <i>-option</i> is specified, returns the value of that option. Otherwise, the options are updated with the specified values. The following options may be set on each column:</dd>
</dl> <dl> 
<dt><b>-id </b><i>name</i></dt> 
<dd>The column name. This is a read-only option. For example, [<i>$pathname </i><b>column #</b><i>n </i><b>-id</b>] returns the data column associated with display column #<i>n</i>.</dd> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd>Specifies how the text in this column should be aligned with respect to the cell. <i>Anchor</i> is one of <b>n</b>, <b>ne</b>, <b>e</b>, <b>se</b>, <b>s</b>, <b>sw</b>, <b>w</b>, <b>nw</b>, or <b>center</b>.</dd> 
<dt><b>-minwidth </b><i>minwidth</i></dt> 
<dd>The minimum width of the column in pixels. The treeview widget will not make the column any smaller than <b>-minwidth</b> when the widget is resized or the user drags a column separator. Default is 20 pixels.</dd> 
<dt><b>-stretch </b><i>boolean</i></dt> 
<dd>Specifies whether or not the column width should be adjusted when the widget is resized or the user drags a column separator. <i>Boolean</i> may have any of the forms accepted by <b>Tcl_GetBoolean</b>. By default columns are stretchable.</dd> 
<dt><b>-width </b><i>width</i></dt> 
<dd>The width of the column in pixels. Default is 200 pixels. The specified column width may be changed by Tk in order to honor <b>-stretch</b> and/or <b>-minwidth</b>, or when the widget is resized or the user drags a column separator.</dd>
</dl>
<p>Use <i>pathname column #0</i> to configure the tree column.</p> <dl> 
<dt><i>pathname </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Modify or query widget options; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>delete </b><i>itemList</i></dt> 
<dd>Deletes each of the items in <i>itemList</i> and all of their descendants. The root item may not be deleted. See also: <b>detach</b>.</dd> 
<dt><i>pathname </i><b>detach </b><i>itemList</i></dt> 
<dd>Unlinks all of the specified items in <i>itemList</i> from the tree. The items and all of their descendants are still present and may be reinserted at another point in the tree with the <b>move</b> operation, but will not be displayed until that is done. The root item may not be detached. See also: <b>delete</b>.</dd> 
<dt><i>pathname </i><b>exists </b><i>item</i></dt> 
<dd>Returns 1 if the specified <i>item</i> is present in the tree, 0 otherwise.</dd> 
<dt><i>pathname </i><b>focus </b>?<i>item</i>?</dt> 
<dd>If <i>item</i> is specified, sets the focus item to <i>item</i>. Otherwise, returns the current focus item, or <b>{}</b> if there is none.</dd> 
<dt><i>pathname </i><b>heading </b><i>column</i> ?<i>-option </i>?<i>value -option value...</i>?</dt> 
<dd>Query or modify the heading options for the specified <i>column</i>. Valid options are:</dd>
</dl> <dl> 
<dt><b>-text </b><i>text</i></dt> 
<dd>The text to display in the column heading.</dd> 
<dt><b>-image </b><i>imageName</i></dt> 
<dd>Specifies an image to display to the right of the column heading.</dd> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd>Specifies how the heading text should be aligned. One of the standard Tk anchor values.</dd> 
<dt><b>-command </b><i>script</i></dt> 
<dd>A script to evaluate when the heading label is pressed.</dd>
</dl>
<p>Use <i>pathname heading #0</i> to configure the tree column heading.</p> <dl> 
<dt><i>pathname </i><b>identify </b><i>component x y</i></dt> 
<dd>Returns a description of the specified <i>component</i> under the point given by <i>x</i> and <i>y</i>, or the empty string if no such <i>component</i> is present at that position. The values <i>x</i> and <i>y</i> may have any of the forms acceptable to <b>Tk_GetPixels</b>. The following subcommands are supported:</dd>
</dl> <dl> 
<dt><i>pathname </i><b>identify region </b><i>x y</i></dt> 

</dl>
<p>Returns one of:</p><dl> 
<dt>heading</dt> 
<dd>Tree heading area; use [<b>pathname identify column </b><i>x y</i>] to determine the heading number.</dd> 
<dt>separator</dt> 
<dd>Space between two column headings; [<b>pathname identify column </b><i>x y</i>] will return the display column identifier of the heading to left of the separator.</dd> 
<dt>tree</dt> 
<dd>The tree area.</dd> 
<dt>cell</dt> 
<dd>A data cell.</dd>
</dl>
<p><i>pathname </i><b>identify item </b><i>x y</i> Returns the item ID of the item at position <i>y</i>.</p><dl> 
<dt><i>pathname </i><b>identify column </b><i>x y</i></dt> 
<dd>Returns the display column identifier of the cell at position <i>x</i>. The tree column has ID <b>#0</b>.</dd> 
<dt><i>pathname </i><b>identify element </b><i>x y</i></dt> 
<dd>The element at position <i>x,y</i>.</dd> 
<dt><i>pathname </i><b>identify row </b><i>x y</i></dt> 
<dd>Obsolescent synonym for <i>pathname </i><b>identify item</b>.</dd>
</dl>
<p>See <b>COLUMN IDENTIFIERS</b> for a discussion of display columns and data columns.</p> <dl> 
<dt><i>pathname </i><b>index </b><i>item</i></dt> 
<dd>Returns the integer index of <i>item</i> within its parent's list of children.</dd> 
<dt><i>pathname </i><b>insert </b><i>parent index</i> ?<b>-id </b><i>id</i>? <i>options...</i></dt> 
<dd>Creates a new item. <i>parent</i> is the item ID of the parent item, or the empty string <b>{}</b> to create a new top-level item. <i>index</i> is an integer, or the value <b>end</b>, specifying where in the list of <i>parent</i>'s children to insert the new item. If <i>index</i> is less than or equal to zero, the new node is inserted at the beginning; if <i>index</i> is greater than or equal to the current number of children, it is inserted at the end. If <b>-id</b> is specified, it is used as the item identifier; <i>id</i> must not already exist in the tree. Otherwise, a new unique identifier is generated.</dd>
</dl> <p><i>pathname </i><b>insert</b> returns the item identifier of the newly created item. See <b>ITEM OPTIONS</b> for the list of available options.</p> <dl> 
<dt><i>pathname </i><b>instate </b><i>statespec</i> ?<i>script</i>?</dt> 
<dd>Test the widget state; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>item </b><i>item</i> ?<i>-option </i>?<i>value -option value...</i>?</dt> 
<dd>Query or modify the options for the specified <i>item</i>. If no <i>-option</i> is specified, returns a dictionary of option/value pairs. If a single <i>-option</i> is specified, returns the value of that option. Otherwise, the item's options are updated with the specified values. See <b>ITEM OPTIONS</b> for the list of available options.</dd> 
<dt><i>pathname </i><b>move </b><i>item parent index</i></dt> 
<dd>Moves <i>item</i> to position <i>index</i> in <i>parent</i>'s list of children. It is illegal to move an item under one of its descendants.</dd>
</dl> <p>If <i>index</i> is less than or equal to zero, <i>item</i> is moved to the beginning; if greater than or equal to the number of children, it is moved to the end.</p> <dl> 
<dt><i>pathname </i><b>next </b><i>item</i></dt> 
<dd>Returns the identifier of <i>item</i>'s next sibling, or <b>{}</b> if <i>item</i> is the last child of its parent.</dd> 
<dt><i>pathname </i><b>parent </b><i>item</i></dt> 
<dd>Returns the ID of the parent of <i>item</i>, or <b>{}</b> if <i>item</i> is at the top level of the hierarchy.</dd> 
<dt><i>pathname </i><b>prev </b><i>item</i></dt> 
<dd>Returns the identifier of <i>item</i>'s previous sibling, or <b>{}</b> if <i>item</i> is the first child of its parent.</dd> 
<dt><i>pathname </i><b>see </b><i>item</i></dt> 
<dd>Ensure that <i>item</i> is visible: sets all of <i>item</i>'s ancestors to <b>-open true</b>, and scrolls the widget if necessary so that <i>item</i> is within the visible portion of the tree.</dd> 
<dt><i>pathname </i><b>selection</b> ?<i>selop itemList</i>?</dt> 
<dd>If <i>selop</i> is not specified, returns the list of selected items. Otherwise, <i>selop</i> is one of the following:</dd>
</dl> <dl> 
<dt><i>pathname </i><b>selection set </b><i>itemList</i></dt> 
<dd><i>itemList</i> becomes the new selection.</dd> 
<dt><i>pathname </i><b>selection add </b><i>itemList</i></dt> 
<dd>Add <i>itemList</i> to the selection</dd> 
<dt><i>pathname </i><b>selection remove </b><i>itemList</i></dt> 
<dd>Remove <i>itemList</i> from the selection</dd> 
<dt><i>pathname </i><b>selection toggle </b><i>itemList</i></dt> 
<dd>Toggle the selection state of each item in <i>itemList</i>.</dd>
</dl> <dl> 
<dt><i>pathname </i><b>set </b><i>item</i> ?<i>column</i>? ?<i>value</i>?</dt> 
<dd>With one argument, returns a dictionary of column/value pairs for the specified <i>item</i>. With two arguments, returns the current value of the specified <i>column</i>. With three arguments, sets the value of column <i>column</i> in item <i>item</i> to the specified <i>value</i>. See also <b>COLUMN IDENTIFIERS</b>.</dd> 
<dt><i>pathname </i><b>state</b> ?<i>stateSpec</i>?</dt> 
<dd>Modify or query the widget state; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>tag </b><i>args...</i></dt> 

</dl> <dl> 
<dt><i>pathName </i><b>tag bind </b><i>tagName </i>?<i>sequence</i>? ?<i>script</i>?</dt> 
<dd>Add a Tk binding script for the event sequence <i>sequence</i> to the tag <i>tagName</i>. When an X event is delivered to an item, binding scripts for each of the item's <b>-tags</b> are evaluated in order as per <i>bindtags(3tk)</i>.</dd>
</dl> <p><b>&lt;KeyPress&gt;</b>, <b>&lt;KeyRelease&gt;</b>, and virtual events are sent to the focus item. <b>&lt;ButtonPress&gt;</b>, <b>&lt;ButtonRelease&gt;</b>, and <b>&lt;Motion&gt;</b> events are sent to the item under the mouse pointer. No other event types are supported.</p>
<p>The binding <i>script</i> undergoes <b>%</b>-substitutions before evaluation; see <b>bind(3tk)</b> for details.</p> <dl> 
<dt><i>pathName </i><b>tag configure </b><i>tagName</i> ?<i>option</i>? ?<i>value option value...</i>?</dt> 
<dd>Query or modify the options for the specified <i>tagName</i>. If one or more <i>option/value</i> pairs are specified, sets the value of those options for the specified tag. If a single <i>option</i> is specified, returns the value of that option (or the empty string if the option has not been specified for <i>tagName</i>). With no additional arguments, returns a dictionary of the option settings for <i>tagName</i>. See <b>TAG OPTIONS</b> for the list of available options.</dd> 
<dt><i>pathName </i><b>tag has </b><i>tagName</i> ?<i>item</i>?</dt> 
<dd>If <i>item</i> is specified, returns 1 or 0 depending on whether the specified item has the named tag. Otherwise, returns a list of all items which have the specified tag.</dd> 
<dt><i>pathName </i><b>tag names</b></dt> 
<dd>Returns a list of all tags used by the widget.</dd> 
<dt><i>pathName </i><b>tag add </b><i>tag items</i></dt> 
<dd>Adds the specified <i>tag</i> to each of the listed <i>items</i>. If <i>tag</i> is already present for a particular item, then the <b>-tags</b> for that item are unchanged.</dd> 
<dt><i>pathName </i><b>tag remove </b><i>tag</i> ?<i>items</i>?</dt> 
<dd>Removes the specified <i>tag</i> from each of the listed <i>items</i>. If <i>items</i> is omitted, removes <i>tag</i> from each item in the tree. If <i>tag</i> is not present for a particular item, then the <b>-tags</b> for that item are unchanged.</dd>
</dl> <p>The treeview widget also supports the following generic <b>ttk::widget</b> widget subcommands (see <i>ttk::widget(3tk)</i> for details):</p> <pre><b>xview</b>	<b>yview</b></pre>  <h2>ITEM OPTIONS</h2>
<p>The following item options may be specified for items in the <b>insert</b> and <b>item</b> widget commands.</p>

<pre>Command-Line Name:	<b>-text</b>
Database Name:	<b>text</b>
Database Class:	<b>Text</b></pre>
<dl> 
 
<dd>The textual label to display for the item.</dd>
</dl>

<pre>Command-Line Name:	<b>-image</b>
Database Name:	<b>image</b>
Database Class:	<b>Image</b></pre>
<dl> 
 
<dd>A Tk image, displayed to the left of the label.</dd>
</dl>

<pre>Command-Line Name:	<b>-values</b>
Database Name:	<b>values</b>
Database Class:	<b>Values</b></pre>
<dl> 
 
<dd>The list of values associated with the item.</dd>
</dl> <p>Each item should have the same number of values as the <b>-columns</b> widget option. If there are fewer values than columns, the remaining values are assumed empty. If there are more values than columns, the extra values are ignored.</p> 
<pre>Command-Line Name:	<b>-open</b>
Database Name:	<b>open</b>
Database Class:	<b>Open</b></pre>
<dl> 
 
<dd>A boolean value indicating whether the item's children should be displayed (<b>-open true</b>) or hidden (<b>-open false</b>).</dd>
</dl>

<pre>Command-Line Name:	<b>-tags</b>
Database Name:	<b>tags</b>
Database Class:	<b>Tags</b></pre>
<dl> 
 
<dd>A list of tags associated with this item.</dd>
</dl> <h2>TAG OPTIONS</h2>
<p>The following options may be specified on tags:</p>
<dl> 
<dt><b>-foreground</b></dt> 
<dd>Specifies the text foreground color.</dd> 
<dt><b>-background</b></dt> 
<dd>Specifies the cell or item background color.</dd> 
<dt><b>-font</b></dt> 
<dd>Specifies the font to use when drawing text.</dd> 
<dt><b>-image</b></dt> 
<dd>Specifies the item image, in case the item's <b>-image</b> option is empty.</dd>
</dl>
<p>Tag priority is decided by the creation order: tags created first receive higher priority.</p> <h2>COLUMN IDENTIFIERS</h2>
<p>Column identifiers take any of the following forms:</p>
<ul> <li>A symbolic name from the list of <b>-columns</b>.</li> <li>An integer <i>n</i>, specifying the <i>n</i>th data column.</li> <li>A string of the form <b>#</b><i>n</i>, where <i>n</i> is an integer, specifying the <i>n</i>th display column.</li>
</ul>
<p><b>NOTE:</b> Item <b>-values</b> may be displayed in a different order than the order in which they are stored.</p>
<p><b>NOTE:</b> Column #0 always refers to the tree column, even if <b>-show tree</b> is not specified.</p>
<p>A <i>data column number</i> is an index into an item's <b>-values</b> list; a <i>display column number</i> is the column number in the tree where the values are displayed. Tree labels are displayed in column #0. If <b>-displaycolumns</b> is not set, then data column <i>n</i> is displayed in display column <b>#</b><i>n+1</i>. Again, <b>column #0 always refers to the tree column</b>.</p> <h2>VIRTUAL EVENTS</h2>
<p>The treeview widget generates the following virtual events.</p>
<dl> 
<dt>&lt;&lt;TreeviewSelect&gt;&gt;</dt> 
<dd>Generated whenever the selection changes. It might also be generated when selection is affected but not actually changed. Further, multiple selection changes could happen before events can be processed leading to multiple events with the same visible selection.</dd> 
<dt>&lt;&lt;TreeviewOpen&gt;&gt;</dt> 
<dd>Generated just before setting the focus item to <b>-open true</b>.</dd> 
<dt>&lt;&lt;TreeviewClose&gt;&gt;</dt> 
<dd>Generated just after setting the focus item to <b>-open false</b>.</dd>
</dl>
<p>The <b>focus</b> and <b>selection</b> widget commands can be used to determine the affected item or items.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::treeview</b> is <b>Treeview</b>. The treeview header class name is <b>Heading</b>. The treeview item class name is <b>Item</b>. The treeview cell class name is <b>Cell</b>.</p>
<p>Dynamic states: <b>disabled</b>, <b>selected</b>.</p>
<p><b>Treeview</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-fieldbackground</b> <i>color</i> <br/> <b>-font</b> <i>font</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-indent</b> <i>amount</i></p>
<p>Specifies how far items are indented from their parents. Defaults to 20 pixels. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>.</p><p><br/>
<b>-rowheight</b> <i>amount</i></p><p>This is the standard height for an item. Defaults to 20 pixels. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. If <b>-rowheight</b> is not set by the style, it is set by measuring an item and a cell layout with the style's settings. This thus picks up the font and any focus ring or padding from the theme's layout. The <b>-rowheight</b> may need to be set to make sure that a row is large enough to contain any images.</p><p>To adjust the <b>-rowheight</b> for the Treeview style, use the following code after <b>tk scaling</b> has been applied. Note that even if you do not support or change <b>tk scaling</b> in your program, your users may have it set in their .wishrc.</p>  <pre>ttk::style configure Treeview \
     -rowheight [expr {[font metrics <i>font</i> -linespace] + 2}]</pre> <p><b>Heading</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-font</b> <i>font</i> <br/> <b>-relief</b> <i>relief</i></p>
<p><b>Item</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-foreground</b> <i>color</i> <br/> <b>-indicatormargins</b> <i>padding</i> <br/> <b>-indicatorsize</b> <i>amount</i> <br/> <b>-padding</b> <i>padding</i></p>
<p><b>Cell</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-padding</b> <i>padding</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), listbox(3tk), image(3tk), bind(3tk)</p>
