---
title: "tixBalloon(3)"
name: "tixballoon"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixballoon/"
description: "tixBalloon – Create and manipulate tixBalloon widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixBalloon - Create and manipulate tixBalloon widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixBalloon pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>tixBalloon</b> class is derived from the <b>TixShell</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The Balloon widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-initwait</b> <i>initWait</i>] In milliseconds. Specifies how long the balloon should wait before popping up in a widget. [<b>-state</b> <i>state</i>] Specifies the which help message to display when the mouse pointer enters a widget associated with this balloon. Valid options are <b>both</b>: display both the balloon message and the status bar message, <b>balloon</b>: display only the balloon message, <b>status</b>: display only the status bar message and <b>none</b>: display no messages. [<b>-statusbar</b> <i>statusBar</i>] Specifies the widget to use as the status bar of this balloon. This widget must have a &quot;-text&quot; option. Usually a label widget is used.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>label</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The label widget that shows the little arrow bitmap in the pop-up balloon window.</dd>
</dl>

<pre>Name:		<b>message</b>
Class:		<b>Label</b></pre>
<dl> 
 
<dd>The message widget that shows the descriptive message in the the pop-up balloon window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixBalloon</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a Balloon widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Balloon widget such as its cursor and relief.</p>
<p>The Balloon widget can be used to show popped-up messages that describe the functions of the widgets in an application. A Balloon widget can be bound to a number of widgets. When the user moves the cursor inside a widget to which a Balloon widget has been bound, a small pop-up window with a descriptive message will be shown on the screen.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixBalloon</b> command creates a new Tcl command whose name is the same as the path name of the Balloon widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the Balloon widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for Balloon widgets:</p><dl> 
<dt><i>pathName </i><b>bind</b> widget ?<i>option value ... </i>?</dt> 
<dd>Binds the Balloon widget to the <i>widget</i>. The messages to be shown can be passed as extra arguments to this command in <i>option</i> <i>value</i> pairs. Possible options: <b>-balloonmsg</b> specifies the string to show on the pop-up balloon window; <b>-statusmsg</b> specifies the string to show on the status bar; <b>-msg</b> specifies a string to show on both the balloon window and the stats bar window. When used together, the <b>-msg</b> option has a lower precedence than the <b>-balloonmsg</b> and <b>-statusmsg</b> options. <p>The <b>bind</b> command can also be used to change the messages after the initial bindings were set. Example:</p> </dd>
</dl>

<pre>	button .b
	tixBalloon .bal
	# Add balloon binding
	.bal bind .b -msg &quot;This is a button&quot;
	...
	# Change the balloon binding
	.bal bind .b -msg &quot;This is a useful button&quot;</pre>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixBalloon</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixBalloon</b> command.</dd> 
<dt><i>pathName </i><b>unbind</b><i> widget</i></dt> 
<dd>Cancels the Balloon widget's binding with <i>widget</i>.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>BINDINGS</h2>
<p>After a widget has be bound to a Balloon widget, when the user moves the cursor into this widget, the Balloon widget is activated: if the <b>-balloonmsg</b> option of this widget is set, the balloon window pops up; if the <b>-statusmsg</b> option of this widget is set, the message will be displayed in the status bar widget.</p>
<p>When the user moves the cursor out of the widget, the Balloon widget is de-activated: the balloon window is withdrawn and the status-bar message removed.</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
