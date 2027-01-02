---
title: "tixControl(3)"
name: "tixcontrol"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixcontrol/"
description: "tixControl – Create and manipulate tixControl widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixControl - Create and manipulate tixControl widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixControl pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixControl</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The Control widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-allowempty</b> <i>allowEmpty</i>] Specifies whether the Control widget should allow the empty string as a valid input. [<b>-autorepeat</b> <i>autorepeat</i>] Specifies whether the Control widget should have autorepeat behavior. If set to be &quot;true&quot;, the value of the Control widget will be automatically incremented or decremented when the user holds down the mouse button over the arrow buttons. Only values &quot;true&quot; and &quot;false&quot; will be recognized. [<b>-command</b> <i>command</i>] Specifies the command to be called when the <b>-value</b> option of the Control widget is changed. The command will be called with one arguments -- the new value of the Control widget. [<b>-decrcmd</b> <i>decrCmd</i>] Specifies a TCL command to be called when the the user presses the down-arrow button subwidget. This command is called with one parameter -- the current <b>-value</b> of this Control widget. This command is to decrement this value by one step, according to its own definition of &quot;decrement&quot;, and return the decremented value, which will be stored in the <b>-value</b> of this Control widget. [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the Control widget changes. [<b>-disableforeground</b> <i>disableForeground</i>] The foreground color to use for of the entry subwidget when the Control widget is disabled. [<b>-incrcmd</b> <i>incrCmd</i>] Specifies a TCL command to be called when the the user presses the up-arrow button subwidget. This command is called with one parameter -- the current <b>-value</b> of this Control widget. This command is to increment this value by one step, according to its own definition of &quot;increment&quot;, and return the incremented value, which will be stored in the <b>-value</b> of this Control widget. [<b>-initwait</b> <i>initwait</i>] Specifies how long the Control widget should wait initially before it starts to automatically increment or decrement its value in the autorepeat mode. In milliseconds. [<b>-integer</b> <i>integer</i>] A Boolean value specifying whether only integer numbers are accepted. [<b>-label</b> <i>label</i>] Specifies the string to display as the label of this Control widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the entry subwidget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>.</p>

<pre>Name:		<b>max</b>
Class:		<b>Max</b>
Switch:		<b>-max</b>
Alias:		<b>-ulimit</b></pre>
<dl> 
 
<dd>Specifies the upper limit of the value of the Control widget. When set to empty string, the Control widget has no upper limit.</dd>
</dl>

<pre>Name:		<b>min</b>
Class:		<b>Min</b>
Switch:		<b>-min</b>
Alias:		<b>-llimit</b></pre>
<dl> 
 
<dd>Specifies the lower limit of the value of the Control widget.When set to empty string, the Control widget has no lower limit. [<b>-repeatrate</b> <i>repeatRate</i>] Specifies how often the value of the Control widget should be incremented or decremented when it is in the autorepeat mode. In milliseconds. [<b>-selectmode</b> <i>selectMode</i>] Specifies how the Control widget should react to &lt;KeyPress&gt; events. When set to &quot;immediate&quot;, any user keyboard inputs will immediately change the <b>-value</b> option. When set to &quot;normal&quot;, the user keyboard inputs will be copied to the <b>-value</b> option only if the &lt;Return&gt; key is pressed or the keyboard focus is changed. The use of the immediate mode is discouraged. For effective use of the Control widget, one should use the normal mode together with the <b>update</b> widget command (see below). [<b>-state</b> <i>state</i>] Specifies the whether the Control widget is normal or disabled. Only the values &quot;normal&quot; and &quot;disabled&quot; are recognized. [<b>-step</b> <i>step</i>] Specifies by how much the value of the Control widget should be incremented or decrmented when the user press the arrow buttons. [<b>-validatecmd</b> <i>validateCmd</i>] Specifies a TCL command to be called when the -value of the Control widget is about to change. This command is called with one parameter -- the new <b>-value</b> entered by the user. This command is to validate this new value by returning a value it deems valid. [<b>-value</b> <i>value</i>] Specifies the value of the Control widget. [<b>-variable</b> <i>variable</i>] Specifies the global variable in which the value of the Control widget should be stored. The value of the Control widget will be automatically updated when this variable is changed.</dd>
</dl> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>decr</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The down arrow button.</dd>
</dl>

<pre>Name:		<b>entry</b>
Class:		<b>Entry</b></pre>
<dl> 
 
<dd>The entry that shows the value of this Control widget.</dd>
</dl>

<pre>Name:		<b>incr</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The up arrow button.</dd>
</dl>

<pre>Name:		<b>label</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The label subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixControl</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a Control widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Control widget such as its cursor and relief.</p>
<p>The Control widget is also known as the <b>SpinBox</b> widget. It is generally used to control a value. The user can adjust the value by pressing the two arrow buttons or by entering the value directly into the entry. The new value will be checked against the user-defined upper and lower limits.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixControl</b> command creates a new Tcl command whose name is the same as the path name of the Control widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the Control widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for Control widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixControl</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixControl</b> command.</dd> 
<dt><i>pathName </i><b>decr</b></dt> 
<dd>Decrements the value of the Control widget by the step specified by the <i>-step</i> option.</dd> 
<dt><i>pathName </i><b>incr</b></dt> 
<dd>Increments the value of the Control widget by the step specified by the <i>-step</i> option.</dd> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Causes the command specified by the <i>-command</i> option to be invoked.</dd> 
<dt><i>pathName </i><b>update</b></dt> 
<dd>If the user has modified the entry using keyboard inputs, the update command will <b>update</b> the <b>-value</b> of this Control widget. When the Control widget's <b>-selectmode</b> option is set to &quot;normal&quot;, one should call the <b>update</b> command on this widget before examining its <b>-value</b> option. This command has no effect in if the <b>-selectmode</b> option is set to &quot;immediate&quot;.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>BINDINGS</h2>
<p>When the user presses the up/down arrow buttons (or press the &lt;Up&gt; and &lt;Down&gt; arrow keys on the keyboard), the value of the tixControl widget is adjusted according to the <b>-validatecmd</b>, <b>-incrcmd</b>, <b>-decrcmd</b>, <b>-step</b>, <b>-max</b> and <b>-min</b> options.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
