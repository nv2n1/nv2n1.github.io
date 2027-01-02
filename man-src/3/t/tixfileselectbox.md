---
title: "tixFileSelectBox(3)"
name: "tixfileselectbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixfileselectbox/"
description: "tixFileSelectBox – Create and manipulate Tix FileSelectBox widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixFileSelectBox - Create and manipulate Tix FileSelectBox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixFileSelectBox pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<p>The FileSelectBox widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browsecmd</i>] Specifies the command to execute when the user browses through the files. By default, if the <b>-browsecmd</b> is specified, the browse command will be executed when the user clicks on a filename in the <i>Files</i> listbox. [<b>-command</b> <i>command</i>] Specifies the command to execute when the FileSelectBox is invoked. This command is executed with one parameter : the filename selected by the user.</p>

<pre>Name:		<b>directory</b>
Class:		<b>Directory</b>
Switch:		<b>-directory</b>
Alias:		<b>-dir</b></pre>
<dl> 
 
<dd>Specifies the directory to look for files. By default this will be the current working directory of the program and will be changed as the user browses through the directories. [<b>-disablecallback</b> <i>disableCallback</i>] A boolean value indicating whether callbacks should be disabled. When set to true, the TCL command specified by the <b>-command</b> option is not executed when the <b>-value</b> of the ExFileSelectBox widget changes. [<b>-pattern</b> <i>pattern</i>] Specifies the matching pattern of the file names that should be listed in the <i>Files</i> listbox. For example &quot;*.c&quot; matches all the filenames that end with &quot;.c&quot;. If this option is set to the empty string, the default pattern &quot;*&quot; will be used.</dd>
</dl>

<pre>Name:		<b>value</b>
Class:		<b>Value</b>
Switch:		<b>-value</b>
Alias:		<b>-selection</b></pre>
<dl> 
 
<dd>Specifies the name of the filename currently selected by the user.</dd>
</dl> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>dirlist</b>
Class:		<b>TixScrolledListBox</b></pre>
<dl> 
 
<dd>The scrolled listbox that shows the directories.</dd>
</dl>

<pre>Name:		<b>filelist</b>
Class:		<b>TixScrolledListBox</b></pre>
<dl> 
 
<dd>The scrolled listbox that shows the files.</dd>
</dl>

<pre>Name:		<b>filter</b>
Class:		<b>TixComboBox</b></pre>
<dl> 
 
<dd>The ComboBox listbox that shows the filter string.</dd>
</dl>

<pre>Name:		<b>selection</b>
Class:		<b>TixComboBox</b></pre>
<dl> 
 
<dd>The ComboBox listbox that shows the file selection.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixFileSelectBox</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a FileSelectBox widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the FileSelectBox such as its cursor and relief.</p>
<p>The FileSelectBox is similar to the standard Motif(TM) file-selection box. It is generally used for the user to choose a file. FileSelectBox stores the files mostly recently selected into a ComboBox widget so that they can be quickly selected again. The <b>tixFileSelectDialog</b> widget is a combination of the FileSelectBox widget and a dialog widget.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>tixFileSelectBox</b> command creates a new Tcl command whose name is the same as the path name of the FileSelectBox's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the FileSelectBox widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for FileSelectBox widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixFileSelectBox</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixFileSelectBox</b> command.</dd> 
<dt><i>pathName </i><b>filter</b></dt> 
<dd>Updates the files listed in the FileSelectBox according to the filtering pattern specified in the <b>filter</b> subwidget.</dd> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Execute the command specified by the <b>-command</b> option with the filename stored in the <b>selection</b> subwidget.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>DEFAULT BINDINGS</h2>
<p>TIX automatically creates class bindings for FileSelectBoxes that give them the following default behavior:</p>
<dl> 
<dt>[1]</dt> 
<dd>Mouse button 1 in the <i>Directory</i> listbox will change the filter string to the selected directory.</dd> 
<dt>[2]</dt> 
<dd>Mouse button 1 in the <i>Files</i> listbox will change the filename that appears in the <i>Selection</i> entry. It will also trigger the <b>-browsecmd</b> if the option has been specified.</dd> 
<dt>[3]</dt> 
<dd>The current directory will be changed by (1) double clicking the <i>Directory</i> listbox or (2) invoking the <i>Filter</i> ComboBox. Please refer to the man page of <b>tixComboBox</b> for the default bindings of the ComboBoxes and how they can be invoked.</dd> 
<dt>[4]</dt> 
<dd>The command specified by the option -command will be invoked by (1) double clicking the <i>Files</i> listbox or (2) invoking <i>Selection</i> ComboBox.</dd>
</dl> <h2>KEYWORDS</h2>
<p>tixFileSelectBox, tixComboBox, tixFileSelectDialog, Tix(n),</p>
