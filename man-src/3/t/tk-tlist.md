---
title: "Tk::TList(3)"
name: "tk-tlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tlist/"
description: "Tk::TList – Create and manipulate Tix Tabular List widgets"
---

<p>Tk::TList – Create and manipulate Tix Tabular List widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$tlist = $parent-&gt;TList(?options?);</code></pre><h2>SUPER-CLASS</h2>
<p>None.</p> <h2>STANDARD OPTIONS</h2>
<p><b>-background</b>	<b>-borderwidth</b>	<b>-class</b>	<b>-cursor</b>	<b>-foreground</b> <b>-font</b>	<b>-height</b>	<b>-highlightcolor</b>	<b>-highlightthickness</b> <b>-relief</b>	<b>-selectbackground</b>	<b>-selectforeground</b> <b>-xscrollcommand</b>	<b>-yscrollcommand</b>	<b>-width</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:	<b>browsecmd</b></dt> 
 
<dt>Class:	<b>BrowseCmd</b></dt> 
 
<dt>Switch:	<b>-browsecmd</b></dt> 
<dd>Specifies a perl/Tk <b>callback</b> to be executed when the user browses through the entries in the TList widget.</dd> 
<dt>Name:	<b>command</b></dt> 
 
<dt>Class:	<b>Command</b></dt> 
 
<dt>Switch:	<b>-command</b></dt> 
<dd>Specifies the perl/Tk <b>callback</b> to be executed when the user invokes a list entry in the TList widget. Normally the user invokes a list entry by double-clicking it or pressing the Return key.</dd> 
<dt>Name:	<b>foreground</b></dt> 
 
<dt>Class:	<b>Foreground</b></dt> 
 
<dt>Switch:	<b>-foreground</b></dt> 
 
<dt>Alias:	<b>-fg</b></dt> 
<dd>Specifies the default foreground color for the list entries.</dd> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies the desired height for the window in number of characters.</dd> 
<dt>Name:	<b>itemType</b></dt> 
 
<dt>Class:	<b>ItemType</b></dt> 
 
<dt>Switch:	<b>-itemtype</b></dt> 
<dd>Specifies the default type of display item for this TList widget. When you call the <b>insert</b> methods, display items of this type will be created if the <b>-itemtype</b> option is not specified.</dd> 
<dt>Name:	<b>orient</b></dt> 
 
<dt>Class:	<b>Orient</b></dt> 
 
<dt>Switch:	<b>-orient</b></dt> 
<dd>Specifies the order of tabularizing the list entries. When set to &quot;<b>vertical</b>&quot;, the entries are arranged in a column, from top to bottom. If the entries cannot be contained in one column, the remaining entries will go to the next column, and so on. When set to &quot;<b>horizontal</b>&quot;, the entries are arranged in a row, from left to right. If the entries cannot be contained in one row, the remaining entries will go to the next row, and so on.</dd> 
<dt>Name:	<b>padX</b></dt> 
 
<dt>Class:	<b>Pad</b></dt> 
 
<dt>Switch:	<b>-padx</b></dt> 
<dd>The default horizontal padding for list entries.</dd> 
<dt>Name:	<b>padY</b></dt> 
 
<dt>Class:	<b>Pad</b></dt> 
 
<dt>Switch:	<b>-padx</b></dt> 
<dd>The default vertical padding for list entries.</dd> 
<dt>Name:	<b>selectBackground</b></dt> 
 
<dt>Class:	<b>SelectBackground</b></dt> 
 
<dt>Switch:	<b>-selectbackground</b></dt> 
<dd>Specifies the background color for the selected list entries.</dd> 
<dt>Name:	<b>selectBorderWidth</b></dt> 
 
<dt>Class:	<b>BorderWidth</b></dt> 
 
<dt>Switch:	<b>-selectborderwidth</b></dt> 
<dd>Specifies a non-negative value indicating the width of the 3-D border to draw around selected items. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>.</dd> 
<dt>Name:	<b>selectForeground</b></dt> 
 
<dt>Class:	<b>SelectForeground</b></dt> 
 
<dt>Switch:	<b>-selectforeground</b></dt> 
<dd>Specifies the foreground color for the selected list entries.</dd> 
<dt>Name:	<b>selectMode</b></dt> 
 
<dt>Class:	<b>SelectMode</b></dt> 
 
<dt>Switch:	<b>-selectmode</b></dt> 
<dd>Specifies one of several styles for manipulating the selection. The value of the option may be arbitrary, but the default bindings expect it to be either <b>single</b>, <b>browse</b>, <b>multiple</b>, or <b>extended</b>; the default value is <b>single</b>.</dd> 
<dt>Name:	<b>sizeCmd</b></dt> 
 
<dt>Class:	<b>SizeCmd</b></dt> 
 
<dt>Switch:	<b>-sizecmd</b></dt> 
<dd>Specifies a perl/Tk <b>callback</b> to be called whenever the TList widget changes its size. This command can be useful to implement &quot;user scroll bars when needed&quot; features.</dd> 
<dt>Name:	<b>state</b></dt> 
 
<dt>Class:	<b>State</b></dt> 
 
<dt>Switch:	<b>-state</b></dt> 
<dd>Specifies whether the TList command should react to user actions. When set to &quot;<b>normal</b>&quot;, the TList reacts to user actions in the normal way. When set to &quot;<b>disabled</b>&quot;, the TList can only be scrolled, but its entries cannot be selected or activated.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies the desired width for the window in characters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>TList</b> method creates a new window (given by the $widget argument) and makes it into a TList widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the TList widget such as its cursor and relief.</p>
<p>The TList widget can be used to display data in a tabular format. The list entries of a TList widget are similar to the entries in the Tk listbox widget. The main differences are (1) the TList widget can display the list entries in a two dimensional format and (2) you can use graphical images as well as multiple colors and fonts for the list entries.</p>
<p>Each list entry is identified by an <b>index</b>, which can be in the following forms:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>An integer that indicates the position of the entry in the list. 0 means the first position, 1 means the second position, and so on.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the end of the listbox. For some commands this means just after the last entry; for other commands it means the last entry.</dd> 
<dt><b>@</b><i>x</i>,<i>y</i></dt> 
<dd>Indicates the element that covers the point in the listbox window specified by x and y (in pixel coordinates). If no element covers that point, then the closest element to that point is used.</dd>
</dl> <h2>DISPLAY ITEMS</h2>
<p>Each list entry in an TList widget is associated with a <b>display</b> item. The display item determines what visual information should be displayed for this list entry. Please see Tk::DItem for a list of all display items.</p>
<p>When a list entry is created by the <b>insert</b> command, the type of its display item is determined by the <b>-itemtype</b> option passed to these commands. If the <b>-itemtype</b> is omitted, then by default the type specified by this TList widget's <b>-itemtype</b> option is used.</p> <h2>WIDGET METHODS</h2>
<p>The <b>TList</b> method creates a widget object.</p>
<p>This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for TList widgets:</p>
<dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>anchorSet</b>(<i>index</i>)</dt> 
<dd>Sets the anchor to the list entry identified by <i>index</i>. The anchor is the end of the selection that is fixed while dragging out a selection with the mouse.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>anchorClear</b></dt> 
<dd>Removes the anchor, if any, from this TList widget. This only removes the surrounding highlights of the anchor entry and does not affect its selection status.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>delete</b>(<i>from, </i>?<i>to</i>?)</dt> 
<dd>Deletes one or more list entries between the two entries specified by the indices <i>from</i> and <i>to</i>. If <i>to</i> is not specified, deletes the single entry specified by <i>from</i>.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>dragsiteSet</b>(<i>index</i>)</dt> 
<dd>Sets the dragsite to the list entry identified by <i>index</i>. The dragsite is used to indicate the source of a drag-and-drop action. Currently drag-and-drop functionality has not been implemented in Tix yet.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>dragsiteClear</b></dt> 
<dd>Remove the dragsite, if any, from the this TList widget. This only removes the surrounding highlights of the dragsite entry and does not affect its selection status.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>dropsiteSet</b>(<i>index</i>)</dt> 
<dd>Sets the dropsite to the list entry identified by <i>index</i>. The dropsite is used to indicate the target of a drag-and-drop action. Currently drag-and-drop functionality has not been implemented in Tix yet.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>dropsiteClear</b></dt> 
<dd>Remove the dropsite, if any, from the this TList widget. This only removes the surrounding highlights of the dropsite entry and does not affect its selection status.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>entrycget</b>(<i>index, option</i>)</dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> for the entry indentfied by <i>index</i>. <i>Option</i> may have any of the values accepted by the <b>insert</b> method.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>entryconfigure</b>(<i>index, </i>?<i>option</i>?, <i>?value, option, value, ...</i>?)</dt> 
<dd>Query or modify the configuration options of the list entry identified by <i>index</i>. If no <i>option</i> is specified, returns a list describing all of the available options for <i>index</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the method returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the method returns an empty string. <i>Option</i> may have any of the values accepted by the <b>insert</b> method. The exact set of options depends on the value of the <b>-itemtype</b> option passed to the the <b>insert</b> method when this list entry is created.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>insert</b>(<i>index, </i>?<i>option, value, ...</i>?)</dt> 
<dd>Creates a new list entry at the position indicated by <i>index</i>. The following configuration options can be given to configure the list entry:</dd>
</dl> <dl> 
<dt><b>-itemtype</b> =&gt; <i>type</i></dt> 
<dd>Specifies the type of display item to be display for the new list entry. <i>type</i> must be a valid display item type. Currently the available display item types are <b>image</b>, <b>imagetext</b>, <b>text</b>, and <i>$widget</i><i></i>. If this option is not specified, then by default the type specified by this TList widget's <b>-itemtype</b> option is used.</dd> 
<dt><b>-state</b> =&gt; <i>state</i></dt> 
<dd>Specifies whether this entry can be selected or invoked by the user. Must be either <b>normal</b> or <b>disabled</b>.</dd> 
<dt><b>-data</b> =&gt; <i>data</i></dt> 
<dd>Arbitrary data to be associated with the entry (a perl scalar value).</dd>
</dl> <p>The <b>insert</b> method accepts additional configuration options to configure the display item associated with this list entry. The set of additional configuration options depends on the type of the display item given by the <b>-itemtype</b> option. Please see Tk::DItem for a list of the configuration options for each of the display item types.</p> <dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>info</b>(<i>option, </i><i>arg, ...</i>)</dt> 
<dd>Query information about the TList widget. <i>option</i> can be one of the following:</dd>
</dl> <dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>info</b>(<b>anchor, </b><i>index</i>)</dt> 
<dd>Returns the index of the current anchor, if any, of the TList widget. If the anchor is not set, returns the empty string.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>info</b>(<b>dragsite, </b><i>index</i>)</dt> 
<dd>Returns the index of the current dragsite, if any, of the TList widget. If the dragsite is not set, returns the empty string.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>info</b>(<b>dropsite, </b><i>index</i>)</dt> 
<dd>Returns the index of the current dropsite, if any, of the TList widget. If the dropsite is not set, returns the empty string.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>info</b>(<b>selection</b>)</dt> 
<dd>Returns a list of selected elements in the TList widget. If no entries are selected, returns an empty string.</dd>
</dl> 
<dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>nearest</b>(<i>x, y</i>)</dt> 
<dd>Given an <i>(x,y)</i> coordinate within the TList window, this command returns the index of the TList element nearest to that coordinate.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>see</b>(<i>index</i>)</dt> 
<dd>Adjust the view in the TList so that the entry given by <i>index</i> is visible. If the entry is already visible then the command has no effect; otherwise TList scrolls to bring the element into view at the edge to which it is nearest.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>selection</b>(<i>option, </i><i>arg, ...</i>)</dt> 
<dd>This command is used to adjust the selection within a TList widget. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>selectionClear</b>(?<i>from</i>?, ?<i>to</i>?)</dt> 
<dd>When no extra arguments are given, deselects all of the list entrie(s) in this TList widget. When only <i>from</i> is given, only the list entry identified by <i>from</i> is deselected. When both <i>from</i> and <i>to</i> are given, deselects all of the list entrie(s) between between <i>from</i> and <i>to</i>, inclusive, without affecting the selection state of entries outside that range.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>selectionIncludes</b>(<i>index</i>)</dt> 
<dd>Returns 1 if the list entry indicated by <i>index</i> is currently selected; returns 0 otherwise.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>selectionSet</b>(<i>from, </i>?<i>to</i>?)</dt> 
<dd>Selects all of the list entrie(s) between between <i>from</i> and <i>to</i>, inclusive, without affecting the selection state of entries outside that range. When only <i>from</i> is given, only the list entry identified by <i>from</i> is selected.</dd>
</dl> 
<dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>xview</b>(<i>args</i>)</dt> 
<dd>This command is used to query and change the horizontal position of the information in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is 0.2 and the second element is 0.6, 20% of the TList entry is off-screen to the left, the middle 40% is visible in the window, and 40% of the entry is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>xview</b>(<i>index</i>)</dt> 
<dd>Adjusts the view in the window so that the list entry identified by <i>index</i> is aligned to the left edge of the window.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>xviewMoveto</b>(<i>fraction</i>)</dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the TList is off-screen to the left. <i>fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>xviewScroll</b>(<i>number, what</i>)</dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> character units (the width of the <b>0</b> character) on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> 
<dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>yview</b>(<i>?args</i>?)</dt> 
<dd>This command is used to query and change the vertical position of the entries in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$tlist</i><i></i>-&gt;<b>yview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the list element at the top of the window, relative to the TList as a whole (0.5 means it is halfway through the TList, for example). The second element gives the position of the list entry just after the last one in the window, relative to the TList as a whole. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>yview</b>(<i>index</i>)</dt> 
<dd>Adjusts the view in the window so that the list entry given by <i>index</i> is displayed at the top of the window.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>yviewMoveto</b>(<i>fraction</i>)</dt> 
<dd>Adjusts the view in the window so that the list entry given by <i>fraction</i> appears at the top of the window. <i>Fraction</i> is a fraction between 0 and 1; 0 indicates the first entry in the TList, 0.33 indicates the entry one-third the way through the TList, and so on.</dd> 
<dt><i>$tlist</i><i></i>-&gt;<b>yviewScroll</b>(<i>number, what</i>)</dt> 
<dd>This command adjust the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> lines; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then earlier entries become visible; if it is positive then later entries become visible.</dd>
</dl>  <h2>BINDINGS</h2>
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

<pre>    use strict;
    use Tk ();
    use Tk::TList;
    my $mw = Tk::MainWindow-&gt;new();
    my $image = $mw-&gt;Getimage('folder');
    my $tlist = $mw-&gt;TList(-orient =&gt; 'vertical');
    for my $text ( qw/one two three four five six seven eight nine/ ) {
        $tlist-&gt;insert('end',
                 -itemtype=&gt;'imagetext', -image=&gt;$image, -text=&gt;$text);
    }
    $tlist-&gt;pack(-expand=&gt;'yes', -fill=&gt;'both');
    Tk::MainLoop;
</pre> <h2>SEE ALSO</h2>
<p>Tk::options Tk::Widget Tk::DItem Tk::HList Tk::TixGrid</p> <h2>KEYWORDS</h2>
<p>Tix(n), Tabular Listbox, Display Items</p>
