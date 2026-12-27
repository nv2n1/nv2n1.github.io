---
title: "ttk_progressbar(3)"
name: "ttk_progressbar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_progressbar/"
description: "ttk::progressbar – Provide progress feedback"
---

<p>ttk::progressbar – Provide progress feedback</p> <h2>SYNOPSIS</h2>
<p>ttk::progressbar pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::progressbar</b> widget shows the status of a long-running operation. They can operate in two modes: <i>determinate</i> mode shows the amount completed relative to the total amount of work to be done, and <i>indeterminate</i> mode provides an animated display to let the user know that something is happening.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-takefocus</b>
<b>-style</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-length</b>
Database Name:	<b>length</b>
Database Class:	<b>Length</b></pre>
<dl> 
 
<dd>Specifies the length of the long axis of the progress bar (width if horizontal, height if vertical).</dd>
</dl>

<pre>Command-Line Name:	<b>-maximum</b>
Database Name:	<b>maximum</b>
Database Class:	<b>Maximum</b></pre>
<dl> 
 
<dd>A floating point number specifying the maximum <b>-value</b>. Defaults to 100.</dd>
</dl>

<pre>Command-Line Name:	<b>-mode</b>
Database Name:	<b>mode</b>
Database Class:	<b>Mode</b></pre>
<dl> 
 
<dd>One of <b>determinate</b> or <b>indeterminate</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-orient</b>
Database Name:	<b>orient</b>
Database Class:	<b>Orient</b></pre>
<dl> 
 
<dd>One of <b>horizontal</b> or <b>vertical</b>. Specifies the orientation of the progress bar.</dd>
</dl>

<pre>Command-Line Name:	<b>-phase</b>
Database Name:	<b>phase</b>
Database Class:	<b>Phase</b></pre>
<dl> 
 
<dd>Read-only option. The widget periodically increments the value of this option whenever the <b>-value</b> is greater than 0 and, in <i>determinate</i> mode, less than <b>-maximum</b>. This option may be used by the current theme to provide additional animation effects.</dd>
</dl>

<pre>Command-Line Name:	<b>-value</b>
Database Name:	<b>value</b>
Database Class:	<b>Value</b></pre>
<dl> 
 
<dd>The current value of the progress bar. In <i>determinate</i> mode, this represents the amount of work completed. In <i>indeterminate</i> mode, it is interpreted modulo <b>-maximum</b>; that is, the progress bar completes one “cycle” when the <b>-value</b> increases by <b>-maximum</b>. If <b>-variable</b> is set to an existing variable, specifying <b>-value</b> has no effect (the variable value takes precedence).</dd>
</dl>

<pre>Command-Line Name:	<b>-variable</b>
Database Name:	<b>variable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>The name of a global Tcl variable which is linked to the <b>-value</b>. If specified to an existing variable, the <b>-value</b> of the progress bar is automatically set to the value of the variable whenever the latter is modified.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<dl> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the specified <i>option</i>; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Modify or query widget options; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>identify </b><i>x y</i></dt> 
<dd>Returns the name of the element at position <i>x</i>, <i>y</i>. See <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>instate </b><i>statespec</i> ?<i>script</i>?</dt> 
<dd>Test the widget state; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>start</b> ?<i>interval</i>?</dt> 
<dd>Begin autoincrement mode: schedules a recurring timer event that calls <b>step</b> every <i>interval</i> milliseconds. If omitted, <i>interval</i> defaults to 50 milliseconds (20 steps/second).</dd> 
<dt><i>pathName </i><b>state</b> ?<i>stateSpec</i>?</dt> 
<dd>Modify or query the widget state; see <i>ttk::widget(3tk)</i>.</dd> 
<dt><i>pathName </i><b>step</b> ?<i>amount</i>?</dt> 
<dd>Increments the <b>-value</b> by <i>amount</i>. <i>amount</i> defaults to 1.0 if omitted.</dd> 
<dt><i>pathName </i><b>stop</b></dt> 
<dd>Stop autoincrement mode: cancels any recurring timer event initiated by <i>pathName </i><b>start</b>.</dd>
</dl> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::progressbar</b> is <b>TProgressbar</b>.</p>
<p><b>TProgressbar</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-darkcolor</b> <i>color</i> <br/> <b>-lightcolor</b> <i>color</i> <br/> <b>-maxphase</b></p>
<p>For the aqua theme.</p><p><b>-period</b></p><p>For the aqua theme.</p><p><b>-troughcolor</b> <i>color</i></p><p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk)</p>
