---
title: "iwidgets_selectionbox(3)"
name: "iwidgets_selectionbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_selectionbox/"
description: "iwidgets::selectionbox – Create and manipulate a selection box widget"
---

<p>iwidgets::selectionbox – Create and manipulate a selection box widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::selectionbox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Selectionbox</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background         borderWidth     cursor</b>
<b>exportSelection   foreground         highlightColor  highlightThickness</b>
<b>insertBackground  insertBorderWidth  insertOffTime   insertOnTime</b>
<b>insertWidth       relief             repeatDelay     repeatInterval</b>
<b>selectBackground  selectBorderWidth  selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;entryfield&quot; widget class manual entry for details on the above associated options.</p>

<pre><b>labelFont</b>	<b>labelMargin</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget class manual entry for details on the above associated options.</p>

<pre><b>dblClickCommand</b>	<b>hscrollMode</b>	<b>sbWidth</b>	<b>scrollMargin</b>
<b>textBackground</b>	<b>textFont</b>	<b>vscrollMode</b></pre>
<p>See the &quot;scrolledlistbox&quot; widget class manual entry for details on the above associated options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>childSitePos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-childsitepos</b></pre>
<dl> 
 
<dd>Specifies the position of the child site in the selection box: <b>n</b>, <b>s</b>, <b>e</b>, <b>w</b>, or <b></b>. The default is center</dd>
</dl>

<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the selection box. The value may be specified in any of the forms acceptable to Tk_GetPixels. The default is 320 pixels.</dd>
</dl>

<pre>Name:	<b>itemsCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-itemscommand</b></pre>
<dl> 
 
<dd>Specifies a command to be evaluated following selection of an item.</dd>
</dl>

<pre>Name:	<b>itemsLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-itemslabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the items list. The default is &quot;List&quot;.</dd>
</dl>

<pre>Name:	<b>itemsLabelPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-itemslabelpos</b></pre>
<dl> 
 
<dd>Specifies the position of the label along the side of the items list: <b>n</b>, <b>ne</b>, <b>e</b>, <b>se</b>, <b>s</b>, <b>sw</b>, <b>w</b>, or <b>nw</b>. The default is nw.</dd>
</dl>

<pre>Name:	<b>itemsOn</b>
Class:	<b>ItemsOn</b>
Command-Line Switch:	<b>-itemson</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the items list in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>margin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-margin</b></pre>
<dl> 
 
<dd>Specifies distance between the items list and selection entry in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 7 pixels.</dd>
</dl>

<pre>Name:	<b>selectionCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-selectioncommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl procedure to be associated with a return key press event in the selection entry field.</dd>
</dl>

<pre>Name:	<b>selectionLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-selectionlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the selection entry field. The default is &quot;Selection&quot;.</dd>
</dl>

<pre>Name:	<b>selectionLabelPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-selectionlabelpos</b></pre>
<dl> 
 
<dd>Specifies the position of the label along the side of the selection: <b>n</b>, <b>ne</b>, <b>e</b>, <b>se</b>, <b>s</b>, <b>sw</b>, <b>w</b>, or <b>nw</b>. The default is nw.</dd>
</dl>

<pre>Name:	<b>selectionOn</b>
Class:	<b>SelectionOn</b>
Command-Line Switch:	<b>-selectionon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the selection entry in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the selection box. The value may be specified in any of the forms acceptable to Tk_GetPixels. The default is 260 pixels.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::selectionbox</b> command creates a scrolled list of items and a selection entry field. The user may choose any of the items displayed in the scrolled list of alternatives and the selection field will be filled with the choice. The user is also free to enter a new value in the selection entry field. Both the list and entry areas have labels. A child site is also provided in which the user may create other widgets to be used in conjunction with the selection box.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::selectionbox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</p>
 <h2>ASSOCIATED METHODS</h2>
<pre><b>curselection</b>	<b>delete</b>	<b>index</b>	<b>nearest</b>
<b>scan</b>	<b>selection</b>	<b>size</b></pre>
<p>See the &quot;listbox&quot; widget class manual entry for details on the associated methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::selectionbox</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Returns the child site widget path name.</dd> 
<dt><i>pathName </i><b>clear</b> <i>component</i></dt> 
<dd>Delete the contents of either the selection entry widget or items list. The <i>component</i> argument may be either <b>items</b> or <b>selection</b>.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::selectionbox</b> command.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the current value of the selection entry widget.</dd> 
<dt><i>pathName </i><b>insert</b> <i>component</i> <i>args</i></dt> 
<dd>Insert element(s) into either the selection entry widget or items list. The <i>component</i> argument may be either <b>items</b> or <b>selection</b>. The <i>args</i> follow the rules of either an entry or list widget depending on the <i>component</i> value.</dd> 
<dt><i>pathName </i><b>selectitem</b></dt> 
<dd>Replace the selection entry field contents with the currently selected items value.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>childsite</b>
Class:	<b>Frame</b></pre>
<dl> 
 
<dd>The childsite component is the user child site for the selection box. See the &quot;frame&quot; widget manual entry for details on the childsite component item.</dd>
</dl>

<pre>Name:	<b>items</b>
Class:	<b>Scrolledlistbox</b></pre>
<dl> 
 
<dd>The items component provides the scrolled list box of items for the selection box. See the &quot;scrolledlistbox&quot; widget manual entry for details on the items component item.</dd>
</dl>

<pre>Name:	<b>selection</b>
Class:	<b>Entryfield</b></pre>
<dl> 
 
<dd>The selection component provides the entry field in the selection box for display of the selected item in the items component. See the &quot;entryfield&quot; widget manual entry for details on the selection component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 option add *textBackground white
 iwidgets::selectionbox .sb -items {Hello {Out There} World}
 pack .sb -padx 10 -pady 10 -fill both -expand yes 
 set cs [label [.sb childsite].label -text &quot;Child Site&quot;]
 pack $cs -fill x -padx 10 -pady 10
 .sb insert items 2 {Cruel Cruel}
 .sb selection set 1</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>selectionbox, widget</p>
