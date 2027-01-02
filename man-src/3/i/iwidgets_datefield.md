---
title: "iwidgets_datefield(3)"
name: "iwidgets_datefield"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_datefield/"
description: "iwidgets::datefield – Create and manipulate a date field widget"
---

<p>iwidgets::datefield – Create and manipulate a date field widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::datefield pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::LabeledWidget &lt;- iwidgets::Datefield</p> <h2>STANDARD OPTIONS</h2>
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
 
<dd>Specifies the position of the child site in the date field: <b>n</b>, <b>s</b>, <b>e</b>, or <b>w</b>. The default is e.</dd>
</dl>

<pre>Name:	<b>command</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-command</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed upon detection of a Return key press event.</dd>
</dl>

<pre>Name:	<b>gmt</b>
Class:	<b>GMT</b>
Command-Line Switch:	<b>-gmt</b></pre>
<dl> 
 
<dd>Determines whether the date is calculated relative to Greenwich Mean Time. Accepts a boolean value. The default is no.</dd>
</dl>

<pre>Name:	<b>int</b>
Class:	<b>DateFormat</b>
Command-Line Switch:	<b>-int</b></pre>
<dl> 
 
<dd>Used to specify international date formats. This option must be a boolean value. When set to true, the date is formatted as YYYY-MM-DD. When set to false, it is formatted as MM/DD/YYYY. Note that this format is driven by the 'clock scan' command and that YYYY-MM-DD is supported in Tk 8.4 or later. The default is no.</dd>
</dl>

<pre>Name:	<b>iq</b>
Class:	<b>Iq</b>
Command-Line Switch:	<b>-iq</b></pre>
<dl> 
 
<dd>Specifies the level of intelligence to be shown in the actions taken by the datefield during the processing of keypress events. Valid settings include <b>high</b>, <b>average</b>, and <b>low</b>. With a high iq,the date prevents the user from typing in an invalid date. For example, if the current date is 05/31/1997 and the user changes the month to 04, then the day will be instantly modified for them to be 30. In addition, leap years are fully taken into account. With average iq, the month is limited to the values of 01-12, but it is possible to type in an invalid day. A setting of low iq instructs the widget to do no validity checking at all during date entry. With both average and low iq levels, it is assumed that the validity will be determined at a later time using the date's <b>isvalid</b> command.</dd>
</dl>

<pre>Name:	<b>state</b>
Class:	<b>State</b>
Command-Line Switch:	<b>-state</b></pre>
<dl> 
 
<dd>Specifies one of two states for the datefield: <b>normal</b> or <b>disabled</b>. If the datefield is disabled then input is not accepted. The default is normal.</dd>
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
 
<dd>Name of font to use for display of text in datefield. The value may be given in any of the forms acceptable to <b>Tk_GetFont</b>.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::datefield</b> command creates an enhanced text entry widget for the purpose of date entry with various degrees of built-in intelligence. <br/>
</p>

 <h2>METHODS</h2>
<p>The <b>iwidgets::datefield</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for datefield widgets:</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::datefield</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::datefield</b> command.</dd> 
<dt><i>pathName </i><b>get</b> ?<b>format</b>?</dt> 
<dd>Returns the current contents of the datefield in a format of string or as an integer clock value using the <b>-string</b> and <b>-clicks</b> format options respectively. The default is by string. Reference the clock command for more information on obtaining dates and their formats.</dd> 
<dt><i>pathName </i><b>isvalid</b></dt> 
<dd>Returns a boolean indication of the validity of the currently displayed date value. For example, 03/03/1960 is valid whereas 02/29/1997 is invalid.</dd> 
<dt><i>pathName </i><b>show</b> <i>date</i></dt> 
<dd>Changes the currently displayed date to be that of the date argument. The date may be specified either as a string, an integer clock value or the keyword &quot;now&quot;. Reference the clock command for more information on obtaining dates and their formats.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>date</b>
Class:	<b>Entry</b></pre>
<dl> 
 
<dd>The date component provides the entry field for date input and display. See the &quot;entry&quot; widget manual entry for details on the date component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 proc returnCmd {} {
   puts [.df get]
 }
 iwidgets::datefield .df -command returnCmd
 pack .df -fill x -expand yes -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>datefield, widget</p>
