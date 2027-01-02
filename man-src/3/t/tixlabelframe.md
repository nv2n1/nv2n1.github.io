---
title: "tixLabelFrame(3)"
name: "tixlabelframe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixlabelframe/"
description: "tixLabelFrame – Create and manipulate tixLabelFrame widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixLabelFrame - Create and manipulate tixLabelFrame widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixLabelFrame pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixLabelFrame</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The LabelFrame widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-label</b> <i>label</i>] Specifies the string to display as the label of this LabelFrame widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the entry subwidget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>. [<b>-padx</b> <i>padX</i>] Specifies the amount of the horizontal padding around the <b>frame</b> subwidget. Must be a valid non-negative integer number. [<b>-pady</b> <i>padY</i>] Specifies the amount of the vertical padding around the <b>frame</b> subwidget.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>frame</b>
Class:		<b>Frame</b></pre>
<dl> 
 
<dd>The frame subwidget.</dd>
</dl>

<pre>Name:		<b>label</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The label subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixLabelFrame</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a LabelFrame widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the LabelFrame such as its cursor and relief.</p> <h2>CREATING WIDGETS INSIDE A LABELFRAME</h2>
<p>The LabelFrame widget packages a frame widget and a label into one mega widget. To create widgets inside a LabelFrame widget, one must create the new widgets relative to the <b>frame</b> subwidget and manage them inside the <b>frame</b> subwidget. An error will be generated if one tries to create widgets as immediate children of the LabelFrame. For example: the following is correct code, which creates new widgets inside the frame subwidget:</p>
<p>tixLabelFrame .f set f [.f subwidget frame] button $f.b -text hi pack $f.b</p>
<p>The following example code is <i>incorrect</i> because it tries to create immediate children of the LabelFrame <b>.f</b>:</p>
<p>tixLabelFrame .f # wrong! button .f.b -text hi pack .f.b</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixLabelFrame</b> command creates a new Tcl command whose name is the same as the path name of the LabelFrame's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the LabelFrame widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for LabelFrame widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixLabelFrame</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixLabelFrame</b> command.</dd> 
<dt><i>pathName </i><b>subwidget </b><i>name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name.</dd>
</dl>
<p>When options are given, the widget command of the specified subwidget will be called with these options.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
