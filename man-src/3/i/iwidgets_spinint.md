---
title: "iwidgets_spinint(3)"
name: "iwidgets_spinint"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_spinint/"
description: "iwidgets::spinint – Create and manipulate a integer spinner widget"
---

<p>iwidgets::spinint – Create and manipulate a integer spinner widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::spinint pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Spinner &lt;- iwidgets::Spinint</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>background         borderWidth     cursor              exportSelection</b>
<b>foreground         highlightColor  highlightThickness  insertBackground</b>
<b>insertBorderWidth  insertOffTime   insertOnTime        insertWidth</b>
<b>justify            relief          selectBackground    selectBorderWidth</b>
<b>selectForeground   textVariable</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>show</b>	<b>state</b></pre>
<p>See the &quot;entry&quot; manual entry for details on the associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>command</b>	<b>childSitePos</b>	<b>fixed</b>	<b>focusCommand</b>
<b>invalid</b>	<b>textBackground</b>	<b>textFont</b>	<b>validate</b>
<b>width</b></pre>
<p>See the &quot;entryfield&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>disabledForeground</b>	<b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>
<b>labelMargin</b>	<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>
<b>state</b>	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>arroworient</b>	<b>decrement</b>	<b>increment</b>	<b>repeatDelay</b>
<b>repeatInterval</b></pre>
<p>See the &quot;spinner&quot; widget manual entry for details on the above inherited options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>range</b>
Class:	<b>Range</b>
Command-Line Switch:	<b>-range</b></pre>
<dl> 
 
<dd>Specifies a two element list of minimum and maximum integer values. The default is no range, {{} {}}.</dd>
</dl>

<pre>Name:	<b>step</b>
Class:	<b>Step</b>
Command-Line Switch:	<b>-step</b></pre>
<dl> 
 
<dd>Specifies the increment/decrement value. The default is 1.</dd>
</dl>

<pre>Name:	<b>wrap</b>
Class:	<b>Wrap</b>
Command-Line Switch:	<b>-wrap</b></pre>
<dl> 
 
<dd>Specifies whether to wrap the spinner value upon reaching the minimum or maximum value in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::spinint</b> command creates a spinint widget. The spinint allows &quot;spinning&quot; of integer values within a specified range with wrap support. The spinner arrows may be drawn horizontally or vertically. <br/>
</p>

 <h2>METHODS</h2>
<p>The <b>iwidgets::spinint</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for spinint widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>delete</b>	<b>get</b>	<b>icursor</b>	<b>index</b>	
<b>insert</b>	<b>peek</b>	<b>scan</b>	<b>selection</b>
<b>xview</b>	</pre>
<p>See the &quot;entry&quot; manual entry for details on the associated methods.</p> <h2>INHERITED METHODS</h2>
<pre><b>childsite</b>	<b>clear</b></pre>
<p>See the &quot;entryfield&quot; manual entry for details on the associated methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spinint</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spinint</b> command.</dd> 
<dt><i>pathName </i><b>down</b></dt> 
<dd>Decrement the spinner value by the value given in the step option.</dd> 
<dt><i>pathName </i><b>up</b></dt> 
<dd>Increment the spinner value by the value given in the step option.  </dd>
</dl> <h2>COMPONENTS</h2>
<dl> 
 
<dd>See the &quot;Spinner&quot; widget manual entry for details on the integer spinner component items.  </dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 option add *textBackground white
 
 iwidgets::spinint .si -labeltext &quot;Temperature&quot; -labelpos w \
    -fixed yes -width 5 -range {32 212}
 pack .si -pady 10</pre>  <h2>AUTHOR</h2>
<p>Sue Yockey</p> <h2>KEYWORDS</h2>
<p>spinint, widget</p>
