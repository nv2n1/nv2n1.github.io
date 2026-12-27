---
title: "ttk_button(3)"
name: "ttk_button"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_button/"
description: "ttk::button – Widget that issues a command when pressed"
---

<p>ttk::button – Widget that issues a command when pressed</p> <h2>SYNOPSIS</h2>
<p>ttk::button pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::button</b> widget displays a textual label and/or image, and evaluates a command when pressed.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-compound	-cursor</b>
<b>-image	-state	-style</b>
<b>-takefocus	-text	-textvariable</b>
<b>-underline	-width</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>A script to evaluate when the widget is invoked.</dd>
</dl>

<pre>Command-Line Name:	<b>-default</b>
Database Name:	<b>default</b>
Database Class:	<b>Default</b></pre>
<dl> 
 
<dd>May be set to one of <b>normal</b>, <b>active</b>, or <b>disabled</b>. In a dialog box, one button may be designated the “default” button (meaning, roughly, “the one that gets invoked when the user presses &lt;Enter&gt;”). <b>active</b> indicates that this is currently the default button; <b>normal</b> means that it may become the default button, and <b>disabled</b> means that it is not defaultable. The default is <b>normal</b>.</dd>
</dl> <p>Depending on the theme, the default button may be displayed with an extra highlight ring, or with a different border color.</p> <h2>WIDGET COMMAND</h2>
<p>In addition to the standard <b>cget</b>, <b>configure</b>, <b>identify</b>, <b>instate</b>, and <b>state</b> commands, buttons support the following additional widget commands:</p>
<dl> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Invokes the command associated with the button.</dd>
</dl> <h2>STANDARD STYLES</h2>
<p><b>Ttk::button</b> widgets support the <b>Toolbutton</b> style in all standard themes, which is useful for creating widgets for toolbars.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::button</b> is <b>TButton</b>.</p>
<p>Dynamic states: <b>active</b>, <b>disabled</b>, <b>pressed</b>, <b>readonly</b>.</p>
<p><b>TButton</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-anchor</b> <i>anchor</i> <br/> <b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-compound</b> <i>compound</i> <br/> <b>-darkcolor</b> <i>color</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-font</b> <i>font</i> <br/> <b>-highlightcolor</b> <i>color</i> <br/> <b>-highlightthickness</b> <i>amount</i> <br/> <b>-lightcolor</b> <i>color</i> <br/> <b>-padding</b> <i>padding</i> <br/> <b>-relief</b> <i>relief</i> <br/> <b>-shiftrelief</b> <i>amount</i></p>
<p><b>-shiftrelief</b> specifies how far the button contents are shifted down and right in the <i>pressed</i> state. This action provides additional skeumorphic feedback.</p><p><b>-width</b> <i>amount</i></p><p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), button(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, button, default, command</p>
