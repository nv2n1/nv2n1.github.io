---
title: "ttk_panedwindow(3)"
name: "ttk_panedwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_panedwindow/"
description: "ttk::panedwindow – Multi-pane container window"
---

<p>ttk::panedwindow – Multi-pane container window</p> <h2>SYNOPSIS</h2>
<pre><code>ttk::panedwindow pathname ?options?
pathname add window ?options...?
pathname insert index window ?options...?
</code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::panedwindow</b> widget displays a number of subwindows, stacked either vertically or horizontally. The user may adjust the relative sizes of the subwindows by dragging the sash between panes.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-takefocus</b>
<b>-style</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-orient</b>
Database Name:	<b>orient</b>
Database Class:	<b>Orient</b></pre>
<dl> 
 
<dd>Specifies the orientation of the window. If <b>vertical</b>, subpanes are stacked top-to-bottom; if <b>horizontal</b>, subpanes are stacked left-to-right.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>If present and greater than zero, specifies the desired width of the widget in pixels. Otherwise, the requested width is determined by the width of the managed windows.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>If present and greater than zero, specifies the desired height of the widget in pixels. Otherwise, the requested height is determined by the height of the managed windows.</dd>
</dl> <h2>PANE OPTIONS</h2>
<p>The following options may be specified for each pane:</p>

<pre>Command-Line Name:	<b>-weight</b>
Database Name:	<b>weight</b>
Database Class:	<b>Weight</b></pre>
<dl> 
 
<dd>An integer specifying the relative stretchability of the pane. When the paned window is resized, the extra space is added or subtracted to each pane proportionally to its <b>-weight</b>.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>Supports the standard <b>configure</b>, <b>cget</b>, <b>state</b>, and <b>instate</b> commands; see <i>ttk::widget(3tk)</i> for details. Additional commands:</p>
<dl> 
<dt><i>pathname </i><b>add </b><i>subwindow options...</i></dt> 
<dd>Adds a new pane to the window. See <b>PANE OPTIONS</b> for the list of available options.</dd> 
<dt><i>pathname </i><b>forget </b><i>pane</i></dt> 
<dd>Removes the specified subpane from the widget. <i>pane</i> is either an integer index or the name of a managed subwindow.</dd> 
<dt><i>pathname </i><b>identify </b><i>component x y</i></dt> 
<dd>Returns the name of the element under the point given by <i>x</i> and <i>y</i>, or the empty string if no component is present at that location. If <i>component</i> is omitted, it defaults to <b>sash</b>. The following subcommands are supported:</dd>
</dl> <dl> 
<dt><i>pathname </i><b>identify element </b><i>x y</i></dt> 
<dd>Returns the name of the element at the specified location.</dd> 
<dt><i>pathname </i><b>identify sash </b><i>x y</i></dt> 
<dd>Returns the index of the sash at the specified location.</dd>
</dl> <dl> 
<dt><i>pathname </i><b>insert </b><i>pos subwindow options...</i></dt> 
<dd>Inserts a pane at the specified position. <i>pos</i> is either the string <b>end</b>, an integer index, or the name of a managed subwindow. If <i>subwindow</i> is already managed by the paned window, moves it to the specified position. See <b>PANE OPTIONS</b> for the list of available options.</dd> 
<dt><i>pathname </i><b>pane </b><i>pane -option </i>?<i>value </i>?<i>-option value...</i></dt> 
<dd>Query or modify the options of the specified <i>pane</i>, where <i>pane</i> is either an integer index or the name of a managed subwindow. If no <i>-option</i> is specified, returns a dictionary of the pane option values. If one <i>-option</i> is specified, returns the value of that <i>option</i>. Otherwise, sets the <i>-option</i>s to the corresponding <i>value</i>s.</dd> 
<dt><i>pathname </i><b>panes</b></dt> 
<dd>Returns the list of all windows managed by the widget, in the index order of their associated panes.</dd> 
<dt><i>pathname </i><b>sashpos </b><i>index</i> ?<i>newpos</i>?</dt> 
<dd>If <i>newpos</i> is specified, sets the position of sash number <i>index</i>. May adjust the positions of adjacent sashes to ensure that positions are monotonically increasing. Sash positions are further constrained to be between 0 and the total size of the widget. Returns the new position of sash number <i>index</i>.</dd>
</dl>
<p>The panedwindow widget also supports the following generic <b>ttk::widget</b> widget subcommands (see <i>ttk::widget(3tk)</i> for details):</p> <pre><b>cget</b>	<b>configure</b>
<b>instate</b>	<b>state</b></pre>  <h2>VIRTUAL EVENTS</h2>
<p>The panedwindow widget generates an <b>&lt;&lt;EnteredChild&gt;&gt;</b> virtual event on LeaveNotify/NotifyInferior events.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::panedwindow</b> is <b>TPanedwindow</b>. The sash has a class name of <b>Sash</b>.</p>
<p><b>TPanedwindow</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i></p>
<p><b>Sash</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-gripcount</b> <i>count</i> <br/> <b>-handlepad</b> <i>amount</i> <br/> <b>-handlesize</b> <i>amount</i> <br/> <b>-lightcolor</b> <i>color</i> <br/> <b>-sashpad</b> <i>amount</i> <br/> <b>-sashrelief</b> <i>relief</i> <br/> <b>-sashthickness</b> <i>amount</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::notebook(3tk), panedwindow(3tk)</p>
