---
title: "tixButtonBox(3)"
name: "tixbuttonbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixbuttonbox/"
description: "tixButtonBox – Create and manipulate Tix ButtonBox widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixButtonBox - Create and manipulate Tix ButtonBox widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixButtonBox pathName ?options? -anchor -background -cursor -relief -borderWidth</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-orientation</b> <i>orientation</i>] <b>Static Option</b>. Specifies the orientation of the button subwidgets. Only the values &quot;horizontal&quot; and &quot;vertical&quot; are recognized. [<b>-padx</b> <i>padx</i>] Specifies the horizontal padding between two neighboring button subwidgets in the ButtonBox widget.</p>
<p>[<b>-pady</b> <i>pady</i>] Specifies the vertical padding between two neighboring button subwidgets in the ButtonBox widget. [<b>-state</b> <i>state</i>] Specifies the state of all the buttons inside the ButtonBox widget.</p>
<p><i>Note</i>: Setting this option using the <i>config</i> widget command will enable or disable all the buttons subwidgets. Original states of the individual buttons are <i>not</i> saved. Only the values &quot;normal&quot; and &quot;disabled&quot; are recognized.</p> <h2>SUBWIDGETS</h2>
<p>All the button subwidgets created as a result of the <b>add</b> command can be accessed by the <b>subwidget</b> command. They are identified by the <b>buttonName</b> parameter to the <b>add</b> command. Here is an example:</p>
<p>set bbox [tixButtonBox .bbox] pack $bbox $bbox add eat -text Eat $bbox add sleep -text Sleep $bbox subwidget eat config -fg green $bbox subwidget sleep config -fg red</p> <h2>DESCRIPTION</h2>
<p>The <b>tixButtonBox</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a ButtonBox widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ButtonBox such as its cursor and relief.</p>
<p>The ButtonBox widget can be used as a container widget to hold the ``action'' buttons in a dialog box.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>tixButtonBox</b> command creates a new Tcl command whose name is the same as the path name of the ButtonBox's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ButtonBox widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ButtonBox widgets:</p><dl> 
<dt><i>pathName </i><b>add </b><i>buttonName </i>?<i>option value ...</i>?</dt> 
<dd>Add a new button subwidget with the name <i>buttonName</i> into the ButtonBox widget. Additional configuration options can be given to configure the new button subwidget.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixButtonBox</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixButtonBox</b> command.</dd> 
<dt><i>pathName </i><b>invoke </b><i>buttonName</i></dt> 
<dd>Invoke the button subwidget with the name <i>buttonName</i>.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no additional arguments are given, returns the pathname of the subwidget of the specified name. <p>When no additional arguments are given, the widget command of the specified subwidget will be called with these parameters.</p> </dd>
</dl> <h2>BINDINGS</h2>
<p>TixButtonBox widgets have no default bindings. The button subwidgets retain their default Tk bindings.</p> <h2>KEYWORDS</h2>
<p>Tix(n), Container Widgets</p>
