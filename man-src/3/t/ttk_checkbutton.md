---
title: "ttk_checkbutton(3)"
name: "ttk_checkbutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_checkbutton/"
description: "ttk::checkbutton – On/off widget"
---

<p>ttk::checkbutton – On/off widget</p> <h2>SYNOPSIS</h2>
<p>ttk::checkbutton pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::checkbutton</b> widget is used to show or change a setting. It has two states, selected and deselected. The state of the checkbutton may be linked to a Tcl variable.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-compound	-cursor</b>
<b>-image	-state	-style</b>
<b>-takefocus	-text	-textvariable</b>
<b>-underline	-width</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>A Tcl script to execute whenever the widget is invoked.</dd>
</dl>

<pre>Command-Line Name:	<b>-offvalue</b>
Database Name:	<b>offValue</b>
Database Class:	<b>OffValue</b></pre>
<dl> 
 
<dd>The value to store in the associated <b>-variable</b> when the widget is deselected. Defaults to <b>0</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-onvalue</b>
Database Name:	<b>onValue</b>
Database Class:	<b>OnValue</b></pre>
<dl> 
 
<dd>The value to store in the associated <b>-variable</b> when the widget is selected. Defaults to <b>1</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-variable</b>
Database Name:	<b>variable</b>
Database Class:	<b>Variable</b></pre>
<dl> 
 
<dd>The name of a global variable whose value is linked to the widget. Defaults to the widget pathname if not specified.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>In addition to the standard <b>cget</b>, <b>configure</b>, <b>identify</b>, <b>instate</b>, and <b>state</b> commands, checkbuttons support the following additional widget commands:</p>
<dl> 
<dt><i>pathname</i><b> invoke</b></dt> 
<dd>Toggles between the selected and deselected states and evaluates the associated <b>-command</b>. If the widget is currently selected, sets the <b>-variable</b> to the <b>-offvalue</b> and deselects the widget; otherwise, sets the <b>-variable</b> to the <b>-onvalue</b> Returns the result of the <b>-command</b>.</dd>
</dl> <h2>WIDGET STATES</h2>
<p>The widget does not respond to user input if the <b>disabled</b> state is set. The widget sets the <b>selected</b> state whenever the linked <b>-variable</b> is set to the widget's <b>-onvalue</b>, and clears it otherwise. The widget sets the <b>alternate</b> state whenever the linked <b>-variable</b> is unset. (The <b>alternate</b> state may be used to indicate a “tri-state” or “indeterminate” selection.)</p> <h2>STANDARD STYLES</h2>
<p><b>Ttk::checkbutton</b> widgets support the <b>Toolbutton</b> style in all standard themes, which is useful for creating widgets for toolbars.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::checkbutton</b> is <b>TCheckbutton</b>.</p>
<p>Dynamic states: <b>active</b>, <b>alternate</b>, <b>disabled</b>, <b>pressed</b>, <b>selected</b>, <b>readonly</b>.</p>
<p><b>TCheckbutton</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-compound</b> <i>compound</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-indicatorbackground</b> <i>color</i> <br/> <b>-indicatorcolor</b> <i>color</i> <br/> <b>-indicatormargin</b> <i>padding</i> <br/> <b>-indicatorrelief</b> <i>relief</i> <br/> <b>-padding</b> <i>padding</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::radiobutton(3tk), checkbutton(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, button, toggle, check, option</p>
