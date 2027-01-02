---
title: "tixScrolledListBox(3)"
name: "tixscrolledlistbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixscrolledlistbox/"
description: "tixScrolledListBox – Create and manipulate Tix ScrolledListBox widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixScrolledListBox - Create and manipulate Tix ScrolledListBox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixScrolledListBox pathName ?options? -anchor -background -cursor -relief -borderWidth</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-anchor</b> <i>anchor</i>] Specifies the alignment of the items inside the listbox subwidget. Only the values <b>w</b> and <b>e</b> are allowed. When set to <b>w</b>, the listbox is automatically aligned to the beginning of the items. When set to <b>e</b>, the listbox is automatically aligned to the end of the items. Automatically alignment only happens when the ScrolledListBox widget changes its size. [<b>-browsecmd</b> <i>browsecmd</i>] Specifies the command to be called when the user browses the elements inside the <b>listbox</b> subwidget (see the BINDINGS section below). [<b>-command</b> <i>command</i>] Specifies the command to be called when the user invokes the <b>listbox</b> subwidget (see the BINDINGS section below). [<b>-height</b> <i>height</i>] Specifies the desired height for the window, in pixels. [<b>-scrollbar</b> <i>scrollbar</i>] Specifies the display policy of the scrollbars. The following values are recognized:</p> <dl> 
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
</dl><p>[<b>-width</b> <i>width</i>] Specifies the desired width for the window, in pixels.</p><h2>SUBWIDGETS</h2>
<pre>Name:		<b>hsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizontal scrollbar subwidget.</dd>
</dl>

<pre>Name:		<b>listbox</b>
Class:		<b>Listbox</b></pre>
<dl> 
 
<dd>The listbox subwidget inside the ScrolledListBox widget.</dd>
</dl>

<pre>Name:		<b>vsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertical scrollbar subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixScrolledListBox</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a ScrolledListBox widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ScrolledListBox widget such as its cursor and relief.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixScrolledListBox</b> command creates a new Tcl command whose name is the same as the path name of the ScrolledListBox widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ScrolledListBox widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ScrolledListBox widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixScrolledListBox</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixScrolledListBox</b> command.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no additional arguments are given, returns the pathname of the subwidget of the specified name. <p>When no additional arguments are given, the widget command of the specified subwidget will be called with these parameters.</p> </dd>
</dl> <h2>BINDINGS</h2>
<dl> 
<dt>[1]</dt> 
<dd>If the <b>-browsecmd</b> option is set, the command which it referes to is called whenever a &lt;ButtonPress-1&gt; or a &lt;Motion-1&gt; event occurrs inside the <b>listbox</b> subwidget.</dd> 
<dt>[2]</dt> 
<dd>The command specified by the <b>-command</b> option is invoked when a &lt;Double-1&gt; event occurrs inside the <b>listbox</b> subwidget.</dd>
</dl> <h2>BUGS</h2>
<p>The capitalization of some of the commands names in Tix 3.x has been changed in Tix 4.0. All commands that ended with <b>box</b> have been changed to a capitalized <b>Box</b>. Hence, the command <b>tixScrolledListbox</b> in Tix 3.x has been changed to <b>tixScrolledListBox</b> in Tix 4.0</p> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
