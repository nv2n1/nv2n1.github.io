---
title: "tixCheckList(3)"
name: "tixchecklist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixchecklist/"
description: "tixCheckList – Create and manipulate tixCheckList widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixCheckList - Create and manipulate tixCheckList widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixCheckList pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixCheckList</b> class is derived from the <b>TixTree</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>TixCheckList</b> supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browseCmd</i>] Specifies a command to call whenever the user browses on an entry (usually by single-clicking on the entry). The command is called with one argument, the pathname of the entry. [<b>-command</b> <i>command</i>] Specifies a command to call whenever the user activates an entry (usually by double-clicking on the entry). The command is called with one argument, the pathname of the entry. [<b>-radio</b> <i>radio</i>] A Boolean value. If set to true, the user can select at most one item at a time; if set to false, the user can select as many items as possible.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>hlist</b>
Class:		<b>TixHList</b></pre>
<dl> 
 
<dd>The hierarchical listbox that displays the CheckList.</dd>
</dl>

<pre>Name:		<b>hsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizontal scrollbar subwidget.</dd>
</dl>

<pre>Name:		<b>vsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertical scrollbar subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixCheckList</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a CheckList widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the CheckList widget such as its cursor and relief.</p>
<p>The CheckList widget displays a list of items to be selected by the user. CheckList acts similarly to the Tk checkbutton or radiobutton widgets, except it is capable of handling many more items than checkbuttons or radiobuttons.</p>
<p>The items are contained in the <b>hlist</b> subwidget. Each item may be in one of the following status: <b>on</b> (indicated by a check bitmap), <b>off</b> (indicated by a cross bitmap) <b>default</b> (indicated by a gray box bitmap) or <b>none</b>, in which case the item will not be accompanied by a bitmap. The items whose status is <b>on</b>, <b>off</b> or <b>default</b> are called the <i>selectable</i> items and can be checked or crossed by the user. All selectable entries must be of the type <b>imagetext</b>.</p>
<p>The items whose status is <b>none</b> cannot be checked or crossed by the user; usually they are included in the <b>hlist</b> subwidget only for explanation purposes or as separators.</p>
<p>Initially, all the items have a <i>none</i> status. To make an item selectable, you can call the <b>setstatus</b> command to change its status (see below).</p>
<p>Notice that CheckList is a subclass of the TixTree widget and thus is is capable of displaying a hierarchy of selectable entries. When necessary, you can call the <b>setmode</b> method (see <b>TixTree(n)</b>) to define the hierarchical structure of the selectable entries.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixCheckList</b> command creates a new Tcl command whose name is the same as the path name of the CheckList's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the CheckList widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for CheckList widgets:</p><dl> 
<dt><i>pathName </i><b>getselection</b> ?<i>status</i>?</dt> 
<dd>Returns a list of items whose status matches <i>status</i>. If <i>status</i> is not specified, the list of items in the &quot;<b>on</b>&quot; status will be returned.</dd> 
<dt><i>pathName </i><b>getstatus</b> <i>entryPath</i></dt> 
<dd>Returns the current status of <i>entryPath</i>.</dd> 
<dt><i>pathName </i><b>setstatus</b> <i>entryPath status</i></dt> 
<dd>Sets the status of <i>entryPath</i> to be <i>status</i>. A bitmap will be displayed next to the entry its status is <b>on</b>, <b>off</b> or <b>default</b>.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>This example creates several choices for the user to select.</p>
<p>set c [tixCheckList .c] $c subwidget hlist add choice1 -itemtype imagetext -text Choice1 $c subwidget hlist add choice2 -itemtype imagetext -text Choice2 $c subwidget hlist add choice3 -itemtype imagetext -text Choice3 $c setstatus choice1 on $c setstatus choice2 off $c setstatus choice3 off pack $c</p> <h2>BINDINGS</h2>
<p>The basic mouse and keyboard bindings of the CheckList widget are the same as the bindings of the TixTree widget.</p>
<p>In addition, the status of the entries in the CheckList are toggled under the following conditions:</p>
<dl> 
<dt>[1]</dt> 
<dd>When the user press the mouse button over an entry.</dd> 
<dt>[2]</dt> 
<dd>When the user press the &lt;space&gt; key over an entry.</dd> 
<dt>[3]</dt> 
<dd>When the user press the &lt;Return&gt; key over an entry.</dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n), tixHList(n), tixTree(n)</p>
