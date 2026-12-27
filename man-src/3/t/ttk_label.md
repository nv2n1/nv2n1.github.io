---
title: "ttk_label(3)"
name: "ttk_label"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_label/"
description: "ttk::label – Display a text string and/or image"
---

<p>ttk::label – Display a text string and/or image</p> <h2>SYNOPSIS</h2>
<p>ttk::label pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::label</b> widget displays a textual label and/or image. The label may be linked to a Tcl variable to automatically change the displayed text.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-compound	-cursor</b>
<b>-image	-padding	-state</b>
<b>-style	-takefocus	-text</b>
<b>-textvariable	-underline	-width</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-anchor</b>
Database Name:	<b>anchor</b>
Database Class:	<b>Anchor</b></pre>
<dl> 
 
<dd>Specifies how the information in the widget is positioned relative to the inner margins. Legal values are <b>n</b>, <b>ne</b>, <b>e</b>, <b>se</b>, <b>s</b>, <b>sw</b>, <b>w</b>, <b>nw</b>, and <b>center</b>. See also <b>-justify</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-background</b>
Database Name:	<b>frameColor</b>
Database Class:	<b>FrameColor</b></pre>
<dl> 
 
<dd>The widget's background color. If unspecified, the theme default is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-font</b>
Database Name:	<b>font</b>
Database Class:	<b>Font</b></pre>
<dl> 
 
<dd>Font to use for label text.</dd>
</dl>

<pre>Command-Line Name:	<b>-foreground</b>
Database Name:	<b>textColor</b>
Database Class:	<b>TextColor</b></pre>
<dl> 
 
<dd>The widget's foreground color. If unspecified, the theme default is used.</dd>
</dl>

<pre>Command-Line Name:	<b>-justify</b>
Database Name:	<b>justify</b>
Database Class:	<b>Justify</b></pre>
<dl> 
 
<dd>If there are multiple lines of text, specifies how the lines are laid out relative to one another. One of <b>left</b>, <b>center</b>, or <b>right</b>. See also <b>-anchor</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-relief</b>
Database Name:	<b>relief</b>
Database Class:	<b>Relief</b></pre>
<dl> 
 
<dd>Specifies the 3-D effect desired for the widget border. Valid values are <b>flat</b>, <b>groove</b>, <b>raised</b>, <b>ridge</b>, <b>solid</b>, and <b>sunken</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-wraplength</b>
Database Name:	<b>wrapLength</b>
Database Class:	<b>WrapLength</b></pre>
<dl> 
 
<dd>Specifies the maximum line length (in pixels). If this option is less than or equal to zero, then automatic wrapping is not performed; otherwise the text is split into lines such that no line is longer than the specified value.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>Supports the standard widget commands <b>configure</b>, <b>cget</b>, <b>identify</b>, <b>instate</b>, and <b>state</b>; see <i>ttk::widget(3tk)</i>.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::label</b> is <b>TLabel</b>.</p>
<p>Dynamic states: <b>disabled</b>, <b>readonly</b>.</p>
<p><b>TLabel</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-compound</b> <i>compound</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-font</b> <i>font</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), label(3tk)</p>
