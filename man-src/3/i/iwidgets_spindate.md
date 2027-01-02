---
title: "iwidgets_spindate(3)"
name: "iwidgets_spindate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_spindate/"
description: "iwidgets::spindate – Create and manipulate time spinner widgets"
---

<p>iwidgets::spindate – Create and manipulate time spinner widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::spindate pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Spindate</p>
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
<pre>Name:	<b>dateMargin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-datemargin</b></pre>
<dl> 
 
<dd>Specifies the margin space between the month, day, and year spinners is any of the forms accpetable to <b>Tcl_GetPixels</b>. The default is 1 pixel.</dd>
</dl>

<pre>Name:	<b>dayLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-daylabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the day spinner. The default is &quot;Day&quot;.</dd>
</dl>

<pre>Name:	<b>dayOn</b>
Class:	<b>dayOn</b>
Command-Line Switch:	<b>-dayon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the day spinner in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>dayWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-daywidth</b></pre>
<dl> 
 
<dd>Specifies the width of the day spinner in any of the forms acceptable to <b>Tcl_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>labelPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-labelpos</b></pre>
<dl> 
 
<dd>Specifies the position of the label along the sides of the various spinners: <b>n</b>, <b>e</b>, <b>s</b>, or <b>w</b>. The default is w.</dd>
</dl>

<pre>Name:	<b>monthFormat</b>
Class:	<b>MonthFormat</b>
Command-Line Switch:	<b>-monthformat</b></pre>
<dl> 
 
<dd>Specifies the format of month display, <b>integer</b> (1-12) or <b>brief</b> strings (Jan - Dec), or <b>full</b> strings (January - December).</dd>
</dl>

<pre>Name:	<b>monthLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-monthlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the month spinner. The default is &quot;Month&quot;.</dd>
</dl>

<pre>Name:	<b>monthOn</b>
Class:	<b>monthOn</b>
Command-Line Switch:	<b>-monthon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the month spinner in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>monthWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-monthwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the month spinner in any of the forms acceptable to <b>Tcl_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>orient</b>
Class:	<b>Orient</b>
Command-Line Switch:	<b>-orient</b></pre>
<dl> 
 
<dd>Specifies the orientation of the month, day, and year spinners: <b>vertical</b> or <b>horizontal</b>. The default is horizontal.</dd>
</dl>

<pre>Name:	<b>yearDigits</b>
Class:	<b>YearDigits</b>
Command-Line Switch:	<b>-yeardigits</b></pre>
<dl> 
 
<dd>Specifies the number of digits to be displayed as the value for the year spinner. The valid values are 2 and 4. The default is 2.</dd>
</dl>

<pre>Name:	<b>yearLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-yearlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the year spinner. The default is &quot;Year&quot;</dd>
</dl>

<pre>Name:	<b>yearOn</b>
Class:	<b>yearOn</b>
Command-Line Switch:	<b>-yearon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the year spinner in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>yearWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-yearwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the year spinner in any of the forms acceptable to <b>Tcl_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::spindate</b> command creates a set of spinners for use in date value entry. The set includes an month, day, and year spinner widget.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::spindate</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for spindate widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spindate</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spindate</b> command.</dd> 
<dt><i>pathName </i><b>get</b> ?<b>format</b>?</dt> 
<dd>Returns the current contents of the spindate widget in a format of string or as an integer clock value using the <b>-string</b> and <b>-clicks</b> format options respectively. The default is by string. Reference the clock command for more information on obtaining dates and their formats.</dd> 
<dt><i>pathName </i><b>show</b> <i>date</i></dt> 
<dd>Changes the currently displayed date to be that of the date argument. The date may be specified either as a string, an integer clock value or the keyword &quot;now&quot;. Reference the clock command for more information on obtaining dates and their formats.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>month</b>
Class:	<b>Spinner</b></pre>
<dl> 
 
<dd>The month spinner component is the month spinner of the date spinner. See the Spinner widget manual entry for details on the month component item.</dd>
</dl>

<pre>Name:	<b>day</b>
Class:	<b>Spinint</b></pre>
<dl> 
 
<dd>The day spinner component is the day spinner of the date spinner. See the SpinInt widget manual entry for details on the day component item.</dd>
</dl>

<pre>Name:	<b>year</b>
Class:	<b>Spinint</b></pre>
<dl> 
 
<dd>The year spinner component is the year spinner of the date spinner. See the SpinInt widget manual entry for	details on the year component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::spindate .sd
pack .sd -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<p>Sue Yockey <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>spindate, spinint, spinner, entryfield, entry, widget</p>
