---
title: "ttk_separator(3)"
name: "ttk_separator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_separator/"
description: "ttk::separator – Separator bar"
---

<p>ttk::separator – Separator bar</p> <h2>SYNOPSIS</h2>
<p>ttk::separator pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::separator</b> widget displays a horizontal or vertical separator bar.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor</b>
<b>-style	-takefocus</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-orient</b>
Database Name:	<b>orient</b>
Database Class:	<b>Orient</b></pre>
<dl> 
 
<dd>One of <b>horizontal</b> or <b>vertical</b>. Specifies the orientation of the separator.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>Separator widgets support the standard <b>cget</b>, <b>configure</b>, <b>identify</b>, <b>instate</b>, and <b>state</b> methods. No other widget methods are used.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::separator</b> is <b>TSeparator</b>.</p>
<p><b>TSeparator</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk)</p> <h2>KEYWORDS</h2>
<p>widget, separator</p>
