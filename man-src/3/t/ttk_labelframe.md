---
title: "ttk_labelframe(3)"
name: "ttk_labelframe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_labelframe/"
description: "ttk::labelframe – Container widget with optional label"
---

<p>ttk::labelframe – Container widget with optional label</p> <h2>SYNOPSIS</h2>
<p>ttk::labelframe pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::labelframe</b> widget is a container used to group other widgets together. It has an optional label, which may be a plain text string or another widget.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-padding</b>
<b>-style	-takefocus</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>If specified, the widget's requested height in pixels. (See <i>ttk::frame(3tk)</i> for further notes on <b>-width</b> and <b>-height</b>).</dd>
</dl>

<pre>Command-Line Name:	<b>-labelanchor</b>
Database Name:	<b>labelAnchor</b>
Database Class:	<b>LabelAnchor</b></pre>
<dl> 
 
<dd>Specifies where to place the label. Allowed values are (clockwise from the top upper left corner): <b>nw</b>, <b>n</b>, <b>ne</b>, <b>en</b>, <b>e</b>, <b>es</b>, <b>se</b>, <b>s</b>,<b>sw</b>, <b>ws</b>, <b>w</b> and <b>wn</b>. The default value is theme-dependent.</dd>
</dl>

<pre>Command-Line Name:	<b>-labelwidget</b>
Database Name:	<b>labelWidget</b>
Database Class:	<b>LabelWidget</b></pre>
<dl> 
 
<dd>The name of a widget to use for the label. If set, overrides the <b>-text</b> option. The <b>-labelwidget</b> must be a child of the <b>labelframe</b> widget or one of the <b>labelframe</b>'s ancestors, and must belong to the same top-level widget as the <b>labelframe</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-text</b>
Database Name:	<b>text</b>
Database Class:	<b>Text</b></pre>
<dl> 
 
<dd>Specifies the text of the label.</dd>
</dl>

<pre>Command-Line Name:	<b>-underline</b>
Database Name:	<b>underline</b>
Database Class:	<b>Underline</b></pre>
<dl> 
 
<dd>If set, specifies the integer index (0-based) of a character to underline in the text string. The underlined character is used for mnemonic activation. Mnemonic activation for a <b>ttk::labelframe</b> sets the keyboard focus to the first child of the <b>ttk::labelframe</b> widget.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>If specified, the widget's requested width in pixels.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>Supports the standard widget commands <b>configure</b>, <b>cget</b>, <b>identify</b>, <b>instate</b>, and <b>state</b>; see <i>ttk::widget(3tk)</i>.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::labelframe</b> is <b>TLabelframe</b>. The text label has a class of <b>TLabelframe.Label</b>.</p>
<p>Dynamic states: <b>disabled</b>, <b>readonly</b>.</p>
<p><b>TLabelframe</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-borderwidth</b> <i>amount</i> <br/> <b>-darkcolor</b> <i>color</i> <br/> <b>-labelmargins</b> <i>amount</i> <br/> <b>-labeloutside</b> <i>boolean</i> <br/> <b>-lightcolor</b> <i>color</i> <br/> <b>-relief</b> <i>relief</i></p>
<p><b>TLabelframe.Label</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-font</b> <i>font</i> <br/> <b>-foreground</b> <i>color</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::frame(3tk), labelframe(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, frame, container, label, groupbox</p>
