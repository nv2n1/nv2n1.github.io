---
title: "ttk_scrollbar(3)"
name: "ttk_scrollbar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_scrollbar/"
description: "ttk::scrollbar – Control the viewport of a scrollable widget"
---

<p>ttk::scrollbar – Control the viewport of a scrollable widget</p> <h2>SYNOPSIS</h2>
<p>ttk::scrollbar pathName ?options...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>ttk::scrollbar</b> widgets are typically linked to an associated window that displays a document of some sort, such as a file being edited or a drawing. A scrollbar displays a <i>thumb</i> in the middle portion of the scrollbar, whose position and size provides information about the portion of the document visible in the associated window. The thumb may be dragged by the user to control the visible region. Depending on the theme, two or more arrow buttons may also be present; these are used to scroll the visible region in discrete units.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-style</b>
<b>-takefocus</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>A Tcl script prefix to evaluate to change the view in the widget associated with the scrollbar. Additional arguments are appended to the value of this option, as described in <b>SCROLLING COMMANDS</b> below, whenever the user requests a view change by manipulating the scrollbar.</dd>
</dl> <p>This option typically consists of a two-element list, containing the name of a scrollable widget followed by either <b>xview</b> (for horizontal scrollbars) or <b>yview</b> (for vertical scrollbars).</p> 
<pre>Command-Line Name:	<b>-orient</b>
Database Name:	<b>orient</b>
Database Class:	<b>Orient</b></pre>
<dl> 
 
<dd>One of <b>horizontal</b> or <b>vertical</b>. Specifies the orientation of the scrollbar.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<dl> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the specified <i>option</i>; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Modify or query widget options; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the scrollbar settings in the form of a list whose elements are the arguments to the most recent <b>set</b> widget command.</dd> 
<dt><i>pathName </i><b>identify </b><i>x y</i></dt> 
<dd>Returns the name of the element at position <i>x</i>, <i>y</i>. See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>instate </b><i>statespec</i> ?<i>script</i>?</dt> 
<dd>Test the widget state; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>set </b><i>first last</i></dt> 
<dd>This command is normally invoked by the scrollbar's associated widget from an <b>-xscrollcommand</b> or <b>-yscrollcommand</b> callback. Specifies the visible range to be displayed. <i>first</i> and <i>last</i> are real fractions between 0 and 1.</dd> 
<dt><i>pathName </i><b>state</b> ?<i>stateSpec</i>?</dt> 
<dd>Modify or query the widget state; see <i>ttk::widget(3tk)</i>.</dd>
</dl> <h2>INTERNAL COMMANDS</h2>
<p>The following widget commands are used internally by the <b>TScrollbar</b> widget class bindings.</p>
<dl> 
<dt><i>pathName </i><b>delta </b><i>deltaX deltaY</i></dt> 
<dd>Returns a real number indicating the fractional change in the scrollbar setting that corresponds to a given change in thumb position. For example, if the scrollbar is horizontal, the result indicates how much the scrollbar setting must change to move the thumb <i>deltaX</i> pixels to the right (<i>deltaY</i> is ignored in this case). If the scrollbar is vertical, the result indicates how much the scrollbar setting must change to move the thumb <i>deltaY</i> pixels down. The arguments and the result may be zero or negative.</dd> 
<dt><i>pathName </i><b>fraction </b><i>x y</i></dt> 
<dd>Returns a real number between 0 and 1 indicating where the point given by <i>x</i> and <i>y</i> lies in the trough area of the scrollbar, where 0.0 corresponds to the top or left of the trough and 1.0 corresponds to the bottom or right. <i>X</i> and <i>y</i> are pixel coordinates relative to the scrollbar widget. If <i>x</i> and <i>y</i> refer to a point outside the trough, the closest point in the trough is used.</dd>
</dl> <h2>SCROLLING COMMANDS</h2>
<p>When the user interacts with the scrollbar, for example by dragging the thumb, the scrollbar notifies the associated widget that it must change its view. The scrollbar makes the notification by evaluating a Tcl command generated from the scrollbar's <b>-command</b> option. The command may take any of the following forms. In each case, <i>prefix</i> is the contents of the <b>-command</b> option, which usually has a form like <b>.t yview</b></p>
<dl> 
<dt><i>prefix </i><b>moveto </b><i>fraction</i></dt> 
<dd><i>Fraction</i> is a real number between 0 and 1. The widget should adjust its view so that the point given by <i>fraction</i> appears at the beginning of the widget. If <i>fraction</i> is 0 it refers to the beginning of the document. 1.0 refers to the end of the document, 0.333 refers to a point one-third of the way through the document, and so on.</dd> 
<dt><i>prefix </i><b>scroll </b><i>number </i><b>units</b></dt> 
<dd>The widget should adjust its view by <i>number</i> units. The units are defined in whatever way makes sense for the widget, such as characters or lines in a text widget. <i>Number</i> is either 1, which means one unit should scroll off the top or left of the window, or -1, which means that one unit should scroll off the bottom or right of the window.</dd> 
<dt><i>prefix </i><b>scroll </b><i>number </i><b>pages</b></dt> 
<dd>The widget should adjust its view by <i>number</i> pages. It is up to the widget to define the meaning of a page; typically it is slightly less than what fits in the window, so that there is a slight overlap between the old and new views. <i>Number</i> is either 1, which means the next page should become visible, or -1, which means that the previous page should become visible.</dd>
</dl> <h2>WIDGET STATES</h2>
<p>The scrollbar automatically sets the <b>disabled</b> state bit. when the entire range is visible (range is 0.0 to 1.0), and clears it otherwise. It also sets the <b>active</b> and <b>pressed</b> state flags of individual elements, based on the position and state of the mouse pointer.</p> <h2>EXAMPLE</h2> <pre>set f [frame .f]
ttk::scrollbar $f.hsb -orient horizontal -command [list $f.t xview]
ttk::scrollbar $f.vsb -orient vertical -command [list $f.t yview]
text $f.t -xscrollcommand [list $f.hsb set] -yscrollcommand [list $f.vsb set]
grid $f.t -row 0 -column 0 -sticky nsew
grid $f.vsb -row 0 -column 1 -sticky nsew
grid $f.hsb -row 1 -column 0 -sticky nsew
grid columnconfigure $f 0 -weight 1
grid rowconfigure $f 0 -weight 1
pack $f</pre> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::scrollbar</b> is <b>TScrollbar</b>.</p>
<p>Dynamic states: <b>active</b>, <b>disabled</b>.</p>
<p><b>TScrollbar</b> (or more specifically <b>Vertical.TScrollbar</b> and <b>Horizontal.TScrollbar</b>) styling options that are configurable with <b>ttk::style</b> are:</p>
<p><b>-arrowcolor</b> <i>color</i> <br/> <b>-arrowsize</b> <i>amount</i> <br/> <b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-darkcolor</b> <i>color</i> (color of the dark part of the 3D relief) <br/> <b>-foreground</b> <i>color</i> <br/> <b>-gripcount</b> <i>count</i> (number of lines on the thumb) <br/> <b>-lightcolor</b> <i>color</i> (color of the light part of the 3D relief) <br/> <b>-troughcolor</b> <i>color</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), scrollbar(3tk)</p> <h2>KEYWORDS</h2>
<p>scrollbar, widget</p>
