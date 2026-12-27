---
title: "ttk_menubutton(3)"
name: "ttk_menubutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_menubutton/"
description: "ttk::menubutton – Widget that pops down a menu when pressed"
---

<p>ttk::menubutton – Widget that pops down a menu when pressed</p> <h2>SYNOPSIS</h2>
<p>ttk::menubutton pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::menubutton</b> widget displays a textual label and/or image, and displays a menu when pressed.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-compound	-cursor</b>
<b>-image	-state	-style</b>
<b>-takefocus	-text	-textvariable</b>
<b>-underline	-width</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-direction</b>
Database Name:	<b>direction</b>
Database Class:	<b>Direction</b></pre>
<dl> 
 
<dd>Specifies where the menu is to be popped up relative to the menubutton. One of: <b>above</b>, <b>below</b>, <b>left</b>, <b>right</b>, or <b>flush</b>. The default is <b>below</b>. <b>flush</b> pops the menu up directly over the menubutton.</dd>
</dl>

<pre>Command-Line Name:	<b>-menu</b>
Database Name:	<b>menu</b>
Database Class:	<b>Menu</b></pre>
<dl> 
 
<dd>Specifies the path name of the menu associated with the menubutton. To be on the safe side, the menu ought to be a direct child of the menubutton.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>Menubutton widgets support the standard <b>cget</b>, <b>configure</b>, <b>identify</b>, <b>instate</b>, and <b>state</b> methods. No other widget methods are used.</p> <h2>STANDARD STYLES</h2>
<p><b>Ttk::menubutton</b> widgets support the <b>Toolbutton</b> style in all standard themes, which is useful for creating widgets for toolbars.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::menubutton</b> is <b>TMenubutton</b>.</p>
<p>Dynamic states: <b>active</b>, <b>disabled</b>, <b>readonly</b>.</p>
<p><b>TMenubutton</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-arrowsize</b> <i>amount</i> <br/> <b>-background</b> <i>color</i> <br/> <b>-compound</b> <i>compound</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-font</b> <i>font</i> <br/> <b>-padding</b> <i>padding</i> <br/> <b>-relief</b> <i>relief</i> <br/> <b>-width</b> <i>amount</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), menu(3tk), menubutton(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, button, menu</p>
