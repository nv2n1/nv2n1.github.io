---
title: "scale(3)"
name: "scale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scale/"
description: "scale – Create and manipulate 'scale' value-controlled slider widgets"
---

<p>scale – Create and manipulate 'scale' value-controlled slider widgets</p> <h2>SYNOPSIS</h2>
<pre><code>scale pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-activebackground	-foreground	-relief</b>
<b>-background	-highlightbackground	-repeatdelay</b>
<b>-borderwidth	-highlightcolor	-repeatinterval</b>
<b>-cursor	-highlightthickness	-takefocus</b>
<b>-font	-orient	-troughcolor</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-bigincrement</b>
Database Name:	<b>bigIncrement</b>
Database Class:	<b>BigIncrement</b></pre>
<dl> 
 
<dd>Some interactions with the scale cause its value to change by “large” increments; this option specifies the size of the large increments. If specified as 0, the large increments default to 1/10 the range of the scale.</dd>
</dl>

<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>Specifies the prefix of a Tcl command to invoke whenever the scale's value is changed via a widget command. The actual command consists of this option followed by a space and a real number indicating the new value of the scale.</dd>
</dl>

<pre>Command-Line Name:	<b>-digits</b>
Database Name:	<b>digits</b>
Database Class:	<b>Digits</b></pre>
<dl> 
 
<dd>An integer specifying how many significant digits should be retained when converting the value of the scale to a string. If the number is less than or equal to zero, then the scale picks the smallest value that guarantees that every possible slider position prints as a different string.</dd>
</dl>

<pre>Command-Line Name:	<b>-from</b>
Database Name:	<b>from</b>
Database Class:	<b>From</b></pre>
<dl> 
 
<dd>A real value corresponding to the left or top end of the scale.</dd>
</dl>

<pre>Command-Line Name:	<b>-label</b>
Database Name:	<b>label</b>
Database Class:	<b>Label</b></pre>
<dl> 
 
<dd>A string to display as a label for the scale. For vertical scales the label is displayed just to the right of the top end of the scale. For horizontal scales the label is displayed just above the left end of the scale. If the option is specified as an empty string, no label is displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-length</b>
Database Name:	<b>length</b>
Database Class:	<b>Length</b></pre>
<dl> 
 
<dd>Specifies the desired long dimension of the scale in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>). For vertical scales this is the scale's height; for horizontal scales it is the scale's width.</dd>
</dl>

<pre>Command-Line Name:	<b>-resolution</b>
Database Name:	<b>resolution</b>
Database Class:	<b>Resolution</b></pre>
<dl> 
 
<dd>A real value specifying the resolution for the scale. If this value is greater than zero then the scale's value will always be rounded to an even multiple of this value, as will the endpoints of the scale. If the value is less than zero then no rounding occurs. Defaults to 1 (i.e., the value will be integral).</dd>
</dl>

<pre>Command-Line Name:	<b>-showvalue</b>
Database Name:	<b>showValue</b>
Database Class:	<b>ShowValue</b></pre>
<dl> 
 
<dd>Specifies a boolean value indicating whether or not the current value of the scale is to be displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-sliderlength</b>
Database Name:	<b>sliderLength</b>
Database Class:	<b>SliderLength</b></pre>
<dl> 
 
<dd>Specifies the size of the slider, measured in screen units along the slider's long dimension. The value may be specified in any of the forms acceptable to <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-sliderrelief</b>
Database Name:	<b>sliderRelief</b>
Database Class:	<b>SliderRelief</b></pre>
<dl> 
 
<dd>Specifies the relief to use when drawing the slider, such as <b>raised</b> or <b>sunken</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Specifies one of three states for the scale: <b>normal</b>, <b>active</b>, or <b>disabled</b>. If the scale is disabled then the value may not be changed and the scale will not activate. If the scale is active, the slider is displayed using the color specified by the <b>-activebackground</b> option.</dd>
</dl>

<pre>Command-Line Name:	<b>-tickinterval</b>
Database Name:	<b>tickInterval</b>
Database Class:	<b>TickInterval</b></pre>
<dl> 
 
<dd>Must be a real value. Determines the spacing between numerical tick marks displayed below or to the left of the slider. The values will all be displayed with the same number of decimal places, which will be enough to ensure they are all accurate to within 20% of a tick interval. If 0, no tick marks will be displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-to</b>
Database Name:	<b>to</b>
Database Class:	<b>To</b></pre>
<dl> 
 
<dd>Specifies a real value corresponding to the right or bottom end of the scale. This value may be either less than or greater than the <b>-from</b> option.</dd>
</dl>

<pre>Command-Line Name:	<b>-variable</b>
Database Name:	<b>variable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>Specifies the name of a global variable to link to the scale. Whenever the value of the variable changes, the scale will update to reflect this value. Whenever the scale is manipulated interactively, the variable will be modified to reflect the scale's new value.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies the desired narrow dimension of the scale in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>). For vertical scales this is the scale's width; for horizontal scales this is the scale's height.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>scale</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a scale widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the scale such as its colors, orientation, and relief. The <b>scale</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist.</p>
<p>A scale is a widget that displays a rectangular <i>trough</i> and a small <i>slider</i>. The trough corresponds to a range of real values (determined by the <b>-from</b>, <b>-to</b>, and <b>-resolution</b> options), and the position of the slider selects a particular real value. The slider's position (and hence the scale's value) may be adjusted with the mouse or keyboard as described in the <b>BINDINGS</b> section below. Whenever the scale's value is changed, a Tcl command is invoked (using the <b>-command</b> option) to notify other interested widgets of the change. In addition, the value of the scale can be linked to a Tcl variable (using the <b>-variable</b> option), so that changes in either are reflected in the other.</p>
<p>Three annotations may be displayed in a scale widget: a label appearing at the top right of the widget (top left for horizontal scales), a number displayed just to the left of the slider (just above the slider for horizontal scales), and a collection of numerical tick marks just to the left of the current value (just below the trough for horizontal scales). Each of these three annotations may be enabled or disabled using the configuration options.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>scale</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre><p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scale widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>scale</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>scale</b> command.</dd> 
<dt><i>pathName </i><b>coords </b>?<i>value</i>?</dt> 
<dd>Returns a list whose elements are the x and y coordinates of the point along the centerline of the trough that corresponds to <i>value</i>. If <i>value</i> is omitted then the scale's current value is used.</dd> 
<dt><i>pathName </i><b>get</b> ?<i>x y</i>?</dt> 
<dd>If <i>x</i> and <i>y</i> are omitted, returns the current value of the scale. If <i>x</i> and <i>y</i> are specified, they give pixel coordinates within the widget; the command returns the scale value corresponding to the given pixel. Only one of <i>x</i> or <i>y</i> is used: for horizontal scales <i>y</i> is ignored, and for vertical scales <i>x</i> is ignored.</dd> 
<dt><i>pathName </i><b>identify </b><i>x y</i></dt> 
<dd>Returns a string indicating what part of the scale lies under the coordinates given by <i>x</i> and <i>y</i>. A return value of <b>slider</b> means that the point is over the slider; <b>trough1</b> means that the point is over the portion of the slider above or to the left of the slider; and <b>trough2</b> means that the point is over the portion of the slider below or to the right of the slider. If the point is not over one of these elements, an empty string is returned.</dd> 
<dt><i>pathName </i><b>set </b><i>value</i></dt> 
<dd>This command is invoked to change the current value of the scale, and hence the position at which the slider is displayed. <i>Value</i> gives the new value for the scale. The command has no effect if the scale is disabled.</dd>
</dl> <h2>BINDINGS</h2>
<p>Tk automatically creates class bindings for scales that give them the following default behavior. Where the behavior is different for vertical and horizontal scales, the horizontal behavior is described in parentheses.</p>
<dl> 
<dt>[1]</dt> 
<dd>If button 1 is pressed in the trough, the scale's value will be incremented or decremented by the value of the <b>-resolution</b> option so that the slider moves in the direction of the cursor. If the button is held down, the action auto-repeats.</dd> 
<dt>[2]</dt> 
<dd>If button 1 is pressed over the slider, the slider can be dragged with the mouse.</dd> 
<dt>[3]</dt> 
<dd>If button 1 is pressed in the trough with the Control key down, the slider moves all the way to the end of its range, in the direction towards the mouse cursor.</dd> 
<dt>[4]</dt> 
<dd>If button 2 is pressed, the scale's value is set to the mouse position. If the mouse is dragged with button 2 down, the scale's value changes with the drag.</dd> 
<dt>[5]</dt> 
<dd>The Up and Left keys move the slider up (left) by the value of the <b>-resolution</b> option.</dd> 
<dt>[6]</dt> 
<dd>The Down and Right keys move the slider down (right) by the value of the <b>-resolution</b> option.</dd> 
<dt>[7]</dt> 
<dd>Control-Up and Control-Left move the slider up (left) by the value of the <b>-bigincrement</b> option.</dd> 
<dt>[8]</dt> 
<dd>Control-Down and Control-Right move the slider down (right) by the value of the <b>-bigincrement</b> option.</dd> 
<dt>[9]</dt> 
<dd>Home moves the slider to the top (left) end of its range.</dd> 
<dt>[10]</dt> 
<dd>End moves the slider to the bottom (right) end of its range.</dd>
</dl>
<p>If the scale is disabled using the <b>-state</b> option then none of the above bindings have any effect.</p>
<p>The behavior of scales can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> <h2>SEE ALSO</h2>
<p>ttk::scale(3tk)</p> <h2>KEYWORDS</h2>
<p>scale, slider, trough, widget</p>
