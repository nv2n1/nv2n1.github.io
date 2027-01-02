---
title: "tixPopupMenu(3)"
name: "tixpopupmenu"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixpopupmenu/"
description: "tixPopupMenu – Create and manipulate tixPopupMenu widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixPopupMenu - Create and manipulate tixPopupMenu widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixPopupMenu pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>tixPopupMenu</b> class is derived from the <b>TixShell</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p>The PopupMenu widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-buttons</b> <i>buttons</i>] A Tcl list that specifies the mouse button(s) and key modifier(s) that bring up the popup menu. Each element of this list is in turn a list that contains two elements: the first element is an integer that indicates the mouse button that brings up the popup menu; the second element specifies the key modifiers that should be used in conjunction with the mouse button. For example, the value <b>{{1 {Control Meta}} {3</b> <b>{Any}}}</b> specifies that the popup menu can be popped up by (a) pressing mouse button 1 with either the Control or the Meta key or (b) pressing mouse button 3 with any key modifier. The default value is <b>{{3 {Any}}}</b>: only mouse button 3 brings up the popup menu. [<b>-postcmd</b> <i>postCmd</i>] Specifies a command to be evaluated just before the menu is about to pop-up. This command is called with two default arguments: the root x-y coordinates where the user has pressed the mouse button. This command must return a boolean value: a false indicates that the menu shouldn't be popped up at this point; a true indicates that the menu should be popped up. This option can be used to find out where the user has pressed the mouse-button and optionally disable the popup menu over certain screen areas. [<b>-spring</b> <i>spring</i>] When set to <b>true</b>, the menu will be automatically popped down if the user releases the mouse button outside of the menu and no menu commands will be invoked. This makes it easy for the user to cancel the popup menu without pressing the Escape key. The default value is <b>true</b>. [<b>-state</b> <i>state</i>] Must be either <b>disabled</b> or <b>normal</b>. The PopupMenu widget will not pop up unless its <b>-state</b> is set to <b>normal</b>. [<b>-title</b> <i>title</i>] Specifies a text string to display inside the <b>menubutton</b> subwidget, as the title of this PopupMenu.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>menu</b>
Class:		<b>Menu</b></pre>
<dl> 
 
<dd>The menu subwidget.</dd>
</dl>

<pre>Name:		<b>menubutton</b>
Class:		<b>Menubutton</b></pre>
<dl> 
 
<dd>The menubutton subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixPopupMenu</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a PopupMenu widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the PopupMenu widget such as its cursor and relief.</p>
<p>The Tix PopupMenu widget can be used as a replacement of the <b>tk_popup</b> command. The advantage of the Tix PopupMenu widget is it requires less application code to manipulate. Also, it provides a title for the popup menu, which is not available from <b>tk_popup</b>.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixPopupMenu</b> command creates a new Tcl command whose name is the same as the path name of the PopupMenu widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the PopupMenu widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for PopupMenu widgets:</p><dl> 
<dt><i>pathName </i><b>bind </b><i>widget </i>?<i>widget ...</i>?</dt> 
<dd>Binds this PopupMenu to one or more <i>widgets</i>. The PopupMenu will be activated when the user presses the right mouse button over these <i>widgets</i>.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixPopupMenu</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixPopupMenu</b> command.</dd> 
<dt><i>pathName </i><b>post </b><i>widget x y</i></dt> 
<dd>Posts the PopupMenu inside the <i>widget</i> at the coordinate <i>x</i>,<i>y</i>.</dd> 
<dt><i>pathName </i><b>unbind </b><i>widget </i>?<i>widget ...</i>?</dt> 
<dd>Cancels the PopupMenu's binding with the <i>widget(s)</i>.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
