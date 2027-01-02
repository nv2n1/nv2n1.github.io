---
title: "tixComboBox(3)"
name: "tixcombobox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixcombobox/"
description: "tixComboBox – Create and manipulate tixComboBox widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixComboBox - Create and manipulate tixComboBox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixComboBox pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixComboBox</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>TixComboBox</b> supports all the standard options of a frame widget. See the options(n) manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-anchor</b> <i>anchor</i>] Specifies how the string inside the entry subwidget should be aligned. Only the values &quot;w&quot; or &quot;e&quot; are allowed. When set the &quot;w&quot;, the entry is aligned to its beginning. When set to &quot;e&quot;, it is aligned to its end. [<b>-arrowbitmap</b> <i>arrowBitmap</i>] Specifies the bitmap to be used in the arrow button beside the entry widget. The default is an downward arrow bitmap in the file $tix_library/bitmaps/cbxarrow [<b>-browsecmd</b> <i>browseCmd</i>] Specifies the command to be called when the user browses through the listbox. This command can be used to provide instant feedback when the user examines items in the listbox before committing a choice. [<b>-command</b> <i>command</i>] Specifies the command to be called when the ComboBox is invoked or when the <b>-value</b> of the ComboBox is changed. [<b>-crossbitmap</b> <i>crossBitmap</i>] Specifies the bitmap to be used in the &quot;cross&quot; button to the left of the entry widget. The default is a bitmap in the file $tix_library/bitmaps/cross [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the ComboBox. changes. [<b>-disabledforeground</b> <i>disabledforeground</i>] Specifies the foreground color to be used when the ComboBox is disabled. [<b>-dropdown</b> <i>dropdown</i>] A Boolean value specifying the style of the ComboBox. When set to &quot;true&quot;, the listbox is only displayed temporarily when the arrow button is pressed. When set to &quot;false&quot;, the listbox is always displayed. [<b>-editable</b> <i>editable</i>] Specifies whether the user is allowed to type into the entry subwidget of the ComboBox. [<b>-fancy</b> <i>fancy</i>] A Boolean value specifying whether the cross and tick button subwidgets should be shown. [<b>-grab</b> <i>grab</i>] Specifies the pointer grabbing policy when the listbox is popped up. Only values &quot;global&quot;, &quot;local&quot; or &quot;none&quot; are allowed. By default global grab is used. However, when you are developing your application, you may want to use only local grabbing so that in the event of errors, your X display won't be locked up.</p>

<pre>Name:		<b>historyLimit</b>
Class:		<b>historyLimit</b>
Switch:		<b>-historylimit</b>
Alias:		<b>-histlimit</b></pre>
<dl> 
 
<dd>Specifies how many previous user inputs can be stored in the history list. [<b>-history</b> <i>history</i>] A Boolean value specifying whether previous user inputs should be stored in the history list. [<b>-label</b> <i>label</i>] Specifies the string to display as the label of this ComboBox widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the entry subwidget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>. [<b>-listcmd</b> <i>listCmd</i>] Specifies a TCL command to be called every time when the listbox pops up. This option allows you to fill up the listbox on-demand. This option is ignored when the listbox is not in the <b>dropdown</b> style. [<b>-listwidth</b> <i>listWidth</i>] If set, this option controls the width of the listbox subwidget when it is popped up. The option is ignored when the listbox is not in the <b>dropdown</b> style. [<b>-prunehistory</b> <i>prunehistory</i>] Specifies whether duplicated previous user inputs should be pruned from the the history list. Only Boolean values are allowed. [<b>-selection</b> <i>selection</i>] Contains the selection in the ComboBox (the string displayed in the entry subwidget). Depending on the <b>-selectmode</b>, the selection of a ComboBox may be different than its <b>-value</b>. [<b>-selection</b> <i>selection</i>] This option stores the temporary selection. When the user types in a text string inside the entry widget, that string is considered as a temporary input and is stored inside the <b>-selection</b> option. The <b>-value</b> option is updated only when the user presses the return key. [<b>-selectmode</b> <i>selectMode</i>] Specifies the how the combobox responds to the mouse button events in the listbox subwidget; can eithet be <b>&quot;browse&quot;</b> or <b>&quot;immediate&quot;</b>. The default <b>-selectmode</b> is &quot;browse&quot;. See the <b>BINDINGS</b> section below. [<b>-state</b> <i>state</i>] Specifies the whether the ComboBox is normal or disabled. Only the values &quot;normal&quot; and &quot;disabled&quot; are recognized. [<b>-tickbitmap</b> <i>tickBitmap</i>] Specifies the bitmap to be used in the &quot;tick&quot; button to the left of the entry widget. The default is a bitmap in the file $tix_library/bitmaps/tick [<b>-validatecmd</b> <i>validateCmd</i>] Specifies a TCL command to be called when the <b>-value</b> of the ComboBox is about to change. This command is called with one parameter -- the new <b>-value</b> entered by the user. This command is to validate this new value by returning a value it deems valid. [<b>-value</b> <i>value</i>] Specifies the string to be displayed in the entry subwidget of the ComboBox. When queried, the returned value is the last value selected by the user. When the <b>-value</b> option is changed as a result of the <b>config -value</b> widget command, the TCL command specified by the <b>-command</b> option is called. [<b>-variable</b> <i>variable</i>] Specifies the global variable in which the value of the ComboBox should be stored. The value of the ComboBox will be automatically updated when this variable is changed.</dd>
</dl> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>arrow</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The down arrow button.</dd>
</dl>

<pre>Name:		<b>cross</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The cross button. Available only when <b>-fancy</b> is set.</dd>
</dl>

<pre>Name:		<b>entry</b>
Class:		<b>Entry</b></pre>
<dl> 
 
<dd>The entry that shows the value of this <b>tixControl</b>.</dd>
</dl>

<pre>Name:		<b>label</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The label subwidget.</dd>
</dl>

<pre>Name:		<b>listbox</b>
Class:		<b>Listbox</b></pre>
<dl> 
 
<dd>The listbox that holds all the list entries.</dd>
</dl>

<pre>Name:		<b>slistbox</b>
Class:		<b>TixScrolledListBox</b></pre>
<dl> 
 
<dd>The scrolled-listbox that provides the scrollbars.</dd>
</dl>

<pre>Name:		<b>tick</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The tick button. Available only when <b>-fancy</b> is set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixComboBox</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a <b>tixComboBox</b> widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ComboBox such as its cursor and relief.</p>
<p>The Tix ComboBox widget is similar to the combo box control in MS Windows. The user can select a choice by either typing in the entry subwdget or selecting from the listbox subwidget.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixComboBox</b> command creates a new Tcl command whose name is the same as the path name of the ComboBox's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ComboBox widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ComboBox widgets:</p><dl> 
<dt><i>pathName </i><b>addhistory</b><i> string </i></dt> 
<dd>Add the string to the beinning of the listbox.</dd> 
<dt><i>pathName </i><b>appendhistory</b><i> string </i></dt> 
<dd>Append the string to the end of the listbox.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixComboBox</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixComboBox</b> command.</dd> 
<dt><i>pathName </i><b>flash </b><i>index string</i></dt> 
<dd>Flashes the ComboBox. <b>flash</b> is usually called by a <i>-command</i> procedure to acknowledge to the user that he has selected a value for the ComboBox.</dd> 
<dt><i>pathName </i><b>insert </b><i>index string</i></dt> 
<dd>Insert the <i> string</i> into the listbox at the specified index. <i>index</i> must be a valid listbox index.</dd> 
<dt><i>pathName </i><b>pick </b><i>index</i></dt> 
<dd>Set the (<i>index</i>)th item in the listbox to be the current value of the ComboBox. As a result, the <i>value</i> of the ComboBox is changed and the TCL command specified by the <i>-command</i> option will be called.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>BINDINGS</h2>
<dl> 
<dt>[1]</dt> 
<dd>If the <b>-selectmode</b> is &quot;immediate&quot;, when the user enters a keystroke, clicks on an item or drags the mouse pointer in the listbox, the <b>-value</b> of the ComboBox will be immediately set to this item and the <b>-command</b> procedure will be called.</dd> 
<dt>[2]</dt> 
<dd>If the <b>-selectmode</b> is &quot;browse&quot;, when the user enters a keystroke, clicks on an item or drags the mouse pointer in the listbox, the <b>-selection</b> of the ComboBox will be immediately set to the new content of the entry subwidget; also the <b>-browsecmd</b> procedure will be called. The <b>-value</b> option will be changed only when the user invokes the ComboBox (see [3] below). If the user presses the &lt;Escape&gt; key at any time, any new <b>-selection</b> will be ignored and the text inside the entry subwidget will be restored to the current <b>-value</b> of the ComboBox.</dd> 
<dt>[3]</dt> 
<dd>If the <b>-dropdown</b> option is true, the user can invoke the ComboBox by releasing the left mouse button over the desired item in the listbox. If the <b>-dropdown</b> option is false, the user can invoke the ComboBox by double-clicking over the desired item in the listbox. In both cases, the user can also invoke the listbox by pressing the &lt;Return&gt; or &lt;Tab&gt; key inside the entry subwidget, or switching the input focus to another widget inside the same toplevel widget</dd>
</dl> <h2>BUGS</h2>
<p>Starting from Tix vetsion 4.0, the default <b>-value</b> of the ComboBox is the empty string. If you want the ComboBox to show a string by default, you must configure its <b>-value</b> option explicitly.</p> <h2>KEYWORDS</h2>
<p>Tix(n), ComboBox(n), listbox(n)</p>
