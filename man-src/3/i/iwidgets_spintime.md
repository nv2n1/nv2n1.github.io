---
title: "iwidgets_spintime(3)"
name: "iwidgets_spintime"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_spintime/"
description: "iwidgets::spintime – Create and manipulate time spinner widgets"
---

<p>iwidgets::spintime – Create and manipulate time spinner widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::spintime pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Spintime</p>
 <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b>	<b>foreground</b>	<b>relief</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;entryfield&quot; manual entry for details on the above associated options.</p>

<pre><b>labelFont</b>	<b>labelMargin</b></pre>
<p>See the &quot;labeledwidget&quot; manual entry for details on the above associated options.</p>

<pre><b>arrowOrient</b>	<b>repeatDelay</b>	<b>repeatInterval</b></pre>
<p>See the &quot;spinner&quot; manual entry for details on the above associated options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>labelPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-labelpos</b></pre>
<dl> 
 
<dd>Specifies the position of the label along the sides of the various spinners: <b>n</b>, <b>e</b>, <b>s</b>, or <b>w</b>. The default is w.</dd>
</dl>

<pre>Name:	<b>hourLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-hourlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the hour spinner. The default is &quot;Hour&quot;.</dd>
</dl>

<pre>Name:	<b>hourOn</b>
Class:	<b>hourOn</b>
Command-Line Switch:	<b>-houron</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the hour spinner in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>hourWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-hourwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the hour spinner in any of the forms acceptable to <b>Tcl_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>militaryOn</b>
Class:	<b>militaryOn</b>
Command-Line Switch:	<b>-militaryon</b></pre>
<dl> 
 
<dd>Specifies use of a 24 hour clock for hour display in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>minuteLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-minutelabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the minute spinner. The default is &quot;Minute&quot;.</dd>
</dl>

<pre>Name:	<b>minuteOn</b>
Class:	<b>minuteOn</b>
Command-Line Switch:	<b>-minuteon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the minute spinner in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>minuteWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-minutewidth</b></pre>
<dl> 
 
<dd>Specifies the width of the minute spinner in any of the forms acceptable to <b>Tcl_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>orient</b>
Class:	<b>Orient</b>
Command-Line Switch:	<b>-orient</b></pre>
<dl> 
 
<dd>Specifies the orientation of the hour, minute, and second spinners: <b>vertical</b> or <b>horizontal</b>. The default is horizontal.</dd>
</dl>

<pre>Name:	<b>secondLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-secondlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the second spinner. The default is &quot;Second&quot;</dd>
</dl>

<pre>Name:	<b>secondOn</b>
Class:	<b>secondOn</b>
Command-Line Switch:	<b>-secondon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the second spinner in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>secondWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-secondwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the second spinner in any of the forms acceptable to <b>Tcl_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>timeMargin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-timemargin</b></pre>
<dl> 
 
<dd>Specifies the margin space between the hour, minute, and second spinners is any of the forms accpetable to <b>Tcl_GetPixels</b>. The default is 1 pixel.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::spintime</b> command creates a set of spinners for use in time value entry. The set includes an hour, minute, and second spinner widget.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::spintime</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for spintime widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spintime</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spintime</b> command.</dd> 
<dt><i>pathName </i><b>get</b> ?<b>format</b>?</dt> 
<dd>Returns the current contents of the spintime widget in a format of string or as an integer clock value using the <b>-string</b> and <b>-clicks</b> format options respectively. The default is by string. Reference the clock command for more information on obtaining time and its formats.</dd> 
<dt><i>pathName </i><b>show</b> <i>time</i></dt> 
<dd>Changes the currently displayed time to be that of the time argument. The time may be specified either as a string, an integer clock value or the keyword &quot;now&quot;. Reference the clock command for more information on obtaining times and its format.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>hour</b>
Class:	<b>Spinint</b></pre>
<dl> 
 
<dd>The hour component is the hour spinner of the time spinner. See the SpinInt widget manual entry for details on the hour component item.</dd>
</dl>

<pre>Name:	<b>minute</b>
Class:	<b>Spinint</b></pre>
<dl> 
 
<dd>The minute component is the minute spinner of the time spinner. See the SpinInt widget manual entry for details on the minute component item.</dd>
</dl>

<pre>Name:	<b>second</b>
Class:	<b>Spinint</b></pre>
<dl> 
 
<dd>The second component is the second spinner of the time spinner. See the SpinInt widget manual entry for details on the second component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::spintime .st
pack .st -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<p>Sue Yockey <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>spintime, spinint, spinner, entryfield, entry, widget</p>
