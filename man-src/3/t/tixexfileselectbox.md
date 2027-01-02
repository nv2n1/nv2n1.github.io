---
title: "tixExFileSelectBox(3)"
name: "tixexfileselectbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixexfileselectbox/"
description: "tixExFileSelectBox – Create and manipulate tixExFileSelectBox widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixExFileSelectBox - Create and manipulate tixExFileSelectBox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixExFileSelectBox pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixExFileSelectBox</b> class does not have a super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>TixExFileSelectBox</b> supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browseCmd</i>] Specifies a command to call whenever the user browses on a filename in the file listbox (usually by single-clicking on the filename). The command is called with one argument, the complete pathname of the file. [<b>-command</b> <i>command</i>] Specifies the command to be called when the user chooses on a filename the file listbox (usually by double-clicking on the filename). The command is called with one argument, the complete pathname of the file. [<b>-dialog</b> <i>dialog</i>] Specifies a dialog box which contains this ExFileSelectBox widget. The dialog box must be a widget of the class TixShell or its descendant classes. <i>This is an internal option and should not be used</i> <i>by application programmers.</i> [<b>-dircmd</b> <i>dircmd</i>] Specifies the TCL command to be called when a file listing is needed for a particular directory. If this option is not specified, by default the ExFileSelectBox widget will attempt to read the directory as a Unix directory. On special occasions, the application programmer may want to supply a special method for reading directories: for example, when he needs to list remote files. In this case, the <b>-dircmd</b> option can be used. The specified command accepts three arguments: the first is the name of the directory to be listed; the second is a list of file patterns, the third is a Boolean value indicating whether hidden files should be listed. This command returns a list of names of the files of this directory which match with the file patterns.</p>

<pre>Name:		<b>directory</b>
Class:		<b>Directory</b>
Switch:		<b>-directory</b>
Alias:		<b>-dir</b></pre>
<dl> 
 
<dd>Specifies the current directory whose files and sub-directories are displayed in the ExFileSelectBox. [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the ExFileSelectBox widget changes. [<b>-filetypes</b> <i>fileTypes</i>] Specifies the file types that can be selected from the &quot;List Files of Type:&quot; ComboBox subwidget. The value of this option must be a TCL list; each item of this list must in turn be a list of two elements. The first element is a list of file patterns. The second element is a string that describe these file patterns. For example: <pre>    tixExFileSelectBox .box -filetypes  {
        {{*}	{All files}}
        {{*.txt}	{Text files}}
        {{*.c *.h}	{C source files}}
    }</pre> [<b>-showhidden</b> <i>showHidden</i>] Specifies whether hidden directories should be shown. By default, a directory name starting with a period &quot;.&quot; is considered as a hidden directory. [<b>-pattern</b> <i>pattern</i>] Specifies whether the file pattern(s) to match with the files in the current directory. One or more file patterns can be given at the same time. For example, {*.c *.h} will match all files that have either the &quot;.h&quot; or &quot;.c&quot; extensions.</dd>
</dl>

<pre>Name:		<b>value</b>
Class:		<b>Value</b>
Switch:		<b>-value</b>
Alias:		<b>-selection</b></pre>
<dl> 
 
<dd>Specifies the name of the filename currently selected by the user.</dd>
</dl> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>cancel</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The button widget with the &quot;Cancel&quot; label.</dd>
</dl>

<pre>Name:		<b>dir</b>
Class:		<b>TixComboBox</b></pre>
<dl> 
 
<dd>The ComboBox subwidget under the &quot;Directories&quot; heading.</dd>
</dl>

<pre>Name:		<b>dirlist</b>
Class:		<b>TixDirList</b></pre>
<dl> 
 
<dd>The DirList subwidget that shows the hierarchical list of directories.</dd>
</dl>

<pre>Name:		<b>file</b>
Class:		<b>TixComboBox</b></pre>
<dl> 
 
<dd>The ComboBox subwidget under the &quot;Files&quot; heading.</dd>
</dl>

<pre>Name:		<b>filelist</b>
Class:		<b>TixScrolledListBox</b></pre>
<dl> 
 
<dd>The ScrolledListBox subwidget that shows the list of filenames.</dd>
</dl>

<pre>Name:		<b>hidden</b>
Class:		<b>Checkbutton</b></pre>
<dl> 
 
<dd>The checkbutton widget with the &quot;Show Hidden Files&quot; label.</dd>
</dl>

<pre>Name:		<b>ok</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The button widget with the &quot;OK&quot; label.</dd>
</dl>

<pre>Name:		<b>types</b>
Class:		<b>TixComboBox</b></pre>
<dl> 
 
<dd>The ComboBox subwidget under the &quot;List Files of Type&quot; heading.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixExFileSelectBox</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a ExFileSelectBox widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ExFileSelectBox such as its cursor and relief.</p>
<p>The ExFileSelectBox widget is usually embedded in a tixExFileSelectDialog widget. It provides an convenient method for the user to select files. The style of the ExFileSelectBox widget is very similar to the standard file dialog in MS Windows 3.1.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixExFileSelectBox</b> command creates a new Tcl command whose name is the same as the path name of the ExFileSelectBox's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ExFileSelectBox widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ExFileSelectBox widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixExFileSelectBox</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixExFileSelectBox</b> command.</dd> 
<dt><i>pathName </i><b>filter</b></dt> 
<dd>Forces the ExFileSelectBox widget to re-filter all the filenames according to the <b>-pattern</b> option.</dd> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Forces the ExFileSelectBox widget to perform actions as if the user has pressed the &quot;OK&quot; button.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
