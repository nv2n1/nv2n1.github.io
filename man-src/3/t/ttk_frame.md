---
title: "ttk_frame(3)"
name: "ttk_frame"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_frame/"
description: "ttk::frame – Simple container widget"
---

<p>ttk::frame – Simple container widget</p> <h2>SYNOPSIS</h2>
<p>ttk::frame pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::frame</b> widget is a container, used to group other widgets together.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-padding</b>
<b>-style	-takefocus</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-borderwidth</b>
Database Name:	<b>borderWidth</b>
Database Class:	<b>BorderWidth</b></pre>
<dl> 
 
<dd>The desired width of the widget border. Defaults to 0. May be ignored depending on the theme used.</dd>
</dl>

<pre>Command-Line Name:	<b>-relief</b>
Database Name:	<b>relief</b>
Database Class:	<b>Relief</b></pre>
<dl> 
 
<dd>One of the standard Tk border styles: <b>flat</b>, <b>groove</b>, <b>raised</b>, <b>ridge</b>, <b>solid</b>, or <b>sunken</b>. Defaults to <b>flat</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>If specified, the widget's requested width in pixels.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>If specified, the widget's requested height in pixels.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>Supports the standard widget commands <b>configure</b>, <b>cget</b>, <b>identify</b>, <b>instate</b>, and <b>state</b>; see <i>ttk::widget(3tk)</i>.</p> <h2>NOTES</h2>
<p>Note that if the <b>pack</b>, <b>grid</b>, or other geometry managers are used to manage the children of the <b>frame</b>, by the GM's requested size will normally take precedence over the <b>frame</b> widget's <b>-width</b> and <b>-height</b> options. <b>pack propagate</b> and <b>grid propagate</b> can be used to change this.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::frame</b> is <b>TFrame</b>.</p>
<p><b>TFrame</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-relief</b> <i>relief</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>BINDINGS</h2>
<p>When a new <b>ttk::frame</b> is created, it has no default event bindings; <b>ttk::frame</b>s are not intended to be interactive.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::labelframe(3tk), frame(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, frame, container</p>
