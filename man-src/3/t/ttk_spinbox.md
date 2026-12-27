---
title: "ttk_spinbox(3)"
name: "ttk_spinbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_spinbox/"
description: "ttk::spinbox – Selecting text field widget"
---

<p>ttk::spinbox – Selecting text field widget</p> <h2>SYNOPSIS</h2>
<p>ttk::spinbox pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::spinbox</b> widget is a <b>ttk::entry</b> widget with built-in up and down buttons that are used to either modify a numeric value or to select among a set of values. The widget implements all the features of the <b>ttk::entry</b> widget including support of the <b>-textvariable</b> option to link the value displayed by the widget to a Tcl variable.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-state</b>
<b>-style	-takefocus	-xscrollcommand</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-validate	-validatecommand</b></pre>
<p>See the <b>ttk_entry</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be invoked whenever a spinbutton is invoked.</dd>
</dl>

<pre>Command-Line Name:	<b>-format</b>
Database Name:	<b>format</b>
Database Class:	<b>Format</b></pre>
<dl> 
 
<dd>Specifies an alternate format to use when setting the string value when using the <b>-from</b> and <b>-to</b> range. This must be a format specifier of the form <b>%&lt;pad&gt;.&lt;pad&gt;f</b>, as it will format a floating-point number.</dd>
</dl>

<pre>Command-Line Name:	<b>-from</b>
Database Name:	<b>from</b>
Database Class:	<b>From</b></pre>
<dl> 
 
<dd>A floating-point value specifying the lowest value for the spinbox. This is used in conjunction with <b>-to</b> and <b>-increment</b> to set a numerical range.</dd>
</dl>

<pre>Command-Line Name:	<b>-increment</b>
Database Name:	<b>increment</b>
Database Class:	<b>Increment</b></pre>
<dl> 
 
<dd>A floating-point value specifying the change in value to be applied each time one of the widget spin buttons is pressed. The up button applies a positive increment, the down button applies a negative increment.</dd>
</dl>

<pre>Command-Line Name:	<b>-to</b>
Database Name:	<b>to</b>
Database Class:	<b>To</b></pre>
<dl> 
 
<dd>A floating-point value specifying the highest permissible value for the widget. See also <b>-from</b> and <b>-increment</b>. range.</dd>
</dl>

<pre>Command-Line Name:	<b>-values</b>
Database Name:	<b>values</b>
Database Class:	<b>Values</b></pre>
<dl> 
 
<dd>This must be a Tcl list of values. If this option is set then this will override any range set using the <b>-from</b>, <b>-to</b> and <b>-increment</b> options. The widget will instead use the values specified beginning with the first value.</dd>
</dl>

<pre>Command-Line Name:	<b>-wrap</b>
Database Name:	<b>wrap</b>
Database Class:	<b>Wrap</b></pre>
<dl> 
 
<dd>Must be a proper boolean value. If on, the spinbox will wrap around the values of data in the widget.</dd>
</dl> <h2>INDICES</h2>
<p>See the <b>ttk::entry</b> manual for information about indexing characters.</p> <h2>VALIDATION</h2>
<p>See the <b>ttk::entry</b> manual for information about using the <b>-validate</b> and <b>-validatecommand</b> options.</p> <h2>WIDGET COMMAND</h2>
<p>The following subcommands are possible for spinbox widgets in addition to the commands described for the <b>ttk::entry</b> widget:</p>
<dl> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the spinbox's current value.</dd> 
<dt><i>pathName </i><b>set </b><i>value</i></dt> 
<dd>Set the spinbox string to <i>value</i>. If a <b>-format</b> option has been configured then this format will be applied. If formatting fails or is not set or the <b>-values</b> option has been used then the value is set directly.</dd>
</dl> <h2>VIRTUAL EVENTS</h2>
<p>The spinbox widget generates a <b>&lt;&lt;Increment&gt;&gt;</b> virtual event when the user presses &lt;Up&gt;, and a <b>&lt;&lt;Decrement&gt;&gt;</b> virtual event when the user presses &lt;Down&gt;.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::spinbox</b> is <b>TSpinbox</b>.</p>
<p>Dynamic states: <b>active</b>, <b>disabled</b>, <b>focus</b>, <b>readonly</b>.</p>
<p><b>TSpinbox</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-arrowcolor</b> <i>color</i> <br/> <b>-arrowsize</b> <i>amount</i> <br/> <b>-background</b> <i>color</i></p>
<p>For backwards compatibility, when using the aqua theme (for macOS), this option behaves as an alias for the <b>-fieldbackground</b> provided that no value is specified for <b>-fieldbackground</b>. Otherwise it is ignored.</p><p><b>-bordercolor</b> <i>color</i>
<br/>
<b>-darkcolor</b> <i>color</i>
<br/>
<b>-fieldbackground</b> <i>color</i>
<br/>
<b>-foreground</b> <i>color</i>
<br/>
<b>-insertcolor</b> <i>color</i>
<br/>
<b>-insertwidth</b> <i>amount</i>
<br/>
<b>-lightcolor</b> <i>color</i>
<br/>
<b>-padding</b> <i>padding</i>
<br/>
<b>-selectbackground</b> <i>color</i>
<br/>
<b>-selectforeground</b> <i>color</i></p><p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::entry(3tk), spinbox(3tk)</p> <h2>KEYWORDS</h2>
<p>entry, spinbox, widget, text field</p>
