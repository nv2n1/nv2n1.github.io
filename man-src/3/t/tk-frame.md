---
title: "Tk::Frame(3)"
name: "tk-frame"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-frame/"
description: "Tk::Frame – Create and manipulate Frame widgets"
---

<p>Tk::Frame – Create and manipulate Frame widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$frame = $parent-&gt;Frame(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-borderwidth</b>	<b>-highlightbackground</b>	<b>-highlightthickness</b>	<b>-takefocus</b> <b>-class</b>	<b>-highlightcolor</b>	<b>-relief</b> <b>-cursor</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:	<b>background</b></dt> 
 
<dt>Class:	<b>Background</b></dt> 
 
<dt>Switch:	<b>-background</b></dt> 
<dd>This option is the same as the standard <b>background</b> option except that its value may also be specified as an undefined value. In this case, the widget will display no background or border, and no colors will be consumed from its colormap for its background and border.</dd> 
<dt>Name:	<b>colormap</b></dt> 
 
<dt>Class:	<b>Colormap</b></dt> 
 
<dt>Switch:	<b>-colormap</b></dt> 
<dd>Specifies a colormap to use for the window. The value may be either <b>new</b>, in which case a new colormap is created for the window and its children, or the name of another window (which must be on the same screen and have the same visual as $widget), in which case the new window will use the colormap from the specified window. If the <b>colormap</b> option is not specified, the new window uses the same colormap as its parent. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Name:	<b>container</b></dt> 
 
<dt>Class:	<b>Container</b></dt> 
 
<dt>Switch:	<b>-container</b></dt> 
<dd>The value must be a boolean. If true, it means that this window will be used as a container in which some other application will be embedded (for example, a Tk toplevel can be embedded using the <b>-use</b> option). The window will support the appropriate window manager protocols for things like geometry requests. The window should not have any children of its own in this application. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies the desired height for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd> 
<dt>Name:	<b>visual</b></dt> 
 
<dt>Class:	<b>Visual</b></dt> 
 
<dt>Switch:	<b>-visual</b></dt> 
<dd>Specifies visual information for the new window in any of the forms accepted by <b>Tk_GetVisual</b>. If this option is not specified, the new window will use the same visual as its parent. The <b>visual</b> option may not be modified with the <b>configure</b> method.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies the desired width for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Frame</b> method creates a new window (given by the $widget argument) and makes it into a frame widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the frame such as its background color and relief. The <b>frame</b> command returns the path name of the new window.</p>
<p>A frame is a simple widget. Its primary purpose is to act as a spacer or container for complex window layouts. The only features of a frame are its background color and an optional 3-D border to make the frame appear raised or sunken.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Frame</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p> <h2>BINDINGS</h2>
<p>When a new frame is created, it has no default event bindings: frames are not intended to be interactive.</p> <h2>KEYWORDS</h2>
<p>frame, widget</p>
