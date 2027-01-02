---
title: "iwidgets_scrolledlistbox(3)"
name: "iwidgets_scrolledlistbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_scrolledlistbox/"
description: "iwidgets::scrolledlistbox – Create and manipulate scrolled listbox widgets"
---

<p>iwidgets::scrolledlistbox – Create and manipulate scrolled listbox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::scrolledlistbox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Scrolledwidget &lt;- iwidgets::Scrolledlistbox</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background        borderWidth        cursor</b>
<b>exportSelection   foreground        highlightColor     highlightThickness</b>
<b>relief            selectBackground  selectBorderWidth  selectForeground</b>	</pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>selectMode</b>	<b>listvariable</b></pre>
<p>See the &quot;listbox&quot; widget manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderwidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>disabledForeground</b>	<b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>
<b>labelMargin</b>	<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>
<b>state</b>	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>dblClickCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-dblclickcommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command procedure which is called when an item is double clicked. Typically this occurs when mouse button 1 is double clicked over an item. Selection policy does not matter.</dd>
</dl>

<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the scrolled list box as an entire unit. The value may be specified in any of the forms acceptable to <b>Tk_GetPixels</b>. Any additional space needed to display the other components such as labels, margins, and scrollbars force the listbox to be compressed. A value of zero along with the same value for the width causes the value given for the visibleitems option to be applied which administers geometry constraints in a different manner. The default height is zero.</dd>
</dl>

<pre>Name:	<b>hscrollMode</b>
Class:	<b>ScrollMode</b>
Command-Line Switch:	<b>-hscrollmode</b></pre>
<dl> 
 
<dd>Specifies the the display mode to be used for the horizontal scrollbar: <b>static, dynamic,</b> or <b>none</b>. In static mode, the scroll bar is displayed at all times. Dynamic mode displays the scroll bar as required, and none disables the scroll bar display. The default is static.</dd>
</dl>

<pre>Name:	<b>sbWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-sbwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default width is 15 pixels..</dd>
</dl>

<pre>Name:	<b>scrollMargin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-scrollmargin</b></pre>
<dl> 
 
<dd>Specifies the distance between the listbox and scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>selectionCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-selectioncommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command procedure which is called when an item is selected. Selection policy does not matter.</dd>
</dl>

<pre>Name:	<b>state</b>
Class:	<b>State</b>
Command-Line Switch:	<b>-state</b></pre>
<dl> 
 
<dd>Specifies one of two states for the listbox: <b>normal</b> or <b>disabled</b>. If the listbox is disabled then selection is ignored. The default is normal.</dd>
</dl>

<pre>Name:	<b>textBackground</b>
Class:	<b>Background</b>
Command-Line Switch <b>-textbackground</b></pre>
<dl> 
 
<dd>Specifies the background color for the listbox. This allows the background within the listbox to be different from the normal background color.</dd>
</dl>

<pre>Name:	<b>textFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-textfont</b></pre>
<dl> 
 
<dd>Specifies the font to be used for text in the listbox. This allows for the font associated with text internal to the scrolled listbox to be different than the font for labels.</dd>
</dl>

<pre>Name:	<b>visibleitems</b>
Class:	<b>VisibleItems</b>
Command-Line Switch:	<b>-visibleitems</b></pre>
<dl> 
 
<dd>Specifies the widthxheight in characters and lines for the listbox. This option is only administered if the width and height options are both set to zero, otherwise they take precedence. The default value is 20x10. With the visibleitems option engaged, geometry constraints are maintained only on the listbox. The size of the other components such as labels, margins, and scroll bars, are additive and independent, effecting the overall size of the scrolled list box. In contrast, should the width and height options have non zero values, they are applied to the scrolled list box as a whole. The listbox is compressed or expanded to maintain the geometry constraints.</dd>
</dl>

<pre>Name:	<b>vscrollMode</b>
Class:	<b>ScrollMode</b>
Command-Line Switch:	<b>-vscrollmode</b></pre>
<dl> 
 
<dd>Specifies the the display mode to be used for the vertical scrollbar: <b>static, dynamic,</b> or <b>none</b>. In static mode, the scroll bar is displayed at all times. Dynamic mode displays the scroll bar as required, and none disables the scroll bar display. The default is static.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the scrolled list box as an entire unit. The value may be specified in any of the forms acceptable to <b>Tk_GetPixels</b>. Any additional space needed to display the other components such as labels, margins, and scrollbars force the listbox to be compressed. A value of zero along with the same value for the height causes the value given for the visibleitems option to be applied which administers geometry constraints in a different manner. The default width is zero.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::scrolledlistbox</b> command creates a scrolled listbox with additional options to manage horizontal and vertical scrollbars. This includes options to control which scrollbars are displayed and the method, i.e. statically or dynamically.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::scrolledlistbox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</p>
<p>Many of the widget commands for a scrolledlistbox take as one argument an indicator of which entry of the list box to operate on. These indicators are called <i>index</i>es and may be specified in any of the following forms:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the element as a numerical index, where 0 corresponds to the first element in the listbox.</dd> 
<dt><b>active</b></dt> 
<dd>Indicates the element that has the location cursor. This element will be displayed with an underline when the listbox has the keyboard focus, and it is specified with the <b>activate</b> widget command.</dd> 
<dt><b>anchor</b></dt> 
<dd>Indicates the anchor point for the selection, which is set with the <b>selection anchor</b> widget command.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the end of the listbox. For some commands this means just after the last element; for other commands it means the last element.</dd> 
<dt><b>@</b><i>x</i><b>,</b><i>y</i></dt> 
<dd>Indicates the element that covers the point in the listbox window specified by <i>x</i> and <i>y</i> (in pixel coordinates). If no element covers that point, then the closest element to that point is used.</dd> 
<dt><i>pattern</i></dt> 
<dd>If the index doesn't satisfy one of the above forms then this form is used. <i>Pattern</i> is pattern-matched against the items in the list box, in order from the top down, until a matching entry is found. The rules of <b>Tcl_StringMatch</b> are used.</dd>
</dl>
<p>The following widget commands are possible for scrolledlistbox widgets:</p>
 <h2>ASSOCIATED METHODS</h2>
<pre><b>activate</b>	<b>bbox</b>	<b>curselection</b>	<b>delete</b>
<b>get</b>	<b>index</b>	<b>insert</b>	<b>itemconfigure</b>
<b>nearest</b>	<b>scan</b>	<b>see</b>	<b>selection</b>
<b>size</b>	<b>xview</b>	<b>yview</b></pre>
<p>See the &quot;listbox&quot; manual entry for details on the associated methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledlistbox</b> command.</dd> 
<dt><i>pathName </i><b>clear</b></dt> 
<dd>Clears the listbox of all items.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledlistbox</b> command.</dd> 
<dt><i>pathName </i><b>getcurselection</b></dt> 
<dd>Returns the contents of the listbox element indicated by the current selection indexes. Short cut version of get and curselection command combination.</dd> 
<dt><i>pathName </i><b>justify </b><i>direction</i></dt> 
<dd>Justifies the list contents via teh scroll bars in one of four directions: <b>left</b>, <b>right</b>, <b>top</b>, or <b>bottom</b>.</dd> 
<dt><i>pathName </i><b>selecteditemcount</b></dt> 
<dd>Returns the number of items currently selected in the list.</dd> 
<dt><i>pathName </i><b>sort</b> <i>order</i></dt> 
<dd>Sort the current list in any of the forms accepted by Tcl's lsort command. Also accepts either <b>ascending</b> or <b>descending</b> order.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>listbox</b>
Class:	<b>listbox</b></pre>
<dl> 
 
<dd>The listbox component is the listbox widget. See the &quot;listbox&quot; widget manual entry for details on the listbox component item.</dd>
</dl>

<pre>Name:	<b>horizsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizsb component is the horizontal scroll bar. See the &quot;scrollbar&quot; widget manual entry for details on the horizsb component item.</dd>
</dl>

<pre>Name:	<b>vertsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertsb component is the vertical scroll bar. See the &quot;scrollbar&quot; widget manual entry for details on the vertsb component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 option add *textBackground white
 proc selCmd {} {
    puts stdout &quot;[.slb getcurselection]&quot;
 }
 proc defCmd {} {
    puts stdout &quot;Double Click&quot;
    return [selCmd]
 }
 iwidgets::scrolledlistbox .slb -selection single \
    -vscrollmode static -hscrollmode dynamic -labeltext &quot;List&quot; \
    -selectioncommand selCmd -dblclickcommand defCmd
 pack .slb -padx 10 -pady 10 -fill both -expand yes
 .slb insert end {Hello {Out There} World} </pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>scrolledlistbox, listbox, widget</p>
