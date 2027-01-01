---
title: "Tk::Panedwindow(3)"
name: "tk-panedwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-panedwindow/"
description: "Tk::Panedwindow – Create and manipulate Panedwindow widgets"
---

<p>Tk::Panedwindow – Create and manipulate Panedwindow widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$panedwindow = $parent-&gt;Panedwindow(?options?);
 -background    -height  -width
 -borderwidth   -orient
 -cursor        -relief</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Option:	<b>-handlepad</b></dt> 
 
<dt>Name:	<b>handlePad</b></dt> 
 
<dt>Class:	<b>HandlePad</b></dt> 
<dd>When sash handles are drawn, specifies the distance from the top or left end of the sash (depending on the orientation of the widget) at which to draw the handle. May be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt>Option:	<b>-handlesize</b></dt> 
 
<dt>Name:	<b>handleSize</b></dt> 
 
<dt>Class:	<b>HandleSize</b></dt> 
<dd>Specifies the side length of a sash handle. Handles are always drawn as squares. May be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt>Option:	<b>-opaqueresize</b></dt> 
 
<dt>Name:	<b>opaqueResize</b></dt> 
 
<dt>Class:	<b>OpaqueResize</b></dt> 
<dd>Specifies whether panes should be resized as a sash is moved (true), or if resizing should be deferred until the sash is placed (false).</dd> 
<dt>Option:	<b>-sashcursor</b></dt> 
 
<dt>Name:	<b>sashCursor</b></dt> 
 
<dt>Class:	<b>SashCursor</b></dt> 
<dd>Mouse cursor to use when over a sash. If null, <b>sb_h_double_arrow</b> will be used for horizontal Panedwindows, and <b>sb_v_double_arrow</b> will be used for vertical Panedwindows.</dd> 
<dt>Option:	<b>-sashpad</b></dt> 
 
<dt>Name:	<b>sashPad</b></dt> 
 
<dt>Class:	<b>SashPad</b></dt> 
<dd>Specifies the amount of padding to leave of each side of a sash. May be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt>Option:	<b>-sashrelief</b></dt> 
 
<dt>Name:	<b>sashRelief</b></dt> 
 
<dt>Class:	<b>SashRelief</b></dt> 
<dd>Relief to use when drawing a sash. May be any of the standard Tk relief values.</dd> 
<dt>Option:	<b>-sashwidth</b></dt> 
 
<dt>Name:	<b>sashWidth</b></dt> 
 
<dt>Class:	<b>SashWidth</b></dt> 
<dd>Specifies the width of each sash. May be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt>Option:	<b>-showhandle</b></dt> 
 
<dt>Name:	<b>showHandle</b></dt> 
 
<dt>Class:	<b>ShowHandle</b></dt> 
<dd>Specifies whether sash handles should be shown. May be any valid boolean value.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Panedwindow</b> method creates a new window (given by the $panedwindow argument) and makes it into a Panedwindow widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Panedwindow such as its default background color and relief.</p>
<p>A Panedwindow widget contains any number of panes, arranged horizontally or vertically, according to the value of the <b>-orient</b> option. Each pane contains one widget, and each pair of panes is separated by a moveable (via mouse movements) sash. Moving a sash causes the widgets on either side of the sash to be resized.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Panedwindow</b> method may be used to invoke various operations on the widget. It has the following general form:</p>

<pre> $widget-&gt;method(?arg arg ...?);
</pre>
<p>The following commands are possible for Panedwindow widgets:</p>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>add</b>(?window ...? ?option value ...?);</dt> 
<dd>Add one or more windows to the Panedwindow, each in a separate pane. The arguments consist of the names of one or more windows followed by pairs of arguments that specify how to manage the windows. <i>Option</i> may have any of the values accepted by the <b>configure</b> subcommand.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>cget</b>(<i>option</i>);</dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>Panedwindow</b> command.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>configure</b>(<i>?option?, ?value, option, value, ...?</i>);</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for $widget (see Tk::configure for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>Panedwindow</b> command.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>forget</b>(?window ...?);</dt> 
<dd>Remove the pane containing $widget from the Panedwindow. All geometry management options for $widget will be forgotten.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>identify</b>(<i>x, y</i>);</dt> 
<dd>Identify the Panedwindow component underneath the point given by <i>x</i> and <i>y</i>, in window coordinates. If the point is over a sash or a sash handle, the result is a two element list containing the index of the sash or handle, and a word indicating whether it is over a sash or a handle, such as [0, 'sash'] or [2, 'handle']. If the point is over any other part of the Panedwindow, the result is an empty list.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>proxy</b>(<i>?args?</i>);</dt> 
<dd>This command is used to query and change the position of the sash proxy, used for rubberband-style pane resizing. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$widget</i><i></i>-&gt;<b>proxyCoord</b>;</dt> 
<dd>Return a list containing the x and y coordinates of the most recent proxy location.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>proxyForget</b>;</dt> 
<dd>Remove the proxy from the display.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>proxyPlace</b>(<i>x, y</i>);</dt> 
<dd>Place the proxy at the given <i>x</i> and <i>y</i> coordinates.</dd>
</dl> 
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>sash</b>(<i>?args?</i>);</dt> 
<dd>This command is used to query and change the position of sashes in the Panedwindow. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$widget</i><i></i>-&gt;<b>sashCoord</b>(<i>index</i>);</dt> 
<dd>Return the current x and y coordinate pair for the sash given by <i>index</i>. <i>Index</i> must be an integer between 0 and 1 less than the number of panes in the Panedwindow. The coordinates given are those of the top left corner of the region containing the sash. <i>$widget</i><i></i>-&gt;<b>sashDragto</b>(<i>index, x, y</i>) This command computes the difference between the given coordinates and the coordinates given to the last <b>sash coord</b> command for the given sash. It then moves that sash the computed difference. The return value is the empty string.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>sashMark</b>(<i>index, x, y</i>);</dt> 
<dd>Records <i>x</i> and <i>y</i> for the sash given by <i>index</i>; used in conjunction with later dragto commands to move the sash.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>sashPlace</b>(<i>index, x, y</i>);</dt> 
<dd>Place the sash given by <i>index</i> at the given coordinates.</dd>
</dl> 
<dl> 
<dt>$widget <i>$widget</i><i></i>-&gt;<b>panecget</b>(option);</dt> 
<dd>Query a management option for $widget. <i>Option</i> may be any value allowed by the <b>paneconfigure</b> subcommand.</dd> 
<dt>$widget <i>$widget</i><i></i>-&gt;<b>paneconfigure</b>(?option? ?value option value ...?);</dt> 
<dd>Query or modify the management options for $widget. If no <i>option</i> is specified, returns a list describing all of the available options for $widget (see Tk::configure for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. The following options are supported:</dd>
</dl> <dl> 
<dt><b>-after</b> =&gt; $widget</dt> 
<dd>Insert the window after the window specified. $widget should be the name of a window already managed by $widget.</dd> 
<dt><b>-before</b> =&gt; $widget</dt> 
<dd>Insert the window before the window specified. $widget should be the name of a window already managed by $widget.</dd> 
<dt><b>-height</b> =&gt; <i>size</i></dt> 
<dd>Specify a height for the window. The height will be the outer dimension of the window including its border, if any. If <i>size</i> is an empty string, or if <b>-height</b> is not specified, then the height requested internally by the window will be used initially; the height may later be adjusted by the movement of sashes in the Panedwindow. <i>Size</i> may be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-minsize</b> =&gt; <i>n</i></dt> 
<dd>Specifies that the size of the window cannot be made less than <i>n</i>. This constraint only affects the size of the widget in the paned dimension -- the x dimension for horizontal Panedwindows, the y dimension for vertical Panedwindows. May be any value accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-padx</b> =&gt; <i>n</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to leave on each side of the window in the X-direction. The value may have any of the forms accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-pady</b> =&gt; <i>n</i></dt> 
<dd>Specifies a non-negative value indicating how much extra space to leave on each side of the window in the Y-direction. The value may have any of the forms accepted by <b>Tk_GetPixels</b>.</dd> 
<dt><b>-sticky</b> =&gt; <i>style</i></dt> 
<dd>If a window's pane is larger than the requested dimensions of the window, this option may be used to position (or stretch) the window within its pane. <i>Style</i> is a string that contains zero or more of the characters <b>n</b>, <b>s</b>, <b>e</b> or <b>w</b>. The string can optionally contains spaces or commas, but they are ignored. Each letter refers to a side (north, south, east, or west) that the window will &quot;stick&quot; to. If both <b>n</b> and <b>s</b> (or <b>e</b> and <b>w</b>) are specified, the window will be stretched to fill the entire height (or width) of its cavity.</dd> 
<dt><b>-width</b> =&gt; <i>size</i></dt> 
<dd>Specify a width for the window. The width will be the outer dimension of the window including its border, if any. If <i>size</i> is an empty string, or if <b>-width</b> is not specified, then the width requested internally by the window will be used initially; the width may later be adjusted by the movement of sashes in the Panedwindow. <i>Size</i> may be any value accepted by <b>Tk_GetPixels</b>.</dd>
</dl> 
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>panes</b>;</dt> 
<dd>Returns an ordered list of the widgets managed by $widget.</dd>
</dl> <h2>RESIZING PANES</h2>
<p>A pane is resized by grabbing the sash (or sash handle if present) and dragging with the mouse. This is accomplished via mouse motion bindings on the widget. When a sash is moved, the sizes of the panes on each side of the sash, and thus the widgets in those panes, are adjusted.</p>
<p>When a pane is resized from outside (eg, it is packed to expand and fill, and the containing toplevel is resized), space is added to the final (rightmost or bottommost) pane in the window.</p> <h2>KEYWORDS</h2>
<p>Panedwindow, widget, geometry management</p>
