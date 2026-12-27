---
title: "ttk_radiobutton(3)"
name: "ttk_radiobutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_radiobutton/"
description: "ttk::radiobutton – Mutually exclusive option widget"
---

<p>ttk::radiobutton – Mutually exclusive option widget</p> <h2>SYNOPSIS</h2>
<p>ttk::radiobutton pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>ttk::radiobutton</b> widgets are used in groups to show or change a set of mutually-exclusive options. Radiobuttons are linked to a Tcl variable, and have an associated value; when a radiobutton is clicked, it sets the variable to its associated value.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-compound	-cursor</b>
<b>-image	-state	-style</b>
<b>-takefocus	-text	-textvariable</b>
<b>-underline	-width</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>A Tcl script to evaluate whenever the widget is invoked.</dd>
</dl>

<pre>Command-Line Name:	<b>-value</b>
Database Name:	<b>Value</b>
Database Class:	<b>Value</b></pre>
<dl> 
 
<dd>The value to store in the associated <b>-variable</b> when the widget is selected.</dd>
</dl>

<pre>Command-Line Name:	<b>-variable</b>
Database Name:	<b>variable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>The name of a global variable whose value is linked to the widget. Default value is <b>::selectedButton</b>.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>In addition to the standard <b>cget</b>, <b>configure</b>, <b>identify</b>, <b>instate</b>, and <b>state</b> commands, radiobuttons support the following additional widget commands:</p>
<dl> 
<dt><i>pathname</i><b> invoke</b></dt> 
<dd>Sets the <b>-variable</b> to the <b>-value</b>, selects the widget, and evaluates the associated <b>-command</b>. Returns the result of the <b>-command</b>, or the empty string if no <b>-command</b> is specified.</dd>
</dl> <h2>WIDGET STATES</h2>
<p>The widget does not respond to user input if the <b>disabled</b> state is set. The widget sets the <b>selected</b> state whenever the linked <b>-variable</b> is set to the widget's <b>-value</b>, and clears it otherwise. The widget sets the <b>alternate</b> state whenever the linked <b>-variable</b> is unset. (The <b>alternate</b> state may be used to indicate a “tri-state” or “indeterminate” selection.)</p> <h2>STANDARD STYLES</h2>
<p><b>Ttk::radiobutton</b> widgets support the <b>Toolbutton</b> style in all standard themes, which is useful for creating widgets for toolbars.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::radiobutton</b> is <b>TRadiobutton</b>.</p>
<p>Dynamic states: <b>active</b>, <b>alternate</b>, <b>disabled</b>, <b>pressed</b>, <b>readonly</b>, <b>selected</b>.</p>
<p><b>TRadiobutton</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-compound</b> <i>compound</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-indicatorbackground</b> <i>color</i> <br/> <b>-indicatorcolor</b> <i>color</i> <br/> <b>-indicatormargin</b> <i>padding</i> <br/> <b>-indicatorrelief</b> <i>relief</i> <br/> <b>-padding</b> <i>padding</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::checkbutton(3tk), radiobutton(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, button, option</p>
