---
title: "panedwindow(3)"
name: "panedwindow"
section: "3"
letter: "p"
url: "/docs/linux/man/3-panedwindow/"
description: "panedwindow – Create and manipulate 'panedwindow' split container widgets"
---

<p>panedwindow – Create and manipulate 'panedwindow' split container widgets</p> <h2>SYNOPSIS</h2>
<pre><code>panedwindow pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-background	-borderwidth	-cursor</b>
<b>-orient	-relief</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-handlepad</b>
Database Name:	<b>handlePad</b>
Database Class:	<b>HandlePad</b></pre>
<dl> 
 
<dd>When sash handles are drawn, specifies the distance from the top or left end of the sash (depending on the orientation of the widget) at which to draw the handle. May be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-handlesize</b>
Database Name:	<b>handleSize</b>
Database Class:	<b>HandleSize</b></pre>
<dl> 
 
<dd>Specifies the side length of a sash handle. Handles are always drawn as squares. May be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies a desired height for the overall panedwindow widget. May be any value accepted by <b>Tk_GetPixels</b>. If an empty string, the widget will be made high enough to allow all contained widgets to have their natural height.</dd>
</dl>

<pre>Command-Line Name:	<b>-opaqueresize</b>
Database Name:	<b>opaqueResize</b>
Database Class:	<b>OpaqueResize</b></pre>
<dl> 
 
<dd>Specifies whether panes should be resized as a sash is moved (true), or if resizing should be deferred until the sash is placed (false). In the latter case, a “ghost” version of the sash is displayed during the resizing to show where the panes will be resized to when releasing the mouse button. This “ghost” version of the sash is the proxy. It's rendering can be configured using the <b>-proxybackground</b>, <b>-proxyborderwidth</b> and <b>-proxyrelief</b> options.</dd>
</dl>

<pre>Command-Line Name:	<b>-proxybackground</b>
Database Name:	<b>proxyBackground</b>
Database Class:	<b>ProxyBackground</b></pre>
<dl> 
 
<dd>Background color to use when drawing the proxy. If an empty string, the value of the <b>-background</b> option will be used.</dd>
</dl>

<pre>Command-Line Name:	<b>-proxyborderwidth</b>
Database Name:	<b>proxyBorderWidth</b>
Database Class:	<b>ProxyBorderWidth</b></pre>
<dl> 
 
<dd>Specifies the borderwidth of the proxy. May be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-proxyrelief</b>
Database Name:	<b>proxyRelief</b>
Database Class:	<b>ProxyRelief</b></pre>
<dl> 
 
<dd>Relief to use when drawing the proxy. May be any of the standard Tk relief values. If an empty string, the value of the <b>-sashrelief</b> option will be used.</dd>
</dl>

<pre>Command-Line Name:	<b>-sashcursor</b>
Database Name:	<b>sashCursor</b>
Database Class:	<b>SashCursor</b></pre>
<dl> 
 
<dd>Mouse cursor to use when over a sash. If null, <b>sb_h_double_arrow</b> will be used for horizontal panedwindows, and <b>sb_v_double_arrow</b> will be used for vertical panedwindows.</dd>
</dl>

<pre>Command-Line Name:	<b>-sashpad</b>
Database Name:	<b>sashPad</b>
Database Class:	<b>SashPad</b></pre>
<dl> 
 
<dd>Specifies the amount of padding to leave of each side of a sash. May be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-sashrelief</b>
Database Name:	<b>sashRelief</b>
Database Class:	<b>SashRelief</b></pre>
<dl> 
 
<dd>Relief to use when drawing a sash. May be any of the standard Tk relief values.</dd>
</dl>

<pre>Command-Line Name:	<b>-sashwidth</b>
Database Name:	<b>sashWidth</b>
Database Class:	<b>SashWidth</b></pre>
<dl> 
 
<dd>Specifies the width of each sash. May be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-showhandle</b>
Database Name:	<b>showHandle</b>
Database Class:	<b>ShowHandle</b></pre>
<dl> 
 
<dd>Specifies whether sash handles should be shown. May be any valid Tcl boolean value.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies a desired width for the overall panedwindow widget. May be any value accepted by <b>Tk_GetPixels</b>. If an empty string, the widget will be made wide enough to allow all contained widgets to have their natural width.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>panedwindow</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a panedwindow widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the panedwindow such as its default background color and relief. The <b>panedwindow</b> command returns the path name of the new window.</p>
<p>A panedwindow widget contains any number of panes, arranged horizontally or vertically, according to the value of the <b>-orient</b> option. Each pane contains one widget, and each pair of panes is separated by a moveable (via mouse movements) sash. Moving a sash causes the widgets on either side of the sash to be resized.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>panedwindow</b> command creates a new Tcl command whose name is the same as the path name of the panedwindow's window. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre><p><i>PathName</i> is the name of the command, which is the same as the panedwindow widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for panedwindow widgets:</p><dl> 
<dt><i>pathName </i><b>add </b><i>window </i>?<i>window ...</i>? ?<i>option value ...</i>?</dt> 
<dd>Add one or more windows to the panedwindow, each in a separate pane. The arguments consist of the names of one or more windows followed by pairs of arguments that specify how to manage the windows. <i>Option</i> may have any of the values accepted by the <b>configure</b> subcommand.</dd> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>panedwindow</b> command.</dd> 
<dt><i>pathName </i><b>configure </b>?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>panedwindow</b> command.</dd> 
<dt><i>pathName </i><b>forget </b><i>window </i>?<i>window ...</i>?</dt> 
<dd>Remove the pane containing <i>window</i> from the panedwindow. All geometry management options for <i>window</i> will be forgotten.</dd> 
<dt><i>pathName </i><b>identify </b><i>x y</i></dt> 
<dd>Identify the panedwindow component underneath the point given by <i>x</i> and <i>y</i>, in window coordinates. If the point is over a sash or a sash handle, the result is a two element list containing the index of the sash or handle, and a word indicating whether it is over a sash or a handle, such as {0 sash} or {2 handle}. If the point is over any other part of the panedwindow, the result is an empty list.</dd> 
<dt><i>pathName </i><b>panecget </b><i>window option</i></dt> 
<dd>Query a management option for <i>window</i>. <i>Option</i> may be any value allowed by the <b>paneconfigure</b> subcommand.</dd> 
<dt><i>pathName </i><b>paneconfigure </b><i>window </i>?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the management options for <i>window</i>. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. The following options are supported:</dd>
</dl> <dl> 
<dt><b>-after </b><i>window</i></dt> 
<dd>Insert the window after the window specified. <i>window</i> should be the name of a window already managed by <i>pathName</i>.</dd> 
<dt><b>-before </b><i>window</i></dt> 
<dd>Insert the window before the window specified. <i>window</i> should be the name of a window already managed by <i>pathName</i>.</dd> 
<dt><b>-height </b><i>size</i></dt> 
<dd>Specify a height for the window. The height will be the outer dimension of the window including its border, if any. If <i>size</i> is an empty string, or if <b>-height</b> is not specified, then the height requested internally by the window will be used initially; the height may later be adjusted by the movement of sashes in the panedwindow. <i>Size</i> may be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Controls the visibility of a pane. When the <i>boolean</i> is true (according to <b>Tcl_GetBoolean</b>) the pane will not be visible, but it will still be maintained in the list of panes.</dd> 
<dt><b>-minsize </b><i>n</i></dt> 
<dd>Specifies that the size of the window cannot be made less than <i>n</i>. This constraint only affects the size of the widget in the paned dimension — the x dimension for horizontal panedwindows, the y dimension for vertical panedwindows. May be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-padx </b><i>n</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to leave on each side of the window in the X-direction. The value may have any of the forms accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-pady </b><i>n</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to leave on each side of the window in the Y-direction. The value may have any of the forms accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-sticky </b><i>style</i></dt> 
<dd>If a window's pane is larger than the requested dimensions of the window, this option may be used to position (or stretch) the window within its pane. <i>Style</i> is a string that contains zero or more of the characters <b>n</b>, <b>s</b>, <b>e</b> or <b>w</b>. The string can optionally contains spaces or commas, but they are ignored. Each letter refers to a side (north, south, east, or west) that the window will “stick” to. If both <b>n</b> and <b>s</b> (or <b>e</b> and <b>w</b>) are specified, the window will be stretched to fill the entire height (or width) of its cavity.</dd> 
<dt><b>-stretch </b><i>when</i></dt> 
<dd>Controls how extra space is allocated to each of the panes. <i>When</i> is one of <b>always</b>, <b>first</b>, <b>last</b>, <b>middle</b>, and <b>never</b>. The panedwindow will calculate the required size of all its panes. Any remaining (or deficit) space will be distributed to those panes marked for stretching. The space will be distributed based on each panes current ratio of the whole. The <i>when</i> values have the following definition:</dd>
</dl> <dl> 
<dt><b>always</b></dt> 
<dd>This pane will always stretch.</dd> 
<dt><b>first</b></dt> 
<dd>Only if this pane is the first pane (left-most or top-most) will it stretch.</dd> 
<dt><b>last</b></dt> 
<dd>Only if this pane is the last pane (right-most or bottom-most) will it stretch. This is the default value.</dd> 
<dt><b>middle</b></dt> 
<dd>Only if this pane is not the first or last pane will it stretch.</dd> 
<dt><b>never</b></dt> 
<dd>This pane will never stretch.</dd>
</dl> <dl> 
<dt><b>-width </b><i>size</i></dt> 
<dd>Specify a width for the window. The width will be the outer dimension of the window including its border, if any. If <i>size</i> is an empty string, or if <b>-width</b> is not specified, then the width requested internally by the window will be used initially; the width may later be adjusted by the movement of sashes in the panedwindow. <i>Size</i> may be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>panes</b></dt> 
<dd>Returns an ordered list of the widgets managed by <i>pathName</i>.</dd> 
<dt><i>pathName </i><b>proxy </b>?<i>args</i>?</dt> 
<dd>This command is used to query and change the position of the sash proxy, used for rubberband-style pane resizing. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>proxy coord</b></dt> 
<dd>Return a list containing the x and y coordinates of the most recent proxy location.</dd> 
<dt><i>pathName </i><b>proxy forget</b></dt> 
<dd>Remove the proxy from the display.</dd> 
<dt><i>pathName </i><b>proxy place </b><i>x y</i></dt> 
<dd>Place the proxy at the given <i>x</i> and <i>y</i> coordinates.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>sash </b>?<i>args</i>?</dt> 
<dd>This command is used to query and change the position of sashes in the panedwindow. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>sash coord </b><i>index</i></dt> 
<dd>Return the current x and y coordinate pair for the sash given by <i>index</i>. <i>Index</i> must be an integer between 0 and 1 less than the number of panes in the panedwindow. The coordinates given are those of the top left corner of the region containing the sash.</dd> 
<dt><i>pathName </i><b>sash dragto </b><i>index x y</i></dt> 
<dd>This command computes the difference between the given coordinates and the coordinates given to the last <b>sash mark</b> command for the given sash. It then moves that sash the computed difference. The return value is the empty string.</dd> 
<dt><i>pathName </i><b>sash mark </b><i>index x y</i></dt> 
<dd>Records <i>x</i> and <i>y</i> for the sash given by <i>index</i>; used in conjunction with later <b>sash dragto</b> commands to move the sash.</dd> 
<dt><i>pathName </i><b>sash place </b><i>index x y</i></dt> 
<dd>Place the sash given by <i>index</i> at the given coordinates.</dd>
</dl> <h2>RESIZING PANES</h2>
<p>A pane is resized by grabbing the sash (or sash handle if present) and dragging with the mouse. This is accomplished via mouse motion bindings on the widget. When a sash is moved, the sizes of the panes on each side of the sash, and thus the widgets in those panes, are adjusted.</p>
<p>When a pane is resized from outside (e.g. it is packed to expand and fill, and the containing toplevel is resized), space is added to the final (rightmost or bottommost) pane in the window.</p>
<p>Unlike child windows managed by e.g. pack or grid, the panes managed by a panedwindow do not change width or height to accommodate changes in the requested widths or heights of the panes, once these have become mapped. Therefore it may be advisable, particularly when creating layouts interactively, to not add a pane to the panedwindow widget until after the geometry requests of that pane has been finalized (i.e., all components of the pane inserted, all options affecting geometry set to their proper values, etc.).</p> <h2>SEE ALSO</h2>
<p>ttk::panedwindow(3tk)</p> <h2>KEYWORDS</h2>
<p>panedwindow, widget, geometry management</p>
