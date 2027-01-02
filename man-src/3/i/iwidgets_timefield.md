---
title: "iwidgets_timefield(3)"
name: "iwidgets_timefield"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_timefield/"
description: "iwidgets::timefield – Create and manipulate a time field widget"
---

<p>iwidgets::timefield – Create and manipulate a time field widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::timefield pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::LabeledWidget &lt;- iwidgets::Timefield</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>background  borderWidth     cursor              exportSelection</b>
<b>foreground  highlightColor  highlightThickness  insertBackground</b>
<b>justify     relief</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>disabledForeground</b>	<b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>
<b>labelMargin</b>	<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>
<b>state</b>	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>childSitePos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-childsitepos</b></pre>
<dl> 
 
<dd>Specifies the position of the child site in the time field: <b>n</b>, <b>s</b>, <b>e</b>, or <b>w</b>. The default is e.</dd>
</dl>

<pre>Name:	<b>command</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-command</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed upon detection of a Return key press event.</dd>
</dl>

<pre>Name:	<b>gmt</b>
Class:	<b>Gmt</b>
Command-Line Switch:	<b>-gmt</b></pre>
<dl> 
 
<dd>Determines whether the time is calculated relative to Greenwich Mean Time. Accepts a boolean value. The default is no.</dd> 
 
<dd>Name:	<b>state</b> Class:	<b>State</b> Command-Line Switch:	<b>-state</b></dd> 
 
<dd>Specifies one of two states for the timefield: <b>normal</b> or <b>disabled</b>. If the timefield is disabled then input is not accepted. The default is normal.</dd>
</dl>

<pre>Name:	<b>textBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-textbackground</b></pre>
<dl> 
 
<dd>Background color for inside textual portion of the entry field. The value may be given in any of the forms acceptable to <b>Tk_GetColor</b>.</dd>
</dl>

<pre>Name:	<b>textFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-textfont</b></pre>
<dl> 
 
<dd>Name of font to use for display of text in timefield. The value may be given in any of the forms acceptable to <b>Tk_GetFont</b>.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::timefield</b> command creates an enhanced text entry widget for the purpose of time entry with various degrees of built-in intelligence. <br/>
</p>

 <h2>METHODS</h2>
<p>The <b>iwidgets::timefield</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for timefield widgets:</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::timefield</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::timefield</b> command.</dd> 
<dt><i>pathName </i><b>get</b> ?<b>format</b>?</dt> 
<dd>Returns the current contents of the timefield in a format of string or as an integer clock value using the <b>-string</b> and <b>-clicks</b> format options respectively. The default is by string. Reference the clock command for more information on obtaining times and their formats.</dd> 
<dt><i>pathName </i><b>isvalid</b></dt> 
<dd>Returns a boolean indication of the validity of the currently displayed time value. For example, 12:59:59 is valid whereas 25:59:59 is invalid.</dd> 
<dt><i>pathName </i><b>show</b> <i>time</i></dt> 
<dd>Changes the currently displayed time to be that of the time argument. The time may be specified either as a string, an integer clock value or the keyword &quot;now&quot; (the default). Reference the clock command for more information on obtaining times and their formats.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>time</b>
Class:	<b>Entry</b></pre>
<dl> 
 
<dd>The time component provides the entry field for time input and display. See the &quot;entry&quot; widget manual entry for details on the time component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 proc returnCmd {} {
   puts [.tf get]
 }
 iwidgets::timefield .tf -command returnCmd
 pack .tf -fill x -expand yes -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<p>John A. Tucker <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>timefield, widget</p>
