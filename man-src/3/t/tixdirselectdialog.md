---
title: "tixDirSelectDialog(3)"
name: "tixdirselectdialog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixdirselectdialog/"
description: "tixDirSelectDialog – Create and manipulate directory selection dialogs."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixDirSelectDialog - Create and manipulate directory selection dialogs.</p> <h2>SYNOPSIS</h2>
<pre><code>tixDirSelectDialog pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>TixDirSelectDialog</b> supports all the standard options of a toplevel widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-command</b> <i>command</i>] Specifies the command to be called when the user selects a directory in the dialog box. The command is called with one extra argument, the complete pathname of the directory. If the user cancels the selection, this command is not called.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>dirbox</b>
Class:		<b>TixDirSelectBox</b></pre>
<dl> 
 
<dd>The DirSelectBox widget that consists of the main part of the dialog.</dd>
</dl>

<pre>Name:		<b>cancel</b>
Class:		<b>Button</b></pre>
<dl> 
 
<dd>The &quot;Cancel&quot; button.</dd>
</dl>

<pre>Name:		<b>ok</b>
Class:		<b>Buton</b></pre>
<dl> 
 
<dd>The &quot;OK&quot; button.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixDirSelectDialog</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a DirSelectDialog widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the DirSelectDialog such as its cursor and relief.</p>
<p>The DirSelectDialog widget presents the directories in the file system in a dialog window. The user can use this dialog window to navigate through the file system to select the desired directory.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixDirSelectDialog</b> command creates a new Tcl command whose name is the same as the path name of the DirSelectDialog's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the DirSelectDialog widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for DirSelectDialog widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixDirSelectDialog</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixDirSelectDialog</b> command.</dd> 
<dt><i>pathName </i><b>popup</b></dt> 
<dd>Pops up the DirSelectDialog widget on the screen.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>set dlg [tixDirSelectDialog .dlg -command SelectDir] $dlg popup</p>
<p>proc SelectDir {dir} { <br/> puts &quot;You have selected \&quot;$dir\&quot;&quot; }</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
