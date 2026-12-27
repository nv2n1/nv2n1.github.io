---
title: "ttk_scale(3)"
name: "ttk_scale"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_scale/"
description: "ttk::scale – Create and manipulate a scale widget"
---

<p>ttk::scale – Create and manipulate a scale widget</p> <h2>SYNOPSIS</h2>
<p>ttk::scale pathName ?options...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::scale</b> widget is typically used to control the numeric value of a linked variable that varies uniformly over some range. A scale displays a <i>slider</i> that can be moved along over a <i>trough</i>, with the relative position of the slider over the trough indicating the value of the variable.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-style</b>
<b>-takefocus</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>Specifies the prefix of a Tcl command to invoke whenever the scale's value is changed via a widget command. The actual command consists of this option followed by a space and a real number indicating the new value of the scale.</dd>
</dl>

<pre>Command-Line Name:	<b>-from</b>
Database Name:	<b>from</b>
Database Class:	<b>From</b></pre>
<dl> 
 
<dd>A real value corresponding to the left or top end of the scale.</dd>
</dl>

<pre>Command-Line Name:	<b>-length</b>
Database Name:	<b>length</b>
Database Class:	<b>Length</b></pre>
<dl> 
 
<dd>Specifies the desired long dimension of the scale in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>). For vertical scales this is the scale's height; for horizontal scales it is the scale's width.</dd>
</dl>

<pre>Command-Line Name:	<b>-orient</b>
Database Name:	<b>orient</b>
Database Class:	<b>Orient</b></pre>
<dl> 
 
<dd>Specifies which orientation whether the widget should be laid out horizontally or vertically. Must be either <b>horizontal</b> or <b>vertical</b> or an abbreviation of one of these.</dd>
</dl>

<pre>Command-Line Name:	<b>-to</b>
Database Name:	<b>to</b>
Database Class:	<b>To</b></pre>
<dl> 
 
<dd>Specifies a real value corresponding to the right or bottom end of the scale. This value may be either less than or greater than the <b>-from</b> option.</dd>
</dl>

<pre>Command-Line Name:	<b>-value</b>
Database Name:	<b>value</b>
Database Class:	<b>Value</b></pre>
<dl> 
 
<dd>Specifies the current floating-point value of the variable. If <b>-variable</b> is set to an existing variable, specifying <b>-value</b> has no effect (the variable value takes precedence).</dd>
</dl>

<pre>Command-Line Name:	<b>-variable</b>
Database Name:	<b>variable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>Specifies the name of a global variable to link to the scale. Whenever the value of the variable changes, the scale will update to reflect this value. Whenever the scale is manipulated interactively, the variable will be modified to reflect the scale's new value.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<dl> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the specified <i>option</i>; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>configure </b>?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Modify or query widget options; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>get </b>?<i>x y</i>?</dt> 
<dd>Get the current value of the <b>-value</b> option, or the value corresponding to the coordinates <i>x,y</i> if they are specified. <i>X</i> and <i>y</i> are pixel coordinates relative to the scale widget origin.</dd> 
<dt><i>pathName </i><b>identify </b><i>x y</i></dt> 
<dd>Returns the name of the element at position <i>x</i>, <i>y</i>. See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>instate </b><i>statespec</i> ?<i>script</i>?</dt> 
<dd>Test the widget state; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>set </b><i>value</i></dt> 
<dd>Set the value of the widget (i.e. the <b>-value</b> option) to <i>value</i>. The value will be clipped to the range given by the <b>-from</b> and <b>-to</b> options. Note that setting the linked variable (i.e. the variable named in the <b>-variable</b> option) does not cause such clipping.</dd> 
<dt><i>pathName </i><b>state</b> ?<i>stateSpec</i>?</dt> 
<dd>Modify or query the widget state; see <i>ttk::widget(3tk)</i>.</dd>
</dl> <h2>INTERNAL COMMANDS</h2>
<dl> 
<dt><i>pathName </i><b>coords </b>?<i>value</i>?</dt> 
<dd>Get the coordinates corresponding to <i>value</i>, or the coordinates corresponding to the current value of the <b>-value</b> option if <i>value</i> is omitted.</dd>
</dl> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::scale</b> is <b>TScale</b>.</p>
<p>Dynamic states: <b>active</b>.</p>
<p><b>TScale</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-borderwidth</b> <i>amount</i> <br/> <b>-darkcolor</b> <i>color</i> <br/> <b>-groovewidth</b> <i>amount</i> <br/> <b>-lightcolor</b> <i>color</i> <br/> <b>-sliderwidth</b> <i>amount</i> <br/> <b>-troughcolor</b> <i>color</i> <br/> <b>-troughrelief</b> <i>relief</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), scale(3tk)</p> <h2>KEYWORDS</h2>
<p>scale, slider, trough, widget</p>
