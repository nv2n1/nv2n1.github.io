---
title: "tixOptionMenu(3)"
name: "tixoptionmenu"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixoptionmenu/"
description: "tixOptionMenu – Create and manipulate tixOptionMenu widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixOptionMenu - Create and manipulate tixOptionMenu widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixOptionMenu pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixOptionMenu</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The OptionMenu widget supports all the standard Tix widget options. See the <b>Tix-Options(n)</b> manual entry for details on the standard Tix widget options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-command</b> <i>command</i>] Specifies the command to be called when the <b>-value</b> option of the OptionMenu is changed. The command will be called with one arguments -- the new value of the OptionMenu widget. [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the OptionMenu widget changes. [<b>-dynamicgeometry</b> <i>dynamicGeometry</i>] A boolean value indicating whether the size of the <b>menubutton</b> subwidget should change dynamically to match the width of the currently selected menu entry. If set to false (the default), the the size of the menubutton subwidget will be wide enough to display every menu entry fully and does not change when the user selects different entries. [<b>-label</b> <i>label</i>] Specifies the string to display as the label of this OptionMenu widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the entry subwidget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>. [<b>-state</b> <i>state</i>] Specifies the whether the OptionMenu widget is normal or disabled. Only the values &quot;normal&quot; and &quot;disabled&quot; are recognized. [<b>-value</b> <i>value</i>] Specifies the value of the OptionMenu. The value of the OptionMenu widget is the name of the item currently displayed by its <b>menubutton</b> subwidget. [<b>-variable</b> <i>variable</i>] Specifies the global variable in which the value of the OptionMenu should be stored. The value of the OptionMenu will be automatically updated when this variable is changed.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>menu</b>
Class:		<b>Menu</b></pre>
<dl> 
 
<dd>The menu subwidget, which is popped up when the user press the <b>menubutton</b> subwidget.</dd>
</dl>

<pre>Name:		<b>menubutton</b>
Class:		<b>Menubutton</b></pre>
<dl> 
 
<dd>The menubutton subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixOptionMenu</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a OptionMenu widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the OptionMenu such as its cursor and relief.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixOptionMenu</b> command creates a new Tcl command whose name is the same as the path name of the OptionMenu's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the OptionMenu widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for OptionMenu widgets:</p><dl> 
<dt><i>pathName </i><b>add</b> <i>type name </i>?<i>option value ...</i>?</dt> 
<dd>Adds a new item into the OptionMenu widget. <i>type</i> must be either <b>command</b> or <b>separator</b>. The <i>options</i> may be any of the valid options for the <b>command</b> or <b>separator</b> menu entry types for the TK <b>menu</b> widget class, except <b>-command</b>.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixOptionMenu</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixOptionMenu</b> command.</dd> 
<dt><i>pathName </i><b>delete</b> <i>name</i></dt> 
<dd>Deletes the menu entry identified by <i>name</i>.</dd> 
<dt><i>pathName </i><b>disable</b> <i>name</i></dt> 
<dd>Disables the menu entry identified by <i>name</i>.</dd> 
<dt><i>pathName </i><b>enable</b> <i>name</i></dt> 
<dd>Enables the menu entry identified by <i>name</i>.</dd> 
<dt><i>pathName </i><b>entrycget</b> <i>name option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> in the menu entry identified by <i>name</i>. <i>Option</i> may have any of the values accepted by the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>entryconfigure</b><i> name</i> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the menu entry identified by <i>name</i>. If no <i>option</i> is specified, returns a list describing all of the available options for the menu entry (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>entries</b></dt> 
<dd>Returns the names of all the entries currently in the OptionMenu widget.</dd> 
<dt><i>pathName </i><b>subwidget </b><i>name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
