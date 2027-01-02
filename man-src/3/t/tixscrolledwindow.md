---
title: "tixScrolledWindow(3)"
name: "tixscrolledwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixscrolledwindow/"
description: "tixScrolledWindow – Create and manipulate Tix ScrolledWindow widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixScrolledWindow - Create and manipulate Tix ScrolledWindow widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixScrolledWindow pathName ?options? -anchor -background -cursor -relief -borderWidth</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-height</b> <i>height</i>] Specifies the desired height for the window, in pixels. [<b>-scrollbar</b> <i>scrollbar</i>] Specifies the display policy of the scrollbars. The following values are recognized:</p> <dl> 
<dt><b>auto </b>?<i>+x</i>? ?<i>-x</i>? ?<i>+y</i>? ?<i>-y</i>?</dt> 
<dd>When <b>-scrollbar</b> is set to &quot;<b>auto</b>&quot;, the scrollbars are shown only when needed. Additional modifiers can be used to force a scrollbar to be shown or hidden. For example, &quot;<b>auto -y</b>&quot; means the horizontal scrollbar should be shown when needed but the vertical scrollbar should always be hidden; &quot;<b>auto +x</b>&quot; means the vertical scrollbar should be shown when needed but the horizontal scrollbar should always be shown, and so on.</dd> 
<dt><b>both</b></dt> 
<dd>Both scrollbars are shown</dd> 
<dt><b>none</b></dt> 
<dd>The scrollbars are never shown.</dd> 
<dt><b>x</b></dt> 
<dd>Only the horizontal scrollbar is shown;</dd> 
<dt><b>y</b></dt> 
<dd>Only the vertical scrollbar is shown.</dd>
</dl><p>[<b>-width</b> <i>width</i>] Specifies the desired width for the window, in pixels. [<b>-xscrollincrement</b> <i>xScrollIncrement</i>] Specifies by how much the window should be scrolled in the horizontal direction when the user presses the arrows in the horizontal scrollbar. In Pixels. [<b>-yscrollincrement</b> <i>yScrollIncrement</i>] Specifies by how much the window should be scrolled in the vertical direction when the user presses the arrows in the horizontal scrollbar. In pixels.</p><h2>SUBWIDGETS</h2>
<pre>Name:		<b>hsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizontal scrollbar subwidget.</dd>
</dl>

<pre>Name:		<b>window</b>
Class:		<b>Frame</b></pre>
<dl> 
 
<dd>The frame subwidget which is scrolled by the ScrolledWindow widget.</dd>
</dl>

<pre>Name:		<b>vsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertical scrollbar subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixScrolledWindow</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a ScrolledWindow widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ScrolledWindow widget such as its cursor and relief.</p> <h2>CREATING WIDGETS INSIDE A SCROLLEDWINDOW WIDGET</h2>
<p>To create widgets inside a ScrolledWindow widget, one must create the new widgets relative to the <b>window</b> subwidget and manage them inside the <b>window</b> subwidget. An error will be generated if one tries to create widgets as immediate children of the ScrolledWindow. For example: the following is correct code, which creates new widgets inside the window subwidget:</p>

<pre>    tixScrolledWindow .w; pack .w
    set f [.w subwidget window]
    button $f.b -text hi -width 40 -height 40
    pack $f.b</pre>
<p>The following example code is <i>incorrect</i> because it tries to create immediate children of the ScrolledWindow <b>.w</b>:</p>

<pre>    tixScrolledWindow .w; pack .w
    button .w.b -text hi -width 40 -height 40
    pack .w.b</pre> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixScrolledWindow</b> command creates a new Tcl command whose name is the same as the path name of the ScrolledWindow widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ScrolledWindow widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ScrolledWindow widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixScrolledWindow</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixScrolledWindow</b> command.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no additional arguments are given, returns the pathname of the subwidget of the specified name. <p>When no additional arguments are given, the widget command of the specified subwidget will be called with these parameters.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
