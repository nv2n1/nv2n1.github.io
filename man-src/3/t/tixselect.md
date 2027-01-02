---
title: "tixSelect(3)"
name: "tixselect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixselect/"
description: "tixSelect – Create and manipulate tixSelect widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixSelect - Create and manipulate tixSelect widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixSelect pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixSelect</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The Select widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-allowzero</b> <i>allowZero</i>] A boolean value that specifies whether the selection can be empty. When set to false, at least one button subwidget must be selected at any time.</p>
<p><b>Note</b>: When the Select widget is first constructed, the default selection is always empty, even if <b>-allowzero</b> is set to <b>false</b>. [<b>-buttontype</b> <i>buttonType</i>] The type of buttons to be used as subwidgets inside the Select widget. By default, the standard Tk <b>button</b> widget class is used. [<b>-command</b> <i>command</i>] Specifies the TCL command to be executed when the <b>-value</b> of the Select widget is changed. This command will be invoked with two arguments. The first is the name of the button subwidget that has toggled. The second is a boolean value indicating whether the button subwidget is selected. This command is executed only when the <b>-disableCallback</b> option is set to false. [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the Select widget changes.</p>

<pre>Name:		<b>orientation</b>
Class:		<b>Orientation</b>
Switch:		<b>-orientation</b>
Alias:		<b>-orient</b></pre>
<dl> 
 
<dd>Specifies the orientation of the button subwidgets. Only the values <b>horizontal</b> and <b>vertical</b> are recognized. This is a <i>static option</i> and it can only be assigned during the creation of the widget. [<b>-label</b> <i>label</i>] Specifies the string to display as the label of this Select widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the Select widget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>. [<b>-padx</b> <i>padX</i>] Specifies the horizontal padding between two neighboring button subwidgets. This is a <i>static option</i> and it can only be assigned during the creation of the widget. [<b>-padx</b> <i>padY</i>] Specifies the vertical padding between two neighboring button subwidgets. This is a <i>static option</i> and it can only be assigned during the creation of the widget. [<b>-radio</b> <i>radio</i>] A boolean value that specifies whether the Select widget should act as a radio-box. When set to true, at most one button subwidget can be selected at any time. This is a <i>static option</i> and it can only be assigned during the creation of the widget. [<b>-selectedbg</b> <i>selectedBg</i>] Specifies the background color of all the selected button subwidgets. [<b>-state</b> <i>state</i>] Specifies the state of all the buttons inside the Select widget. Only the values <b>normal</b> and <b>disabled</b> are recognized. When the state is set to <b>disabled</b>, all user actions on this Select widget are ignore. [<b>-validatecmd</b> <i>validateCmd</i>] Specifies a TCL command to be called when the -value of the Select widget is about to change. This command is called with one parameter -- the new <b>-value</b> entered by the user. This command is to validate this new value by returning a value it deems valid. [<b>-value</b> <i>value</i>] The value of a Select widget is a list of the names of the button subwidgets that have been selected by the user. <p>When you assign the value of a Select widget using the &quot;config -value&quot; widget command, the TCL command specified by the <b>-command</b> option will be invoked if some button subwidgets are toggled. [<b>-variable</b> <i>variable</i>] Specifies the global variable in which the value of the Select widget should be stored. The value of a Select widget is stored as a list of the names of the button subwidgets that have been selected by the user. The value of the Select widget will be automatically updated when this variable is changed.</p> </dd>
</dl> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>label</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The label subwidget.</dd>
</dl>
<p>In addition, all the button subwidgets created as a result of the <b>add</b> widget command can be accessed by the <b>subwidget</b> command. They are identified by the <i>buttonName</i> parameter to the <b>add</b> widget command. Here is an example:</p>
<p>set s [tixSelect .s] pack $s $s add eat -text Eat $s add sleep -text Sleep $s subwidget eat config -fg green $s subwidget sleep config -fg red</p> <h2>DESCRIPTION</h2>
<p>The <b>tixSelect</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a Select widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Select widget such as its cursor and relief.</p>
<p>The Select widget is a container of button subwidgets. It can be used to provide radio-box or check-box style of selection options for the user.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixSelect</b> command creates a new Tcl command whose name is the same as the path name of the Select widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the Select widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for Select widgets:</p><dl> 
<dt><i>pathName </i><b>add</b><i> buttonName </i>?<i>option value ... </i>?</dt> 
<dd>Adds a new button subwidget with the name <i>buttonName</i> into the Select widget. Additional configuration options can be given to configure the new button subwidget.</dd> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixSelect</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixSelect</b> command.</dd> 
<dt><i>pathName </i><b>invoke</b><i> buttonName</i></dt> 
<dd>Invokes the button subwidget with the name <i>buttonName</i>.</dd> 
<dt><i>pathName </i><b>subwidget</b><i> name ?args?</i></dt> 
<dd>When no options are given, returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>BINDINGS</h2>
<p>When the user presses the left mouse button over the a button subwidget, it will be toggled and the <b>-value</b> option of the tixSelect widget will be changed.</p> <h2>EXAMPLE</h2>
<p>The following example creates a radio-box style iconbar for the user to choose one value among <b>eat</b>, <b>work</b> or <b>sleep</b>.</p>
<p>set s [tixSelect .s -radio true -allowzero false] $s add eat -bitmap [tix getbitmap eat] $s add work -bitmap [tix getbitmap work] $s add sleep -bitmap [tix getbitmap sleep]</p> <h2>KEYWORDS</h2>
<p>Tix(n), Container Widget</p>
