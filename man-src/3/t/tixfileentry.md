---
title: "tixFileEntry(3)"
name: "tixfileentry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixfileentry/"
description: "tixFileEntry – Create and manipulate tixFileEntry widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixFileEntry - Create and manipulate tixFileEntry widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixFileEntry pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixFileEntry</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The FileEntry widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-activatecmd</b> <i>activateCmd</i>] Specifies the command to be called when the user activates the <b>button</b> subwidget. This command is called before the file dialog is popped up and can be used to customize the file dialog (which may be shared by several FileEnt widget). [<b>-command</b> <i>command</i>] Specifies the command to be called when the <b>-value</b> option of the FileEntry is changed. This usually happens when the user inputs a filename into the entry subwidget and hits the &lt;Return&gt; key. The command will be called with one arguments -- the new value of the FileEntry widget. [<b>-dialogtype</b> <i>dialogType</i>] Specifies which type of file selection dialog should be popped up when the user invokes the <b>button</b> subwidget. Currently the following values are valid: <b>tixFileSelectDialog</b>, <b>tixExFileSelectDialog</b>, <b>tk_getOpenFile</b>, <b>tk_getSaveFile</b> or <b>tk_chooseDirectory</b>. [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the FileEntry widget changes. [<b>-disableforeground</b> <i>disableForeground</i>] The foreground color to use for of the entry subwidget when the FileEntry widget is disabled. [<b>-filebitmap</b> <i>fileBitmap</i>] Specifies the bitmap to display in side the <b>button</b> subwidget. [<b>-label</b> <i>label</i>] Specifies the string to display as the label of this FileEntry widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the entry subwidget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>. [<b>-selectmode</b> <i>selectMode</i>] Specifies how the FileEntry widget should react to &lt;KeyPress&gt; events. When set to &quot;immediate&quot;, any user keyboard inputs will immediately change the <b>-value</b> option. When set to &quot;normal&quot;, the user keyboard inputs will be copied to the <b>-value</b> option only if the &lt;Return&gt; key is pressed or the keyboard focus is changed. The use of the immediate mode is discouraged. For effective use of the FileEntry widget, one should use the normal mode together with the <b>update</b> widget command (see below). [<b>-state</b> <i>state</i>] Specifies the whether the FileEntry widget is normal or disabled. Only the values &quot;normal&quot; and &quot;disabled&quot; are recognized. [<b>-validatecmd</b> <i>validateCmd</i>] Specifies a TCL command to be called when the -value of the FileEntry widget is about to change. This command is called with one parameter -- the new <b>-value</b> entered by the user. This command is to validate this new value by returning a value it deems valid. [<b>-value</b> <i>value</i>] Specifies the value of the FileEntry. [<b>-variable</b> <i>variable</i>] Specifies the global variable in which the value of the FileEntry should be stored. The value of the FileEntry will be automatically updated when this variable is changed.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>button</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The button subwidget next to the entry subwidget.</dd>
</dl>

<pre>Name:		<b>entry</b>
Class:		<b>Entry</b></pre>
<dl> 
 
<dd>The entry subwidget in which the user can type in a filename.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixFileEntry</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a FileEntry widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the FileEntry such as its cursor and relief.</p>
<p>The FileEntry widget can be used to input a filename. The user can type in the filename manually. Alternatively, the user can press the button widget that sits next to the entry, which will bring up a file selection dialog of the type specified by the <b>-dialogtype</b> option.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixFileEntry</b> command creates a new Tcl command whose name is the same as the path name of the FileEntry's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the FileEntry widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for FileEntry widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixFileEntry</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixFileEntry</b> command.</dd> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Forces the FileEntry widget to act as if the user has pressed the &lt;return&gt; key inside the entry subwidget.</dd> 
<dt><i>pathName </i><b>filedialog</b> <i>?args?</i></dt> 
<dd>When no additional arguments are given, this command returns the pathname of the file dialog box associated with this FileEnt widget. When additional arguments are given, the widget command of the file dialog will be called with these arguments.</dd> 
<dt><i>pathName </i><b>subwidget </b><i>name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. When options are given, the widget command of the specified subwidget will be called with these options.</dd> 
<dt><i>pathName </i><b>update</b></dt> 
<dd>If the user has modified the entry using keyboard inputs, the update command will <b>update</b> the <b>-value</b> of this FileEntry widget. When the FileEntry widget's <b>-selectmode</b> option is set to &quot;normal&quot;, one should call the <b>update</b> command on this widget before examining its <b>-value</b> option. This command has no effect in if the <b>-selectmode</b> option is set to &quot;immediate&quot;.</dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
