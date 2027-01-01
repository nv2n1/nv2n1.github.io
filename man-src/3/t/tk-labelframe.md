---
title: "Tk::Labelframe(3)"
name: "tk-labelframe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-labelframe/"
description: "Tk::Labelframe – Create and manipulate Labelframe widgets"
---

<p>Tk::Labelframe – Create and manipulate Labelframe widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$labelframe = $parent-&gt;Labelframe(?options?);
 -borderwidth -highlightbackground -pady
 -cursor      -highlightcolor      -relief
 -font        -highlightthickness  -takefocus
 -foreground  -padx                -text</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Option:	<b>-background</b></dt> 
 
<dt>Name:	<b>background</b></dt> 
 
<dt>Class:	<b>Background</b></dt> 
<dd>This option is the same as the standard <b>background</b> option except that its value may also be specified as an empty string. In this case, the widget will display no background or border, and no colors will be consumed from its colormap for its background and border.</dd> 
<dt>Option:	<b>-class</b></dt> 
 
<dt>Name:	<b>class</b></dt> 
 
<dt>Class:	<b>Class</b></dt> 
<dd>Specifies a class for the window. This class will be used when querying the option database for the window's other options, and it will also be used later for other purposes such as bindings. The <b>class</b> option may not be changed with the <b>configure</b> method.</dd> 
<dt>Option:	<b>-colormap</b></dt> 
 
<dt>Name:	<b>colormap</b></dt> 
 
<dt>Class:	<b>Colormap</b></dt> 
<dd>Specifies a colormap to use for the window. The value may be either <b>new</b>, in which case a new colormap is created for the window and its children, or the name of another window (which must be on the same screen and have the same visual as $widget), in which case the new window will use the colormap from the specified window. If the <b>colormap</b> option is not specified, the new window uses the same colormap as its parent. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Option:	<b>-container</b></dt> 
 
<dt>Name:	<b>container</b></dt> 
 
<dt>Class:	<b>Container</b></dt> 
<dd>The value must be a boolean. If true, it means that this window will be used as a container in which some other application will be embedded (for example, a Tk toplevel can be embedded using the <b>-use</b> option). The window will support the appropriate window manager protocols for things like geometry requests. The window should not have any children of its own in this application. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Option:	<b>-height</b></dt> 
 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
<dd>Specifies the desired height for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd> 
<dt>Option:	<b>-labelanchor</b></dt> 
 
<dt>Name:	<b>labelAnchor</b></dt> 
 
<dt>Class:	<b>LabelAnchor</b></dt> 
<dd>Specifies where to place the label. A label is only displayed if the <b>-text</b> option is not the empty string. Valid values for this option are (listing them clockwise) <b>nw</b>, <b>n</b>, <b>ne</b>, <b>en</b>, <b>e</b>, <b>es</b>, <b>se</b>, <b>s</b>,<b>sw</b>, <b>ws</b>, <b>w</b> and <b>wn</b>. The default value is <b>nw</b>.</dd> 
<dt>Option:	<b>-labelwidget</b></dt> 
 
<dt>Name:	<b>labelWidget</b></dt> 
 
<dt>Class:	<b>LabelWidget</b></dt> 
<dd>Specifies a widget to use as label. This overrides any <b>-text</b> option. The widget must exist before being used as <b>-labelwidget</b> and if it is not a descendant of this window, it will be raised above it in the stacking order.</dd> 
<dt>Option:	<b>-visual</b></dt> 
 
<dt>Name:	<b>visual</b></dt> 
 
<dt>Class:	<b>Visual</b></dt> 
<dd>Specifies visual information for the new window in any of the forms accepted by <b>Tk_GetVisual</b>. If this option is not specified, the new window will use the same visual as its parent. The <b>visual</b> option may not be modified with the <b>configure</b> method.</dd> 
<dt>Option:	<b>-width</b></dt> 
 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
<dd>Specifies the desired width for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Labelframe</b> method creates a new window (given by the $labelframe argument) and makes it into a Labelframe widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Labelframe such as its background color and relief.</p>
<p>A Labelframe is a simple widget. Its primary purpose is to act as a spacer or container for complex window layouts. It has the features of a <b>Frame</b> plus the ability to display a label.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Labelframe</b> method may be used to invoke various operations on the widget. It has the following general form:</p>

<pre> $widget-&gt;method(?arg arg ...?);
</pre>
<p>The following methods are possible for Labelframe widgets:</p>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>cget</b>(<i>option</i>);</dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>Labelframe</b> command.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>configure</b>(?<i>option</i>?, <i>?value, option, value, ...</i>?);</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for $widget (see Tk::configure for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>Labelframe</b> command.</dd>
</dl> <h2>BINDINGS</h2>
<p>When a new Labelframe is created, it has no default event bindings: Labelframes are not intended to be interactive.</p> <h2>SEE ALSO</h2>
<p>Tk::Frame, Tk::Label</p> <h2>KEYWORDS</h2>
<p>Labelframe, widget</p>
