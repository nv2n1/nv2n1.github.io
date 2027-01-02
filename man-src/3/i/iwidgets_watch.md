---
title: "iwidgets_watch(3)"
name: "iwidgets_watch"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_watch/"
description: "iwidgets::watch – Create and manipulate time with a watch widgets"
---

<p>iwidgets::watch – Create and manipulate time with a watch widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::watch pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Watch</p>
 <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b>	<b>foreground</b>	<b>relief</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<p>See the &quot;Canvas&quot; manual entry for details on the above associated options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>clockColor</b>
Class:	<b>ColorfR</b>
<b>Command-Line Switch:	</b><b>-clockcolor</b></pre>
<dl> 
 
<dd>Fill color for the main oval encapsulating the watch, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is &quot;White&quot;.</dd>
</dl>
<pre>Name:	<b>clockStipple</b>
Class:	<b>BitmapfR</b>
<b>Command-Line Switch:	</b><b>-clockstipple</b></pre>
<dl> 
 
<dd>Bitmap for the main oval encapsulating the watch, in any of the forms acceptable to <b>Tk_GetBitmap</b>. The default is &quot;&quot;.</dd>
</dl>

<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the watch widget in any of the forms acceptable to <b>Tk_GetPixels</b>. The default height is 175 pixels.</dd>
</dl>

<pre>Name:	<b>hourColor</b>
Class:	<b>ColorfR</b>
<b>Command-Line Switch:	</b><b>-hourcolor</b></pre>
<dl> 
 
<dd>Fill color for the hour hand, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is &quot;Red&quot;.</dd>
</dl>

<pre>Name:	<b>hourRadius</b>
Class:	<b>Radius</b>
Command-Line Switch:	<b>-hourradius</b></pre>
<dl> 
 
<dd>Specifies the radius of the hour hand as a percentage of the radius from the center to the out perimeter of the clock. The value must be a fraction &lt;= 1. The default is &quot;.5&quot;.</dd>
</dl>

<pre>Name:	<b>minuteColor</b>
Class:	<b>ColorfR</b>
<b>Command-Line Switch:	</b><b>-minutecolor</b></pre>
<dl> 
 
<dd>Fill color for the minute hand, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is &quot;Yellow&quot;.</dd>
</dl>

<pre>Name:	<b>minuteRadius</b>
Class:	<b>Radius</b>
Command-Line Switch:	<b>-minuteradius</b></pre>
<dl> 
 
<dd>Specifies the radius of the minute hand as a percentage of the radius from the center to the out perimeter of the clock. The value must be a fraction &lt;= 1. The default is &quot;.8&quot;.</dd>
</dl>

<pre>Name:	<b>pivotColor</b>
Class:	<b>ColorfR</b>
<b>Command-Line Switch:	</b><b>-pivotcolor</b></pre>
<dl> 
 
<dd>Fill color for the circle in which the watch hands rotate in any of the forms acceptable to <b>Tk_GetColor</b>. The default is &quot;White&quot;.</dd>
</dl>

<pre>Name:	<b>pivotRadius</b>
Class:	<b>Radius</b>
Command-Line Switch:	<b>-pivotradius</b></pre>
<dl> 
 
<dd>Specifies the radius of the circle in which the watch hands rotate as a percentage of the radius. The value must be a fraction &lt;= 1. The default is &quot;.1&quot;.</dd>
</dl>

<pre>Name:	<b>secondColor</b>
Class:	<b>ColorfR</b>
<b>Command-Line Switch:	</b><b>-secondcolor</b></pre>
<dl> 
 
<dd>Fill color for the second hand, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is &quot;Black&quot;.</dd>
</dl>

<pre>Name:	<b>secondRadius</b>
Class:	<b>Radius</b>
Command-Line Switch:	<b>-secondradius</b></pre>
<dl> 
 
<dd>Specifies the radius of the second hand as a percentage of the radius from the center to the out perimeter of the clock. The value must be a fraction &lt;= 1. The default is &quot;.9&quot;.</dd>
</dl>

<pre>Name:	<b>showAmPm</b>
Class:	<b>ShosAmPm</b>
Command-Line Switch:	<b>-showampm</b></pre>
<dl> 
 
<dd>Specifies whether the AM/PM radiobuttons should be displayed, in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is yes.</dd>
</dl>

<pre>Name:	<b>state</b>
Class:	<b>State</b>
Command-Line Switch:	<b>-state</b></pre>
<dl> 
 
<dd>Specifies the editable state for the hands on the watch. In a normal state, the user can select and move the hands via mouse button 1. The valid values are <b>normal</b>, and <b>disabled</b>. The defult is normal.</dd>
</dl>

<pre>Name:	<b>tickColor</b>
Class:	<b>ColorfR</b>
<b>Command-Line Switch:	</b><b>-tickcolor</b></pre>
<dl> 
 
<dd>Fill color for the 60 ticks around the perimeter of the watch, in any of the forms acceptable to <b>Tk_GetColor</b>. The default is &quot;Black&quot;.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the watch widget in any of the forms acceptable to <b>Tk_GetPixels</b>. The default height is 155 pixels.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::watch</b> command creates a watch with hour, minute, and second hands modifying the time value.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::watch</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for watch widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::watch</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::watch</b> command.</dd> 
<dt><i>pathName </i><b>get</b> ?<b>format</b>?</dt> 
<dd>Returns the current time of the watch in a format of string or as an integer clock value using the <b>-string</b> and <b>-clicks</b> format options respectively. The default is by string. Reference the clock command for more information on obtaining time and its formats.</dd> 
<dt><i>pathName </i><b>show</b> <i>time</i></dt> 
<dd>Changes the currently displayed time to be that of the time argument. The time may be specified either as a string, an integer clock value or the keyword &quot;now&quot;. Reference the clock command for more information on obtaining time and its format.</dd> 
<dt><i>pathName </i><b>watch</b> ?<b>args</b>?</dt> 
<dd>Evaluates the specifieds <b>args</b> against the canvas component.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>canvas</b>
Class:	<b>Canvas</b></pre>
<dl> 
 
<dd>The canvas component is the where the clock is drawn. See the Canvas widget manual entry for details.</dd>
</dl>

<pre>Name:	<b>frame</b>
Class:	<b>Frame</b></pre>
<dl> 
 
<dd>The frame component is the where the &quot;AM&quot; and &quot;PM&quot; radiobuttons are displayed. See the Frame widget manual entry for details.</dd>
</dl>

<pre>Name:	<b>am</b>
Class:	<b>Radiobutton</b></pre>
<dl> 
 
<dd>The am component indicates whether on not the time is relative to &quot;AM&quot;. See the Radiobutton widget manual entry for details.</dd>
</dl>

<pre>Name:	<b>pm</b>
Class:	<b>Radiobutton</b></pre>
<dl> 
 
<dd>The pm component indicates whether on not the time is relative to &quot;PM&quot;. See the Radiobutton widget manual entry for details.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::watch .w -state disabled -showampm no -width 155 -height 155
pack .w -padx 10 -pady 10 -fill both -expand yes
while {1} {
  after 1000
  .w show
  update
}</pre>  <h2>AUTHOR</h2>
<p>John Tucker <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>watch, hand, ticks, pivot, widget</p>
