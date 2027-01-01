---
title: "Tk::Listbox(3)"
name: "tk-listbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-listbox/"
description: "Tk::Listbox – Create and manipulate Listbox widgets"
---

<p>Tk::Listbox – Create and manipulate Listbox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$listbox = $parent-&gt;Listbox(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-background</b> <b>-borderwidth</b> <b>-cursor</b> <b>-disabledforeground</b> <b>-exportselection</b> <b>-font</b> <b>-foreground</b> <b>-height</b> <b>-highlightbackground</b> <b>-highlightcolor</b> <b>-highlightthickness</b> <b>-offset</b> <b>-relief</b> <b>-selectbackground</b> <b>-selectborderwidth</b> <b>-selectforeground</b> <b>-setgrid</b> <b>-state</b> <b>-takefocus</b> <b>-tile</b> <b>-width</b> <b>-xscrollcommand</b> <b>-yscrollcommand</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:	<b>activeStyle</b></dt> 
 
<dt>Class:	<b>ActiveStyle</b></dt> 
 
<dt>Switch:	<b>-activestyle</b></dt> 
<dd>Specifies the style in which to draw the active element. This must be one of <b>dotbox</b> (show a focus ring around the active element), <b>none</b> (no special indication of active element) or <b>underline</b> (underline the active element). The default is <b>underline</b>.</dd> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies the desired height for the window, in lines. If zero or less, then the desired height for the window is made just large enough to hold all the elements in the listbox.</dd> 
<dt>Name:	<b>listVariable</b></dt> 
 
<dt>Class:	<b>Variable</b></dt> 
 
<dt>Switch:	<b>-listvariable</b></dt> 
<dd><i>The following is only partially implemented in Perl/Tk:</i> <p>Specifies the reference of a variable. The value of the variable is an array to be displayed inside the widget; if the variable value changes then the widget will automatically update itself to reflect the new value. Attempts to assign a variable with an invalid list value to <b>-listvariable</b> will cause an error. Attempts to unset a variable in use as a <b>-listvariable</b> will fail but will not generate an error.</p> </dd> 
<dt>Name:	<b>selectMode</b></dt> 
 
<dt>Class:	<b>SelectMode</b></dt> 
 
<dt>Switch:	<b>-selectmode</b></dt> 
<dd>Specifies one of several styles for manipulating the selection. The value of the option may be arbitrary, but the default bindings expect it to be either <b>single</b>, <b>browse</b>, <b>multiple</b>, or <b>extended</b>; the default value is <b>browse</b>.</dd> 
<dt>Name:	<b>state</b></dt> 
 
<dt>Class:	<b>State</b></dt> 
 
<dt>Switch:	<b>-state</b></dt> 
<dd>Specifies one of two states for the listbox: <b>normal</b> or <b>disabled</b>. If the listbox is disabled then items may not be inserted or deleted, items are drawn in the <b>-disabledforeground</b> color, and selection cannot be modified and is not shown (though selection information is retained).</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies the desired width for the window in characters. If the font doesn't have a uniform width then the width of the character ``0'' is used in translating from character units to screen units. If zero or less, then the desired width for the window is made just large enough to hold all the elements in the listbox.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Listbox</b> method creates a new window (given by the $widget argument) and makes it into a listbox widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the listbox such as its colors, font, text, and relief. The <b>listbox</b> command returns its $widget argument. At the time this command is invoked, there must not exist a window named $widget, but $widget's parent must exist.</p>
<p>A listbox is a widget that displays a list of strings, one per line. When first created, a new listbox has no elements. Elements may be added or deleted using methods described below. In addition, one or more elements may be selected as described below. If a listbox is exporting its selection (see <b>exportSelection</b> option), then it will observe the standard X11 protocols for handling the selection. Listbox selections are available as type <b>STRING</b>; the value of the selection will be the text of the selected elements, with newlines separating the elements.</p>
<p>It is not necessary for all the elements to be displayed in the listbox window at once; commands described below may be used to change the view in the window. Listboxes allow scrolling in both directions using the standard <b>xScrollCommand</b> and <b>yScrollCommand</b> options. They also support scanning, as described below.</p> <h2>INDICES</h2>
<p>Many of the methods for listboxes take one or more indices as arguments. An index specifies a particular element of the listbox, in any of the following ways:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the element as a numerical index, where 0 corresponds to the first element in the listbox.</dd> 
<dt><b>active</b></dt> 
<dd>Indicates the element that has the location cursor. This element will be displayed with an underline when the listbox has the keyboard focus, and it is specified with the <b>activate</b> method.</dd> 
<dt><b>anchor</b></dt> 
<dd>Indicates the anchor point for the selection, which is set with the <b>selection anchor</b> method.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the end of the listbox. For most commands this refers to the last element in the listbox, but for a few commands such as <b>index</b> and <b>insert</b> it refers to the element just after the last one.</dd> 
<dt><b>@</b><i>x</i><b>,</b><i>y</i></dt> 
<dd>Indicates the element that covers the point in the listbox window specified by <i>x</i> and <i>y</i> (in pixel coordinates). If no element covers that point, then the closest element to that point is used.</dd>
</dl>
<p>In the method descriptions below, arguments named <i>index</i>, <i>first</i>, and <i>last</i> always contain text indices in one of the above forms.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Listbox</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for listbox widgets:</p>
<dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>activate</b>(<i>index</i>)</dt> 
<dd>Sets the active element to the one indicated by <i>index</i>. If <i>index</i> is outside the range of elements in the listbox then the closest element is activated. The active element is drawn with an underline when the widget has the input focus, and its index may be retrieved with the index <b>active</b>.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>bbox</b>(<i>index</i>)</dt> 
<dd>Returns a list of four numbers describing the bounding box of the text in the element given by <i>index</i>. The first two elements of the list give the x and y coordinates of the upper-left corner of the screen area covered by the text (specified in pixels relative to the widget) and the last two elements give the width and height of the area, in pixels. If no part of the element given by <i>index</i> is visible on the screen, or if <i>index</i> refers to a non-existent element, then the result is an empty string; if the element is partially visible, the result gives the full area of the element, including any parts that are not visible.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>curselection</b></dt> 
<dd>Returns a list containing the numerical indices of all of the elements in the listbox that are currently selected. If there are no elements selected in the listbox then an empty string is returned.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>delete</b>(<i>first, </i>?<i>last</i>?)</dt> 
<dd>Deletes one or more elements of the listbox. <i>First</i> and <i>last</i> are indices specifying the first and last elements in the range to delete. If <i>last</i> isn't specified it defaults to <i>first</i>, i.e. a single element is deleted.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>get</b>(<i>first, </i>?<i>last</i>?)</dt> 
<dd>If <i>last</i> is omitted, returns the contents of the listbox element indicated by <i>first</i>, or an empty string if <i>first</i> refers to a non-existent element. If <i>last</i> is specified, the command returns a list whose elements are all of the listbox elements between <i>first</i> and <i>last</i>, inclusive. Both <i>first</i> and <i>last</i> may have any of the standard forms for indices.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>index</b>(<i>index</i>)</dt> 
<dd>Returns the integer index value that corresponds to <i>index</i>. If <i>index</i> is <b>end</b> the return value is a count of the number of elements in the listbox (not the index of the last element).</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>insert</b>(<i>index, </i>?<i>element, element, ...</i>?)</dt> 
<dd>Inserts zero or more new elements in the list just before the element given by <i>index</i>. If <i>index</i> is specified as <b>end</b> then the new elements are added to the end of the list. Returns an empty string.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>itemcget</b>(<i>index</i>, <i>option</i>)</dt> 
<dd>Returns the current value of the item configuration option given by <i>option</i>. Option may have any of the values accepted by the listbox <b>itemconfigure</b> command.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>itemconfigure</b>(<i>index, </i>?<i>option, value, option, value, ...</i>?)</dt> 
<dd>Query or modify the configuration options of an item in the listbox. If no option is specified, returns a list describing all of the available options for the item (see Tk_ConfigureInfo for information on the format of this list). If option is specified with no value, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no option is specified). If one or more option-value pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. The following options are currently supported for items:</dd>
</dl> <dl> 
<dt><b>-background</b> =&gt; <i>color</i></dt> 
<dd><i>Color</i> specifies the background color to use when displaying the item. It may have any of the forms accepted by Tk_GetColor.</dd> 
<dt><b>-foreground</b> =&gt; <i>color</i></dt> 
<dd><i>Color</i> specifies the foreground color to use when displaying the item. It may have any of the forms accepted by Tk_GetColor.</dd> 
<dt><b>-selectbackground</b> =&gt; <i>color</i></dt> 
<dd><i>Color</i> specifies the background color to use when displaying the item while it is selected. It may have any of the forms accepted by Tk_GetColor.</dd> 
<dt><b>-selectforeground</b> =&gt; <i>color</i></dt> 
<dd><i>Color</i> specifies the foreground color to use when displaying the item while it is selected. It may have any of the forms accepted by Tk_GetColor.</dd>
</dl> 
<dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>nearest</b>(<i>y</i>)</dt> 
<dd>Given a y-coordinate within the listbox window, this command returns the index of the (visible) listbox element nearest to that y-coordinate.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>scan</b>(<i>option, args</i>)</dt> 
<dd>This command is used to implement scanning on listboxes. It has two forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>scanMark</b>(<i>x, y</i>)</dt> 
<dd>Records <i>x</i> and <i>y</i> and the current view in the listbox window; used in conjunction with later <b>scan dragto</b> commands. Typically this command is associated with a mouse button press in the widget. It returns an empty string.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>scanDragto</b>(<i>x, y</i>.)</dt> 
<dd>This command computes the difference between its <i>x</i> and <i>y</i> arguments and the <i>x</i> and <i>y</i> arguments to the last <b>scan mark</b> command for the widget. It then adjusts the view by 10 times the difference in coordinates. This command is typically associated with mouse motion events in the widget, to produce the effect of dragging the list at high speed through the window. The return value is an empty string.</dd>
</dl> 
<dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>see</b>(<i>index</i>)</dt> 
<dd>Adjust the view in the listbox so that the element given by <i>index</i> is visible. If the element is already visible then the command has no effect; if the element is near one edge of the window then the listbox scrolls to bring the element into view at the edge; otherwise the listbox scrolls to center the element.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>selection</b>(<i>option, arg</i>)</dt> 
<dd>This command is used to adjust the selection within a listbox. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>selectionAnchor</b>(<i>index</i>)</dt> 
<dd>Sets the selection anchor to the element given by <i>index</i>. If <i>index</i> refers to a non-existent element, then the closest element is used. The selection anchor is the end of the selection that is fixed while dragging out a selection with the mouse. The index <b>anchor</b> may be used to refer to the anchor element.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>selectionClear</b>(<i>first, </i>?<i>last</i>?)</dt> 
<dd>If any of the elements between <i>first</i> and <i>last</i> (inclusive) are selected, they are deselected. The selection state is not changed for elements outside this range.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>selectionIncludes</b>(<i>index</i>)</dt> 
<dd>Returns 1 if the element indicated by <i>index</i> is currently selected, 0 if it isn't.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>selectionSet</b>(<i>first, </i>?<i>last</i>?)</dt> 
<dd>Selects all of the elements in the range between <i>first</i> and <i>last</i>, inclusive, without affecting the selection state of elements outside that range.</dd>
</dl> 
<dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>size</b></dt> 
<dd>Returns a decimal string indicating the total number of elements in the listbox.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>xview</b>(<i>args</i>)</dt> 
<dd>This command is used to query and change the horizontal position of the information in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the listbox's text is off-screen to the left, the middle 40% is visible in the window, and 40% of the text is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>xview</b>(<i>index</i>)</dt> 
<dd>Adjusts the view in the window so that the character position given by <i>index</i> is displayed at the left edge of the window. Character positions are defined by the width of the character <b>0</b>.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>xviewMoveto</b>( <i>fraction</i> );</dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the listbox text is off-screen to the left. <i>fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>xviewScroll</b>( <i>number, what</i> );</dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> character units (the width of the <b>0</b> character) on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> 
<dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>yview</b>(<i>?args</i>?)</dt> 
<dd>This command is used to query and change the vertical position of the text in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$listbox</i><i></i>-&gt;<b>yview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the listbox element at the top of the window, relative to the listbox as a whole (0.5 means it is halfway through the listbox, for example). The second element gives the position of the listbox element just after the last one in the window, relative to the listbox as a whole. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>yview</b>(<i>index</i>)</dt> 
<dd>Adjusts the view in the window so that the element given by <i>index</i> is displayed at the top of the window.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>yviewMoveto</b>( <i>fraction</i> );</dt> 
<dd>Adjusts the view in the window so that the element given by <i>fraction</i> appears at the top of the window. <i>Fraction</i> is a fraction between 0 and 1; 0 indicates the first element in the listbox, 0.33 indicates the element one-third the way through the listbox, and so on.</dd> 
<dt><i>$listbox</i><i></i>-&gt;<b>yviewScroll</b>( <i>number, what</i> );</dt> 
<dd>This command adjusts the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> lines; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then earlier elements become visible; if it is positive then later elements become visible.</dd>
</dl>  <h2>DEFAULT BINDINGS</h2>
<p>Tk automatically creates class bindings for listboxes that give them Motif-like behavior. Much of the behavior of a listbox is determined by its <b>selectMode</b> option, which selects one of four ways of dealing with the selection.</p>
<p>If the selection mode is <b>single</b> or <b>browse</b>, at most one element can be selected in the listbox at once. In both modes, clicking button 1 on an element selects it and deselects any other selected item. In <b>browse</b> mode it is also possible to drag the selection with button 1.</p>
<p>If the selection mode is <b>multiple</b> or <b>extended</b>, any number of elements may be selected at once, including discontiguous ranges. In <b>multiple</b> mode, clicking button 1 on an element toggles its selection state without affecting any other elements. In <b>extended</b> mode, pressing button 1 on an element selects it, deselects everything else, and sets the anchor to the element under the mouse; dragging the mouse with button 1 down extends the selection to include all the elements between the anchor and the element under the mouse, inclusive.</p>
<p>Most people will probably want to use <b>browse</b> mode for single selections and <b>extended</b> mode for multiple selections; the other modes appear to be useful only in special situations.</p>
<p>Any time the selection changes in the listbox, the virtual event <b>&lt;&lt;ListboxSelect&gt;&gt;</b> will be generated. It is easiest to bind to this event to be made aware of any changes to listbox selection.</p>
<p>In addition to the above behavior, the following additional behavior is defined by the default bindings:</p>
<dl> 
<dt>[1]</dt> 
<dd>In <b>extended</b> mode, the selected range can be adjusted by pressing button 1 with the Shift key down: this modifies the selection to consist of the elements between the anchor and the element under the mouse, inclusive. The un-anchored end of this new selection can also be dragged with the button down.</dd> 
<dt>[2]</dt> 
<dd>In <b>extended</b> mode, pressing button 1 with the Control key down starts a toggle operation: the anchor is set to the element under the mouse, and its selection state is reversed. The selection state of other elements isn't changed. If the mouse is dragged with button 1 down, then the selection state of all elements between the anchor and the element under the mouse is set to match that of the anchor element; the selection state of all other elements remains what it was before the toggle operation began.</dd> 
<dt>[3]</dt> 
<dd>If the mouse leaves the listbox window with button 1 down, the window scrolls away from the mouse, making information visible that used to be off-screen on the side of the mouse. The scrolling continues until the mouse re-enters the window, the button is released, or the end of the listbox is reached.</dd> 
<dt>[4]</dt> 
<dd>Mouse button 2 may be used for scanning. If it is pressed and dragged over the listbox, the contents of the listbox drag at high speed in the direction the mouse moves.</dd> 
<dt>[5]</dt> 
<dd>If the Up or Down key is pressed, the location cursor (active element) moves up or down one element. If the selection mode is <b>browse</b> or <b>extended</b> then the new active element is also selected and all other elements are deselected. In <b>extended</b> mode the new active element becomes the selection anchor.</dd> 
<dt>[6]</dt> 
<dd>In <b>extended</b> mode, Shift-Up and Shift-Down move the location cursor (active element) up or down one element and also extend the selection to that element in a fashion similar to dragging with mouse button 1.</dd> 
<dt>[7]</dt> 
<dd>The Left and Right keys scroll the listbox view left and right by the width of the character <b>0</b>. Control-Left and Control-Right scroll the listbox view left and right by the width of the window. Control-Prior and Control-Next also scroll left and right by the width of the window.</dd> 
<dt>[8]</dt> 
<dd>The Prior and Next keys scroll the listbox view up and down by one page (the height of the window).</dd> 
<dt>[9]</dt> 
<dd>The Home and End keys scroll the listbox horizontally to the left and right edges, respectively.</dd> 
<dt>[10]</dt> 
<dd>Control-Home sets the location cursor to the the first element in the listbox, selects that element, and deselects everything else in the listbox.</dd> 
<dt>[11]</dt> 
<dd>Control-End sets the location cursor to the the last element in the listbox, selects that element, and deselects everything else in the listbox.</dd> 
<dt>[12]</dt> 
<dd>In <b>extended</b> mode, Control-Shift-Home extends the selection to the first element in the listbox and Control-Shift-End extends the selection to the last element.</dd> 
<dt>[13]</dt> 
<dd>In <b>multiple</b> mode, Control-Shift-Home moves the location cursor to the first element in the listbox and Control-Shift-End moves the location cursor to the last element.</dd> 
<dt>[14]</dt> 
<dd>The space and Select keys make a selection at the location cursor (active element) just as if mouse button 1 had been pressed over this element.</dd> 
<dt>[15]</dt> 
<dd>In <b>extended</b> mode, Control-Shift-space and Shift-Select extend the selection to the active element just as if button 1 had been pressed with the Shift key down.</dd> 
<dt>[16]</dt> 
<dd>In <b>extended</b> mode, the Escape key cancels the most recent selection and restores all the elements in the selected range to their previous selection state.</dd> 
<dt>[17]</dt> 
<dd>Control-slash selects everything in the widget, except in <b>single</b> and <b>browse</b> modes, in which case it selects the active element and deselects everything else.</dd> 
<dt>[18]</dt> 
<dd>Control-backslash deselects everything in the widget, except in <b>browse</b> mode where it has no effect.</dd> 
<dt>[19]</dt> 
<dd>The F16 key (labelled Copy on many Sun workstations) or Meta-w copies the selection in the widget to the clipboard, if there is a selection. <p>The behavior of listboxes can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> </dd>
</dl> <h2>TIED INTERFACE</h2>
<p>The Tk::Listbox widget can also be tied to a scalar or array variable, with different behaviour depending on the variable type, with the following tie commands:</p>

<pre>   use Tk;
   my ( @array, $scalar, $other );
   my %options = ( ReturnType =&gt; &quot;index&quot; );
   my $MW = MainWindow-&gt;new();
   my $lbox = $MW-&gt;Listbox()-&gt;pack();
   my @list = ( &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;d&quot;, &quot;e&quot;, &quot;f&quot; );
   $lbox-&gt;insert('end', @list );
   tie @array, &quot;Tk::Listbox&quot;, $lbox
   tie $scalar, &quot;Tk::Listbox&quot;, $lbox;
   tie $other, &quot;Tk::Listbox&quot;, $lbox, %options;
</pre>
<p>currently only one modifier is implemented, a 3 way flag for tied scalars &quot;ReturnType&quot; which can have values &quot;element&quot;, &quot;index&quot; or &quot;both&quot;. The default is &quot;element&quot;.</p>
<dl> 
<dt>Tied Arrays</dt> 
<dd>If you tie an array to the Listbox you can manipulate the items currently contained by the box in the same manner as a normal array, e.g.  <pre>    print @array;
    push(@array, @list);
    my $popped = pop(@array);
    my $shifted = shift(@array);
    unshift(@array, @list);
    delete $array[$index];
    print $string if exists $array[$i];
    @array = ();
    splice @array, $offset, $length, @list
    </pre> <p>The delete function is implemented slightly differently from the standard array implementation. Instead of setting the element at that index to undef it instead physically removes it from the Listbox. This has the effect of changing the array indices, so for instance if you had a list on non-continuous indices you wish to remove from the Listbox you should reverse sort the list and then apply the delete function, e.g.</p>  <pre>     my @list = ( 1, 2, 4, 12, 20 );
     my @remove = reverse sort { $a &lt;=&gt; $b } @list;
     delete @array[@remove];
    </pre> <p>would safely remove indices 20, 12, 4, 2 and 1 from the Listbox without problems. It should also be noted that a similar warning applies to the splice function (which would normally be used in this context to perform the same job).</p> </dd> 
<dt>Tied Scalars</dt> 
<dd>Unlike tied arrays, if you tie a scalar to the Listbox you can retrieve the currently selected elements in the box as an array referenced by the scalar, for instance  <pre>    my @list = ( &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;d&quot;, &quot;e&quot;, &quot;f&quot; );
    $lbox-&gt;insert('end', sort @list );
    $lbox-&gt;selectionSet(1);
    </pre> <p>inserts @list as elements in an already existing listbox and selects the element at index 1, which is &quot;b&quot;. If we then</p>  <pre>     print @$selected;
    </pre> <p>this will return the currently selected elements, in this case &quot;b&quot;.</p> <p>However, if the &quot;ReturnType&quot; argument is passed when tying the Listbox to the scalar with value &quot;index&quot; then the indices of the selected elements will be returned instead of the elements themselves, ie in this case &quot;1&quot;. This can be useful when manipulating both contents and selected elements in the Listbox at the same time.</p> <p>Importantly, if a value &quot;both&quot; is given the scalar will not be tied to an array, but instead to a hash, with keys being the indices and values being the elements at those indices</p> <p>You can also manipulate the selected items using the scalar. Equating the scalar to an array reference will select any elements that match elements in the Listbox, non-matching array items are ignored, e.g.</p>  <pre>    my @list = ( &quot;a&quot;, &quot;b&quot;, &quot;c&quot;, &quot;d&quot;, &quot;e&quot;, &quot;f&quot; );
    $lbox-&gt;insert('end', sort @list );
    $lbox-&gt;selectionSet(1);
    </pre> <p>would insert the array @list into an already existing Listbox and select element at index 1, i.e. &quot;b&quot;</p>  <pre>    @array = ( &quot;a&quot;, &quot;b&quot;, &quot;f&quot; );
    $selected = \@array;
    </pre> <p>would select elements &quot;a&quot;, &quot;b&quot; and &quot;f&quot; in the Listbox.</p> <p>Again, if the &quot;index&quot; we indicate we want to use indices in the options hash then the indices are use instead of elements, e.g.</p>  <pre>    @array = ( 0, 1, 5 );
    $selected = \@array;
    </pre> <p>would have the same effect, selecting elements &quot;a&quot;, &quot;b&quot; and &quot;f&quot; if the $selected variable was tied with %options = ( ReturnType =&gt; &quot;index&quot; ).</p> <p>If we are returning &quot;both&quot;, i.e. the tied scalar points to a hash, both key and value must match, e.g.</p>  <pre>    %hash = ( 0 =&gt; &quot;a&quot;, 1 =&gt; &quot;b&quot;, 5 =&gt; &quot;f&quot; );
    $selected = \%hash;
    </pre> <p>would have the same effect as the previous examples.</p> <p>It should be noted that, despite being a reference to an array (or possibly a has), you still can not copy the tied variable without it being untied, instead you must pass a reference to the tied scalar between subroutines.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>listbox, widget, tied</p> <h2>SEE ALSO</h2>
<p>Tk::HList, Tk::TextList.</p>
