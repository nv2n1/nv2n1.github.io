---
title: "tixDirList(3)"
name: "tixdirlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixdirlist/"
description: "tixDirList – Create and manipulate tixDirList widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixDirList - Create and manipulate tixDirList widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixDirList pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixDirList</b> class is derived from the <b>TixScrolledHList</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>TixDirList</b> supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browseCmd</i>] Specifies a command to call whenever the user browses on a directory (usually by single-clicking on the name of the directory). The command is called with one argument, the complete pathname of the directory. [<b>-command</b> <i>command</i>] Specifies the command to be called when the user activates on a directory (usually by double-clicking on the name of the directory). The command is called with one argument, the complete pathname of the directory. [<b>-dircmd</b> <i>dircmd</i>] Specifies the TCL command to be called when a directory listing is needed for a particular directory. If this option is not specified, by default the DirList widget will attempt to read the directory as a Unix directory. On special occasions, the application programmer may want to supply a special method for reading directories: for example, when he needs to list remote directories. In this case, the <b>-dircmd</b> option can be used. The specified command accepts two arguments: the first is the name of the directory to be listed; the second is a Boolean value indicating whether hidden sub-directories should be listed. This command returns a list of names of the sub-directories of this directory. For example:</p>
<p>proc read_dir {dir show_hidden} { <br/> if {$dir == &quot;C:\&quot;} { <br/> return {DOS NORTON WINDOWS} <br/> } else { <br/> return {} <br/> } } [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the DirList widget changes. [<b>-showhidden</b> <i>showHidden</i>] Specifies whether hidden directories should be shown. By default, a directory name starting with a period &quot;.&quot; is considered as a hidden directory. This rule can be overridden by supplying an alternative <b>-dircmd</b> option. [<b>-root</b> <i>root</i>] Specifies the name of the root directory. Usually this is <b>&quot;/&quot;</b> under Unix machines, but can be changed to <b>&quot;C:\&quot;</b> in DOS environments. [<b>-rootname</b> <i>rootName</i>] Specifies a text string to display at the root directory. If unspecified, the text string will be the same as the string specified by <b>-root</b>.</p>

<pre>Name:		<b>value</b>
Class:		<b>Value</b>
Switch:		<b>-value</b>
Alias:		<b>-directory</b></pre>
<dl> 
 
<dd>Specifies the name of the current directory to be displayed in the DirList widget.</dd>
</dl> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>hlist</b>
Class:		<b>TixHList</b></pre>
<dl> 
 
<dd>The hierarchical listbox that displays the directory listing.</dd>
</dl>

<pre>Name:		<b>hsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizontal scrollbar subwidget.</dd>
</dl>

<pre>Name:		<b>vsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertical scrollbar subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixDirList</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a DirList widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the DirList such as its cursor and relief.</p>
<p>The DirList widget displays a list view of a directory, its previous directories and its sub-directories. The user can choose one of the directories displayed in the list or change to another directory.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixDirList</b> command creates a new Tcl command whose name is the same as the path name of the DirList's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the DirList widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for DirList widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixDirList</b> command.</dd> 
<dt><i>pathName </i><b>chdir</b> <i>dir</i></dt> 
<dd>Change the current directory to <i>dir</i>.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixDirList</b> command.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>BINDINGS</h2>
<p>The mouse and keyboard bindings of the DirList widget are the same as the bindings of the HList widget.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
