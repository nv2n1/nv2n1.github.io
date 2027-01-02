---
title: "tixExFileSelectDialog(3)"
name: "tixexfileselectdialog"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixexfileselectdialog/"
description: "tixExFileSelectDialog – Create and manipulate tixExFileSelectDialog widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixExFileSelectDialog - Create and manipulate tixExFileSelectDialog widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixExFileSelectDialog pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixExFileSelectDialog</b> class does not have a super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>TixExFileSelectDialog</b> supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-command</b> <i>command</i>] Specifies the command to be called when the user chooses on a filename (usually by selecting the filename and clicking on the &quot;OK&quot; button&quot;). The command is called with one argument, the complete pathname of the file.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>fsbox</b>
Class:		<b>TixExFileSelectBox</b></pre>
<dl> 
 
<dd>The ExFileSelectBox subwidget embedded inside the ExFileSelectDialog.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixExFileSelectDialog</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a ExFileSelectDialog widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ExFileSelectDialog such as its cursor and relief.</p>
<p>The ExFileSelectDialog widget provides an convenient method for the user to select files. The style of the ExFileSelectDialog widget is very similar to the standard file dialog in MS Windows 3.1.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixExFileSelectDialog</b> command creates a new Tcl command whose name is the same as the path name of the ExFileSelectDialog's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ExFileSelectDialog widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ExFileSelectDialog widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixExFileSelectDialog</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixExFileSelectDialog</b> command.</dd> 
<dt><i>pathName </i><b>popdown</b></dt> 
<dd>Withdraws the ExFileSelectDialog from the screen.</dd> 
<dt><i>pathName </i><b>popup</b></dt> 
<dd>Pops up the ExFileSelectDialog on the screen.</dd> 
<dt><i>pathName </i><b>subwidget </b><i>name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
