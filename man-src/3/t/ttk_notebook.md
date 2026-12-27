---
title: "ttk_notebook(3)"
name: "ttk_notebook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_notebook/"
description: "ttk::notebook – Multi-paned container widget"
---

<p>ttk::notebook – Multi-paned container widget</p> <h2>SYNOPSIS</h2>
<pre><code>ttk::notebook pathname ?options...?
pathname add window ?options...?
pathname insert index window ?options...?
</code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::notebook</b> widget manages a collection of windows and displays a single one at a time. Each content window is associated with a <i>tab</i>, which the user may select to change the currently-displayed window.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-takefocus</b>
<b>-style</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>If present and greater than zero, specifies the desired height of the pane area (not including internal padding or tabs). Otherwise, the maximum height of all panes is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-padding</b>
Database Name:	<b>padding</b>
Database Class:	<b>Padding</b></pre>
<dl> 
 
<dd>Specifies the amount of extra space to add around the outside of the notebook. The padding is a list of up to four length specifications <i>left top right bottom</i>. If fewer than four elements are specified, <i>bottom</i> defaults to <i>top</i>, <i>right</i> defaults to <i>left</i>, and <i>top</i> defaults to <i>left</i>. In other words, a list of three numbers specify the left, vertical, and right padding; a list of two numbers specify the horizontal and the vertical padding; a single number specifies the same padding all the way around the widget.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>If present and greater than zero, specifies the desired width of the pane area (not including internal padding). Otherwise, the maximum width of all panes is used.</dd>
</dl> <h2>TAB OPTIONS</h2>
<p>The following options may be specified for individual notebook panes:</p>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Either <b>normal</b>, <b>disabled</b> or <b>hidden</b>. If <b>disabled</b>, then the tab is not selectable. If <b>hidden</b>, then the tab is not shown.</dd>
</dl>

<pre>Command-Line Name:	<b>-sticky</b>
Database Name:	<b>sticky</b>
Database Class:	<b>Sticky</b></pre>
<dl> 
 
<dd>Specifies how the content window is positioned within the pane area. Value is a string containing zero or more of the characters <b>n, s, e,</b> or <b>w</b>. Each letter refers to a side (north, south, east, or west) that the content window will “stick” to, as per the <b>grid</b> geometry manager.</dd>
</dl>

<pre>Command-Line Name:	<b>-padding</b>
Database Name:	<b>padding</b>
Database Class:	<b>Padding</b></pre>
<dl> 
 
<dd>Specifies the amount of extra space to add between the notebook and this pane. Syntax is the same as for the widget <b>-padding</b> option.</dd>
</dl>

<pre>Command-Line Name:	<b>-text</b>
Database Name:	<b>text</b>
Database Class:	<b>Text</b></pre>
<dl> 
 
<dd>Specifies a string to be displayed in the tab.</dd>
</dl>

<pre>Command-Line Name:	<b>-image</b>
Database Name:	<b>image</b>
Database Class:	<b>Image</b></pre>
<dl> 
 
<dd>Specifies an image to display in the tab. See <i>ttk_widget(3tk)</i> for details.</dd>
</dl>

<pre>Command-Line Name:	<b>-compound</b>
Database Name:	<b>compound</b>
Database Class:	<b>Compound</b></pre>
<dl> 
 
<dd>Specifies how to display the image relative to the text, in the case both <b>-text</b> and <b>-image</b> are present. See <i>label(3tk)</i> for legal values.</dd>
</dl>

<pre>Command-Line Name:	<b>-underline</b>
Database Name:	<b>underline</b>
Database Class:	<b>Underline</b></pre>
<dl> 
 
<dd>Specifies the integer index (0-based) of a character to underline in the text string. The underlined character is used for mnemonic activation if <b>ttk::notebook::enableTraversal</b> is called.</dd>
</dl> <h2>TAB IDENTIFIERS</h2>
<p>The <i>tabid</i> argument to the following commands may take any of the following forms:</p>
<ul> <li>An integer between zero and the number of tabs;</li> <li>The name of a content window;</li> <li>A positional specification of the form “@<i>x</i>,<i>y</i>”, which identifies the tab</li> <li>The literal string “<b>current</b>”, which identifies the currently-selected tab; or:</li> <li>The literal string “<b>end</b>”, which returns the number of tabs (only valid for “<i>pathname </i><b>index</b>”).</li>
</ul> <h2>WIDGET COMMAND</h2>
<dl> 
<dt><i>pathname </i><b>add </b><i>window</i> ?<i>options...</i>?</dt> 
<dd>Adds a new tab to the notebook. See <b>TAB OPTIONS</b> for the list of available <i>options</i>. If <i>window</i> is currently managed by the notebook but hidden, it is restored to its previous position.</dd> 
<dt><i>pathname </i><b>configure</b> ?<i>options</i>?</dt> 
<dd>See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>cget </b><i>option</i></dt> 
<dd>See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>forget </b><i>tabid</i></dt> 
<dd>Removes the tab specified by <i>tabid</i>, unmaps and unmanages the associated window.</dd> 
<dt><i>pathname </i><b>hide </b><i>tabid</i></dt> 
<dd>Hides the tab specified by <i>tabid</i>. The tab will not be displayed, but the associated window remains managed by the notebook and its configuration remembered. Hidden tabs may be restored with the <b>add</b> command.</dd> 
<dt><i>pathname </i><b>identify</b><i> component x y</i></dt> 
<dd>Returns the name of the element under the point given by <i>x</i> and <i>y</i>, or the empty string if no component is present at that location. The following subcommands are supported:</dd>
</dl> <dl> 
<dt><i>pathname </i><b>identify element</b> <i>x y</i></dt> 
<dd>Returns the name of the element at the specified location.</dd> 
<dt><i>pathname </i><b>identify tab</b> <i>x y</i></dt> 
<dd>Returns the index of the tab at the specified location.</dd>
</dl> <dl> 
<dt><i>pathname </i><b>index </b><i>tabid</i></dt> 
<dd>Returns the numeric index of the tab specified by <i>tabid</i>, or the total number of tabs if <i>tabid</i> is the string “<b>end</b>”.</dd> 
<dt><i>pathname </i><b>insert </b><i>pos subwindow options...</i></dt> 
<dd>Inserts a pane at the specified position. <i>pos</i> is either the string <b>end</b>, an integer index, or the name of a managed subwindow. If <i>subwindow</i> is already managed by the notebook, moves it to the specified position. See <b>TAB OPTIONS</b> for the list of available options.</dd> 
<dt><i>pathname </i><b>instate </b><i>statespec </i>?<i>script...</i>?</dt> 
<dd>See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>select</b> ?<i>tabid</i>?</dt> 
<dd>Selects the specified tab. The associated content window will be displayed, and the previously-selected window (if different) is unmapped. If <i>tabid</i> is omitted, returns the widget name of the currently selected pane.</dd> 
<dt><i>pathname </i><b>state</b> ?<i>statespec</i>?</dt> 
<dd>See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathname </i><b>tab </b><i>tabid</i> ?<i>-option </i>?<i>value ...</i></dt> 
<dd>Query or modify the options of the specific tab. If no <i>-option</i> is specified, returns a dictionary of the tab option values. If one <i>-option</i> is specified, returns the value of that <i>option</i>. Otherwise, sets the <i>-option</i>s to the corresponding <i>value</i>s. See <b>TAB OPTIONS</b> for the available options.</dd> 
<dt><i>pathname </i><b>tabs</b></dt> 
<dd>Returns the list of windows managed by the notebook, in the index order of their associated tabs.</dd>
</dl> <h2>KEYBOARD TRAVERSAL</h2>
<p>To enable keyboard traversal for a toplevel window containing a notebook widget <i>$nb</i>, call:</p> <pre>ttk::notebook::enableTraversal $nb</pre> <p>This will extend the bindings for the toplevel window containing the notebook as follows:</p>
<ul> <li><b>Control-Tab</b> selects the tab following the currently selected one.</li> <li><b>Control-Shift-Tab</b> selects the tab preceding the currently selected one.</li> <li><b>Alt-</b><i>K</i>, where <i>K</i> is the mnemonic (underlined) character of any tab, will select that tab.</li>
</ul>
<p>Multiple notebooks in a single toplevel may be enabled for traversal, including nested notebooks. However, notebook traversal only works properly if all panes are direct children of the notebook.</p> <h2>VIRTUAL EVENTS</h2>
<p>The notebook widget generates a <b>&lt;&lt;NotebookTabChanged&gt;&gt;</b> virtual event after a new tab is selected.</p> <h2>EXAMPLE</h2> <pre>pack [<b>ttk::notebook</b> .nb]
.nb add [frame .nb.f1] -text &quot;First tab&quot;
.nb add [frame .nb.f2] -text &quot;Second tab&quot;
.nb select .nb.f2
ttk::notebook::enableTraversal .nb</pre> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::notebook</b> is <b>TNotebook</b>. The tab has a class name of <b>TNotebook.Tab</b></p>
<p>Dynamic states: <b>active</b>, <b>disabled</b>, <b>selected</b>.</p>
<p><b>TNotebook</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-darkcolor</b> <i>color</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-lightcolor</b> <i>color</i> <br/> <b>-padding</b> <i>padding</i> <br/> <b>-tabmargins</b> <i>padding</i> <br/> <b>-tabposition</b> <i>position</i></p>
<p>Specifies the position of the tab row or column as a string of length 1 or 2. The first character indicates the side as <b>n</b>, <b>s</b>, <b>w</b>, or <b>e</b>, while the second character (if present) is the sticky bit (specified as <b>w</b>, <b>e</b>, <b>n</b>, or <b>s</b>) within the tab position. The default position is <b>n</b> for the <b>aqua</b> theme and <b>nw</b> for all the other built-in themes.</p><p><br/>
<b>-tabplacement</b> <i>placement</i></p><p>Specifies the placement (anchor) of the tabs within the tab row or column as a string of length 1 or 2. The first character indicates the side as <b>w</b>, <b>e</b>, <b>n</b>, or <b>s</b>, while the second character (if present) is the sticky bit (specified as <b>s</b>, <b>n</b>, <b>e</b>, or <b>w</b>) within the tab placement. For example, the tab placement <b>ws</b> means: attach the west (left) side of each tab to the previous one and align the south (bottom) edges with each other. Similarly, the tab placement <b>se</b> specifies to attach the south (bottom) side of each tab to the previous one and align the east (right) edges with each other. The default placement depends on the first character of the tab position: <b>ws</b> for <b>n*</b>, <b>wn</b> for <b>s*</b>, <b>ne</b> for <b>w*</b>, and <b>nw</b> for <b>e*</b>.</p><p><b>TNotebook.Tab</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-compound</b> <i>compound</i> <br/> <b>-expand</b> <i>padding</i></p>
<p>Defines how much the tab grows in size. Usually used with the <b>selected</b> dynamic state. <b>-tabmargins</b> should be set appropriately so that there is room for the tab growth. For example, the Ttk library file <b>vistaTheme.tcl</b> contains the lines</p>
<pre>ttk::style configure TNotebook -tabmargins {2 2 2 0}
ttk::style map TNotebook.Tab -expand {selected {2 2 2 2}}</pre>
<p>which are valid for the default value <b>nw</b> of the <b>-tabposition</b> style option. For a <b>ttk::notebook</b> style <b>nbStyle</b> defined by</p>
<pre>set nbStyle SW.TNotebook
ttk::style configure $nbStyle -tabposition sw</pre>
<p>you will have to adapt the above settings as follows:</p>
<pre>ttk::style configure $nbStyle -tabmargins {2 0 2 2}
ttk::style map $nbStyle.Tab -expand {selected {2 2 2 2}}</pre>
<p>The easiest way to do this is to invoke the library procedure <b>ttk::configureNotebookStyle</b> with <b>$nbStyle</b> as argument, after setting the style's <b>-tabposition</b> option.</p><p><b>-font</b> <i>font</i>
<br/>
<b>-foreground</b> <i>color</i>
<br/>
<b>-padding</b> <i>padding</i></p><p>Some themes use a different <i>padding</i> for the selected tab. For example, the Ttk library file <b>clamTheme.tcl</b> contains the lines</p>
<pre>ttk::style configure TNotebook.Tab -padding {6 2 6 2}
ttk::style map TNotebook.Tab -padding {selected {6 4 6 2}}</pre>
<p>which are valid for the default value <b>nw</b> of the <b>-tabposition</b> style option. For a <b>ttk::notebook</b> style having a different tab position you will have to adapt the above settings accordingly. Again, the easiest way to do this is to invoke the library procedure <b>ttk::configureNotebookStyle</b> with the style name as argument, after setting the style's <b>-tabposition</b> option.</p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), grid(3tk)</p> <h2>KEYWORDS</h2>
<p>pane, tab</p>
