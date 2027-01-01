---
title: "Tk::Scrollbar(3)"
name: "tk-scrollbar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-scrollbar/"
description: "Tk::Scrollbar – Create and manipulate Scrollbar widgets"
---

<p>Tk::Scrollbar – Create and manipulate Scrollbar widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$scrollbar = $parent-&gt;Scrollbar(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-activebackground</b>	<b>-highlightbackground</b>	<b>-orient</b>	<b>-takefocus</b> <b>-background</b>	<b>-highlightcolor</b>	<b>-relief</b>	<b>-troughcolor</b> <b>-borderwidth</b>	<b>-highlightthickness</b>	<b>-repeatdelay</b> <b>-cursor</b>	<b>-jump</b>	<b>-repeatinterval</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:	<b>activeRelief</b></dt> 
 
<dt>Class:	<b>ActiveRelief</b></dt> 
 
<dt>Switch:	<b>-activerelief</b></dt> 
<dd>Specifies the relief to use when displaying the element that is active, if any. Elements other than the active element are always displayed with a raised relief.</dd> 
<dt>Name:	<b>command</b></dt> 
 
<dt>Class:	<b>Command</b></dt> 
 
<dt>Switch:	<b>-command</b></dt> 
<dd>Specifies a callback to invoke to change the view in the widget associated with the scrollbar. When a user requests a view change by manipulating the scrollbar, the callback is invoked. The callback is passed additional arguments as described later. This option almost always has a value such as <b>[xview =&gt; </b><b>$widget</b><b>]</b> or <b>[yview =&gt; </b><b>$widget</b><b>]</b>, consisting of the a widget object and either <b>xview</b> (if the scrollbar is for horizontal scrolling) or <b>yview</b> (for vertical scrolling). All scrollable widgets have <b>xview</b> and <b>yview</b> methods that take exactly the additional arguments appended by the scrollbar as described in &quot;SCROLLING COMMANDS&quot; below.</dd> 
<dt>Name:	<b>elementBorderWidth</b></dt> 
 
<dt>Class:	<b>BorderWidth</b></dt> 
 
<dt>Switch:	<b>-elementborderwidth</b></dt> 
<dd>Specifies the width of borders drawn around the internal elements of the scrollbar (the two arrows and the slider). The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. If this value is less than zero, the value of the <b>borderWidth</b> option is used in its place.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies the desired narrow dimension of the scrollbar window, not including 3-D border, if any. For vertical scrollbars this will be the width and for horizontal scrollbars this will be the height. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Scrollbar</b> method creates a new window (given by the $widget argument) and makes it into a scrollbar widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the scrollbar such as its colors, orientation, and relief. The <b>scrollbar</b> command returns its $widget argument. At the time this command is invoked, there must not exist a window named $widget, but $widget's parent must exist.</p>
<p>A scrollbar is a widget that displays two arrows, one at each end of the scrollbar, and a <i>slider</i> in the middle portion of the scrollbar. It provides information about what is visible in an <i>associated window</i> that displays an document of some sort (such as a file being edited or a drawing). The position and size of the slider indicate which portion of the document is visible in the associated window. For example, if the slider in a vertical scrollbar covers the top third of the area between the two arrows, it means that the associated window displays the top third of its document.</p>
<p>Scrollbars can be used to adjust the view in the associated window by clicking or dragging with the mouse. See &quot;BINDINGS&quot; below for details.</p> <h2>ELEMENTS</h2>
<p>A scrollbar displays five elements, which are referred to in the methods for the scrollbar:</p>
<dl> 
<dt><b>arrow1</b></dt> 
<dd>The top or left arrow in the scrollbar.</dd> 
<dt><b>trough1</b></dt> 
<dd>The region between the slider and <b>arrow1</b>.</dd> 
<dt><b>slider</b></dt> 
<dd>The rectangle that indicates what is visible in the associated widget.</dd> 
<dt><b>trough2</b></dt> 
<dd>The region between the slider and <b>arrow2</b>.</dd> 
<dt><b>arrow2</b></dt> 
<dd>The bottom or right arrow in the scrollbar.</dd>
</dl> <h2>WIDGET METHODS</h2>
<p>The <b>Scrollbar</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for scrollbar widgets:</p>
<dl> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>activate</b>(?<i>element</i>?)</dt> 
<dd>Marks the element indicated by <i>element</i> as active, which causes it to be displayed as specified by the <b>activeBackground</b> and <b>activeRelief</b> options. The only element values understood by this command are <b>arrow1</b>, <b>slider</b>, or <b>arrow2</b>. If any other value is specified then no element of the scrollbar will be active. If <i>element</i> is not specified, the command returns the name of the element that is currently active, or an empty string if no element is active.</dd> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>delta</b>(<i>deltaX, deltaY</i>)</dt> 
<dd>Returns a real number indicating the fractional change in the scrollbar setting that corresponds to a given change in slider position. For example, if the scrollbar is horizontal, the result indicates how much the scrollbar setting must change to move the slider <i>deltaX</i> pixels to the right (<i>deltaY</i> is ignored in this case). If the scrollbar is vertical, the result indicates how much the scrollbar setting must change to move the slider <i>deltaY</i> pixels down. The arguments and the result may be zero or negative.</dd> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>fraction</b>(<i>x, y</i>)</dt> 
<dd>Returns a real number between 0 and 1 indicating where the point given by <i>x</i> and <i>y</i> lies in the trough area of the scrollbar. The value 0 corresponds to the top or left of the trough, the value 1 corresponds to the bottom or right, 0.5 corresponds to the middle, and so on. <i>X</i> and <i>y</i> must be pixel coordinates relative to the scrollbar widget. If <i>x</i> and <i>y</i> refer to a point outside the trough, the closest point in the trough is used.</dd> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>get</b></dt> 
<dd>Returns the scrollbar settings in the form of a list whose elements are the arguments to the most recent <b>set</b> method.</dd> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>identify</b>(<i>x, y</i>)</dt> 
<dd>Returns the name of the element under the point given by <i>x</i> and <i>y</i> (such as <b>arrow1</b>), or an empty string if the point does not lie in any element of the scrollbar. <i>X</i> and <i>y</i> must be pixel coordinates relative to the scrollbar widget.</dd> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>set</b>(<i>first, last</i>)</dt> 
<dd>This command is invoked by the scrollbar's associated widget to tell the scrollbar about the current view in the widget. The command takes two arguments, each of which is a real fraction between 0 and 1. The fractions describe the range of the document that is visible in the associated widget. For example, if <i>first</i> is 0.2 and <i>last</i> is 0.4, it means that the first part of the document visible in the window is 20% of the way through the document, and the last visible part is 40% of the way through.</dd>
</dl> <h2>SCROLLING COMMANDS</h2>
<p>When the user interacts with the scrollbar, for example by dragging the slider, the scrollbar notifies the associated widget that it must change its view. The scrollbar makes the notification by evaluating a callback specified as the scrollbar's <b>-command</b> option. The callback may take several forms. In each case, the initial arguments passed are those specified in the <b>-command</b> callback itself, which usually has a form like [<b>yview</b> =&gt; <i>$widget</i><i></i>]. (Which will invoke <i></i><i>$widget</i><i></i>-&gt;<b>yview</b>(...) where the ... part is as below. See Tk::callbacks for details.) The callback is passed additional arguments as follows:</p>
<dl> 
<dt><b>moveto</b>,<i>fraction</i></dt> 
<dd><i>Fraction</i> is a real number between 0 and 1. The widget should adjust its view so that the point given by <i>fraction</i> appears at the beginning of the widget. If <i>fraction</i> is 0 it refers to the beginning of the document. 1.0 refers to the end of the document, 0.333 refers to a point one-third of the way through the document, and so on.</dd> 
<dt><b>scroll,</b><i>number,</i><b>units</b></dt> 
<dd>The widget should adjust its view by <i>number</i> units. The units are defined in whatever way makes sense for the widget, such as characters or lines in a text widget. <i>Number</i> is either 1, which means one unit should scroll off the top or left of the window, or -1, which means that one unit should scroll off the bottom or right of the window.</dd> 
<dt><b>scroll</b>,<i>number</i>,<b>page</b></dt> 
<dd>The widget should adjust its view by <i>number</i> pages. It is up to the widget to define the meaning of a page; typically it is slightly less than what fits in the window, so that there is a slight overlap between the old and new views. <i>Number</i> is either 1, which means the next page should become visible, or -1, which means that the previous page should become visible.</dd>
</dl> <h2>OLD COMMAND SYNTAX</h2>
<p>In versions of Tk before 4.0, the <b>set</b> and <b>get</b> widget commands used a different form. This form is still supported for backward compatibility, but it is deprecated. In the old command syntax, the <b>set</b> method has the following form:</p>
<dl> 
<dt><i>$scrollbar</i><i></i>-&gt;<b>set</b>(<i>totalUnits, windowUnits, firstUnit, lastUnit</i>)</dt> 
<dd>In this form the arguments are all integers. <i>TotalUnits</i> gives the total size of the object being displayed in the associated widget. The meaning of one unit depends on the associated widget; for example, in a text editor widget units might correspond to lines of text. <i>WindowUnits</i> indicates the total number of units that can fit in the associated window at one time. <i>FirstUnit</i> and <i>lastUnit</i> give the indices of the first and last units currently visible in the associated window (zero corresponds to the first unit of the object).</dd>
</dl>
<p>Under the old syntax the <b>get</b> method returns a list of four integers, consisting of the <i>totalUnits</i>, <i>windowUnits</i>, <i>firstUnit</i>, and <i>lastUnit</i> values from the last <b>set</b> method.</p>
<p>The callbacks generated by scrollbars also have a different form when the old syntax is being used, the callback is passed a single argument:</p>
<dl> 
<dt><i>unit</i></dt> 
<dd><i>Unit</i> is an integer that indicates what should appear at the top or left of the associated widget's window. It has the same meaning as the <i>firstUnit</i> and <i>lastUnit</i> arguments to the <b>set</b> method.</dd>
</dl>
<p>The most recent <b>set</b> method determines whether or not to use the old syntax. If it is given two real arguments then the new syntax will be used in the future, and if it is given four integer arguments then the old syntax will be used.</p> <h2>BINDINGS</h2>
<p>Tk automatically creates class bindings for scrollbars that give them the following default behavior. If the behavior is different for vertical and horizontal scrollbars, the horizontal behavior is described in parentheses.</p>
<dl> 
<dt>[1]</dt> 
<dd>Pressing button 1 over <b>arrow1</b> causes the view in the associated widget to shift up (left) by one unit so that the document appears to move down (right) one unit. If the button is held down, the action auto-repeats.</dd> 
<dt>[2]</dt> 
<dd>Pressing button 1 over <b>trough1</b> causes the view in the associated widget to shift up (left) by one screenful so that the document appears to move down (right) one screenful. If the button is held down, the action auto-repeats.</dd> 
<dt>[3]</dt> 
<dd>Pressing button 1 over the slider and dragging causes the view to drag with the slider. If the <b>jump</b> option is true, then the view doesn't drag along with the slider; it changes only when the mouse button is released.</dd> 
<dt>[4]</dt> 
<dd>Pressing button 1 over <b>trough2</b> causes the view in the associated widget to shift down (right) by one screenful so that the document appears to move up (left) one screenful. If the button is held down, the action auto-repeats.</dd> 
<dt>[5]</dt> 
<dd>Pressing button 1 over <b>arrow2</b> causes the view in the associated widget to shift down (right) by one unit so that the document appears to move up (left) one unit. If the button is held down, the action auto-repeats.</dd> 
<dt>[6]</dt> 
<dd>If button 2 is pressed over the trough or the slider, it sets the view to correspond to the mouse position; dragging the mouse with button 2 down causes the view to drag with the mouse. If button 2 is pressed over one of the arrows, it causes the same behavior as pressing button 1.</dd> 
<dt>[7]</dt> 
<dd>If button 1 is pressed with the Control key down, then if the mouse is over <b>arrow1</b> or <b>trough1</b> the view changes to the very top (left) of the document; if the mouse is over <b>arrow2</b> or <b>trough2</b> the view changes to the very bottom (right) of the document; if the mouse is anywhere else then the button press has no effect.</dd> 
<dt>[8]</dt> 
<dd>In vertical scrollbars the Up and Down keys have the same behavior as mouse clicks over <b>arrow1</b> and <b>arrow2</b>, respectively. In horizontal scrollbars these keys have no effect.</dd> 
<dt>[9]</dt> 
<dd>In vertical scrollbars Control-Up and Control-Down have the same behavior as mouse clicks over <b>trough1</b> and <b>trough2</b>, respectively. In horizontal scrollbars these keys have no effect.</dd> 
<dt>[10]</dt> 
<dd>In horizontal scrollbars the Up and Down keys have the same behavior as mouse clicks over <b>arrow1</b> and <b>arrow2</b>, respectively. In vertical scrollbars these keys have no effect.</dd> 
<dt>[11]</dt> 
<dd>In horizontal scrollbars Control-Up and Control-Down have the same behavior as mouse clicks over <b>trough1</b> and <b>trough2</b>, respectively. In vertical scrollbars these keys have no effect.</dd> 
<dt>[12]</dt> 
<dd>The Prior and Next keys have the same behavior as mouse clicks over <b>trough1</b> and <b>trough2</b>, respectively.</dd> 
<dt>[13]</dt> 
<dd>The Home key adjusts the view to the top (left edge) of the document.</dd> 
<dt>[14]</dt> 
<dd>The End key adjusts the view to the bottom (right edge) of the document.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Tk::callbacks Tk::Scrolled</p> <h2>KEYWORDS</h2>
<p>scrollbar, widget</p>
