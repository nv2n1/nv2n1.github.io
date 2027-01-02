---
title: "tixPanedWindow(3)"
name: "tixpanedwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixpanedwindow/"
description: "tixPanedWindow – Create and manipulate tixPanedWindow widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixPanedWindow - Create and manipulate tixPanedWindow widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixPanedWindow pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<p>The PanedWindow widget supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:		<b>command</b>
Class:		<b>Command</b>
Switch:		<b>-command</b></pre>
<dl> 
 
<dd>Specifies the command to invoke when the panes change their sizes. This command is called with a list of integers that record the new sizes of the panes. The sizes of the panes are listed in the order of the panes' creation. [<b>-dynamicgeometry</b> <i>dynamicGeometry</i>] If set to true, the size of the PanedWindow will dynamically change if the size of any of its panes changes. Otherwise, the size of the PanedWindow will only increase when size of any of its panes changes and will not decrease. The default value is true. [<b>-handleactivebg</b> <i>handleActiveBg</i>] Specifies the active background color of the resize handles. When the mouse cursor enters a resize handle, the resize handle will adopt the active background color. [<b>-handlebg</b> <i>handleBg</i>] Specifies the normal background color of the resize handles. [<b>-height</b> <i>height</i>] Specifies the desired height for the window. [<b>-orientation</b> <i>orientation</i>] Specifies the orientation of the panes. Must be either <b>vertical</b> or <b>horizontal</b>. [<b>-paneborderwidth or -panebd</b> <i>paneBorderWidth</i>] Specifies the border width of the panes. [<b>-panerelief</b> <i>paneRelief</i>] Specifies the border relief of the panes. [<b>-separatoractivebg</b> <i>separatorActiveBg</i>] Specifies the active background color of the separators. When the user grabs a resize handle, the separators will adopt the active background color. [<b>-separatorbg</b> <i>separatorBg</i>] Specifies the normal background color of the separators. [<b>-width</b> <i>width</i>] Specifies the desired width for the window.</dd>
</dl> <h2>SUBWIDGETS</h2>
<p>All the pane subwidgets created as a result of the <b>add</b> command can be accessed by the <b>subwidget</b> command. They are identified by the <b>paneName</b> parameter to the <b>add</b> command.</p> <h2>DESCRIPTION</h2>
<p>The <b>tixPanedWindow</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a PanedWindow widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the PanedWindow widget such as its cursor and relief.</p>
<p>The PanedWindow widget allows the user to interactively manipulate the sizes of several panes. The panes can be arranged either vertically or horizontally. Each individual pane may have upper and lower limits of its size. The user changes the sizes of the panes by dragging the resize handle between two panes.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>tixPanedWindow</b> command creates a new Tcl command whose name is the same as the path name of the PanedWindow widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the frame widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for PanedWindow widgets:</p><dl> 
<dt><i>pathName </i><b>add</b><i> paneName </i>?<i>option value ...</i>?</dt> 
<dd>Adds a new pane subwidget with the name <i>paneName</i> into the PanedWindow widget. Additional configuration options can be given to configure the new button subwidget. Three configuration options are supported:</dd>
</dl> <dl> 
<dt><b>-after</b> <i>pane</i></dt> 
<dd>Specifies that the new pane should be placed after <i>pane</i> in the list of panes in this PanedWindow widget.</dd> 
<dt><b>-at</b> <i>integer</i></dt> 
<dd>Specifies the position of the new pane in the list of panes in this PanedWindow widget. <b>0</b> means the first position, <b>1</b> means the second, and so on. In addition, <b>end</b> means the end of the list.</dd> 
<dt><b>-before</b> <i>pane</i></dt> 
<dd>Specifies that the new pane should be placed before <i>pane</i> in the list of panes in this PanedWindow widget.</dd> 
<dt><b>-expand</b> <i>factor</i></dt> 
<dd>Specifies the <b>expand/shrink factor</b> of this pane. <i>Factor</i> must be a non-negative floating point number. The default value is 0.0. The expand/shrink factor is used to calculate how much each pane should grow or shrink when the size of the PanedWindow main window is changed. When the main window expands/shrinks by <i>n</i> pixels, then pane <i>i</i> will grow/shrink by about <i>n * factor(i) /</i> <i>summation(factors)</i>, where <i>factor(i)</i> is the expand/shrink factor of pane i and <i>summation(factors)</i> is the summation of the expand/shrink factors of all the panes. If <i>summation(factors)</i> is 0.0, however, only the last visible pane will be grown or shrunk.</dd> 
<dt><b>-min</b> <i>integer</i></dt> 
<dd>Specifies the minimum size, in pixels, of the new pane; the default is 0.</dd> 
<dt><b>-max</b> <i>integer</i></dt> 
<dd>Specifies the maximum size, in pixels, of the new pane; the default is 10000.</dd> 
<dt><b>-size</b> <i>integer</i></dt> 
<dd>Specifies the size, in pixels, of the new pane; if the <b>-size</b> option is not given, or set to the empty string, the PanedWindow widget will use the natural size of the pane subwidget.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may be <b>-min</b>, <b>-max</b> and/or <b>-size</b>, or any option accepted by the Tk frame widget.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may be any of the non-static options of the PanedWindow widget.</dd> 
<dt><i>pathName </i><b>delete</b> <i>paneName</i></dt> 
<dd>Removes the pane given by <i>paneName</i> and deletes its contents.</dd> 
<dt><i>pathName </i><b>forget</b> <i>paneName</i></dt> 
<dd>Removes the pane given by <i>paneName</i> but does not delete its contents. This pane can be later added back to the PanedWindow widget by the <b>manage</b> method.</dd> 
<dt><i>pathName </i><b>manage</b> <i>paneName </i>?<i>option value ...</i>?</dt> 
<dd>Adds the pane given by <i>paneName</i> back to the PanedWindow widget. <i>PaneName</i> must be already forgotten by the <b>forget</b> method. Additional <i>option-value</i> pairs, same as those accepted by the <b>add</b> method, can be given to control the appearance and position of the pane.</dd> 
<dt><i>pathName </i><b>panecget</b> <i>paneName option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> in the pane given by <i>paneName</i>. <i>Option</i> may have any of the values accepted by the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>paneconfigure</b><i> paneName </i>?<i>option</i>? ?<i>value ...</i>?</dt> 
<dd>When no option is given, prints out the values of all options of this pane. If <i>option</i> is specified with no <i>value</i>, then the command returns the current value of that option. If one or more <i>option-value</i> pairs are specified, then the command modifies the given pane's option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may be <b>-min</b>, <b>-max</b> and/or <b>-size</b>, or any option accepted by the Tk frame widget. The sizes of the panes may be changed as a result of calling the <b>paneconfigure</b> command.</dd> 
<dt><i>pathName </i><b>panes</b></dt> 
<dd>Returns a list of the names of all panes.</dd> 
<dt><i>pathName </i><b>setsize</b> <i>paneName newSize</i> ?<i>direction</i>?</dt> 
<dd>Sets the size of the pane specified by <i>paneName</i> to <i>newSize</i>. The <i>direction</i> parameter specifies in which direction the pane should grow/shrink. Possible values are <b>next</b>: the pane will grow or shrink by moving the boundary between itself and the pane to its right or bottom; <b>prev</b>: the pane will grow or shrink by moving the boundary between itself and the pane to its left or top.</dd> 
<dt><i>pathName </i><b>subwidget </b><i>name ?args?</i></dt> 
<dd>When no options are given, returns the pathname of the subwidget of the specified name.</dd>
</dl>
<p>When options are given, the widget command of the specified subwidget will be called with these options.</p> <h2>BINDINGS</h2>
<p>The panes' sizes will be changed when the user drags the handles. The change in the panes' sizes may be subjected to the <b>-min</b>, <b>-max</b> and <b>-size</b> options of the panes.</p> <h2>KEYWORDS</h2>
<p>TIX, Container Widget</p>
