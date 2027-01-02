---
title: "iwidgets_feedback(3)"
name: "iwidgets_feedback"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_feedback/"
description: "iwidgets::feedback – Create and manipulate a feedback widget to display feedback on the current status of an ongoing operation to the user."
---

<p>iwidgets::feedback – Create and manipulate a feedback widget to display feedback on the current status of an ongoing operation to the user.</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::feedback pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Feedback</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b> 	<b>foreground</b>	<b>highlightColor</b>
<b>highlightThickness</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>	<b>labelMargin</b>
<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b> 	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>barcolor</b>
Class:	<b>BarColor</b>
Command-Line Switch:	<b>-barcolor</b></pre>
<dl> 
 
<dd>Specifies the color of the status bar, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is DodgerBlue.</dd>
</dl>

<pre>Name:	<b>barheight</b>
Class:	<b>BarHeight</b>
Command-Line Switch:	<b>-barheight</b></pre>
<dl> 
 
<dd>Specifies the height of the status bar, in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 20.</dd>
</dl>

<pre>Name:	<b>troughColor</b>
Class:	<b>TroughColor</b>
Command-Line Switch:	<b>-troughcolor</b></pre>
<dl> 
 
<dd>Specifies the color of the frame in which the status bar sits, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is white.</dd>
</dl>

<pre>Name:	<b>steps</b>
Class:	<b>Steps</b>
Command-Line Switch:	<b>-steps</b></pre>
<dl> 
 
<dd>Specifies the total number of steps for the status bar. The default is 10.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::feedback</b> command creates a widget to display feedback on the current status of an ongoing operation to the user. Display is given as a percentage and as a thermometer type bar. Options exist for adding a label and controlling its position.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::feedback</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scrolledtext widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>scrolledhtml</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::feedback</b> command.</dd> 
<dt><i>pathName</i> <b>reset</b></dt> 
<dd>Reset the current number of steps completed to 0, and configures the percentage complete label text to 0%</dd> 
<dt><i>pathName</i> <b>step</b> ?<i>inc</i>?</dt> 
<dd>Increase the current number of steps completed by the amount specified by <i>inc</i>. <i>Inc</i> defaults to 1.  </dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::feedback .fb -labeltext &quot;Status&quot; -steps 20
 pack .fb -padx 10 -pady 10 -fill both -expand yes
 for {set i 0} {$i &lt; 20} {incr i} {
     .fb step
     after 500
 }</pre>  <h2>ACKNOWLEDGEMENTS</h2>
<p>Sam Shen</p>
<dl> 
 
<dd>This code is based largely on his feedback.tcl code from tk inspect. The original feedback code is copyright 1995 Lawrence Berkeley Laboratory.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kris Raney</p> <h2>KEYWORDS</h2>
<p>feedback, widget</p>
