---
title: "tixLabelEntry(3)"
name: "tixlabelentry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixlabelentry/"
description: "tixLabelEntry – Create and manipulate tixLabelEntry widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixLabelEntry - Create and manipulate tixLabelEntry widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixLabelEntry pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixLabelEntry</b> class is derived from the <b>TixLabelWidget</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The LabelEntry widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-disableforeground</b> <i>disableForeground</i>] The foreground color to use for of the entry subwidget when the LabelEntry widget is disabled. [<b>-label</b> <i>label</i>] Specifies the string to display as the label of this LabelEntry widget. [<b>-labelside</b> <i>labelSide</i>] Specifies where the label should be displayed relative to the entry subwidget. Valid options are: <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>none</b> or <b>acrosstop</b>. [<b>-state</b> <i>state</i>] Specifies the whether the LabelEntry widget is normal or disabled. Only the values &quot;normal&quot; and &quot;disabled&quot; are recognized.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>label</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The label subwidget.</dd>
</dl>

<pre>Name:		<b>entry</b>
Class:		<b>Entry</b></pre>
<dl> 
 
<dd>The entry subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixLabelEntry</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a LabelEntry widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the LabelEntry such as its cursor and relief.</p>
<p>The LabelEntry widget packages an entry widget and a label into one mega widget. It can be used be used to simplify the creation of &quot;entry-form&quot; type of interface. In this kind of interface, one must create many entry widgets with label widgets next to them and describe the use of each of the entry widgets.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixLabelEntry</b> command creates a new Tcl command whose name is the same as the path name of the LabelEntry's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the LabelEntry widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for LabelEntry widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixLabelEntry</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixLabelEntry</b> command.</dd> 
<dt><i>pathName </i><b>subwidget </b><i>name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
