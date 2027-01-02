---
title: "iwidgets_spinner(3)"
name: "iwidgets_spinner"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_spinner/"
description: "iwidgets::spinner – Create and manipulate a spinner widget"
---

<p>iwidgets::spinner – Create and manipulate a spinner widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::spinner pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Spinner</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>background         borderWidth     cursor              exportSelection</b>
<b>foreground         highlightColor  highlightThickness  insertBackground</b>
<b>insertBorderWidth  insertOffTime   insertOnTime        insertWidth</b>
<b>justify            relief          selectBackground    selectBorderWidth</b>
<b>selectForeground   textVariable</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>show</b>	<b>state</b></pre>
<p>See the &quot;entry&quot; manual entry for details on the associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>childSitePos</b>	<b>command</b>	<b>fixed</b>	<b>focusCommand</b>
<b>invalid</b>	<b>textBackground</b>	<b>textFont</b>	<b>validate</b>
<b>width</b></pre>
<p>See the &quot;entryfield&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>disabledForeground</b>	<b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>
<b>labelMargin</b>	<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>
<b>state</b> <b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>arrowOrient</b>
Class:	<b>Orient</b>
Command-Line Switch:	<b>-arroworient</b></pre>
<dl> 
 
<dd>Specifies placement of arrow buttons: <b>horizontal</b> or <b>vertical</b>. The default is vertical.</dd>
</dl>

<pre>Name:	<b>decrement</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-decrement</b></pre>
<dl> 
 
<dd>Tcl command to be executed when down arrow is pressed.</dd>
</dl>

<pre>Name:	<b>increment</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-increment</b></pre>
<dl> 
 
<dd>Tcl command to be executed when up arrow is pressed.</dd>
</dl>

<pre>Name:	<b>repeatDelay</b>
Class:	<b>RepeatDelay</b>
Command-Line Switch:	<b>-repeatdelay</b></pre>
<dl> 
 
<dd>Specifies the initial delay in milliseconds before the spinner repeat action on the arrow buttons engages. The default is 300 milliseconds.</dd>
</dl>

<pre>Name:	<b>repeatInterval</b>
Class:	<b>RepeatInterval</b>
Command-Line Switch:	<b>-repeatinterval</b></pre>
<dl> 
 
<dd>Specifies the repeat delay in milliseconds between selections of the arrow buttons. A repeatinterval of 0 disables button repeat. The default is 100 milliseconds.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::spinner</b> command creates a spinner widget. The spinner is comprised of an entryfield plus up and down arrow buttons. Arrows may be drawn horizontally or vertically. <br/>
</p>

 <h2>METHODS</h2>
<p>The <b>iwidgets::spinner</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for spinner widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>delete</b>	<b>get</b>	<b>icursor</b>	<b>index</b>	
<b>insert</b>	<b>scan</b>	<b>selection</b>	<b>xview</b>	</pre>
<p>See the &quot;entry&quot; manual entry for details on the associated methods.</p> <h2>INHERITED METHODS</h2>
<pre><b>childsite</b>	<b>clear</b>	<b>peek</b></pre>
<p>See the &quot;entryfield&quot; manual entry for details on the associated methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spinner</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::spinner</b> command.</dd> 
<dt><i>pathName </i><b>down</b></dt> 
<dd>Derived classes may overload this method to specialize functionality.</dd> 
<dt><i>pathName </i><b>up</b></dt> 
<dd>Derived classes may overload this method to specialize functionality.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>downarrow</b>
Class:	<b>Canvas</b></pre>
<dl> 
 
<dd>The downarrow component is the downward pointing button of the spinner. See the &quot;canvas&quot; widget manual entry for details on the downarrow component item.</dd>
</dl>

<pre>Name:	<b>uparrow</b>
Class:	<b>Canvas</b></pre>
<dl> 
 
<dd>The uparrow component is the upward pointing button of the spinner. See the &quot;canvas&quot; widget manual entry for details on the uparrow component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 set months {January February March April May June July \
                 August September October November December}
 proc blockInput {char} {
     return 0
 }
 proc spinMonth {step} {
     global months
     set index [expr [lsearch $months [.sm get]] + $step]
     if {$index &lt; 0} {set index 11}
     if {$index &gt; 11} {set index 0}
     .sm delete 0 end
     .sm insert 0 [lindex $months $index]
 }
 iwidgets::spinner .sm -labeltext &quot;Month : &quot; -width 10 -fixed 10 \
   -validate blockInput -decrement {spinMonth -1} -increment {spinMonth 1}
 .sm insert 0 January
 pack .sm -padx 10 -pady 10</pre>  <h2>ACKNOWLEDGEMENTS:</h2>
<p>Ken Copeland &lt;ken@hilco.com&gt;</p>
<dl> 
 
<dd>10/18/95 - Added auto-repeat action to spinner arrow buttons.</dd>
</dl> <h2>AUTHOR</h2>
<p>Sue Yockey</p> <h2>KEYWORDS</h2>
<p>spinner, widget</p>
