---
title: "Tk::Toplevel(3)"
name: "tk-toplevel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-toplevel/"
description: "Tk::Toplevel – Create and manipulate Toplevel widgets"
---

<p>Tk::Toplevel – Create and manipulate Toplevel widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$toplevel = $parent-&gt;Toplevel(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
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
<dd>Specifies a colormap to use for the window. The value may be either <b>new</b>, in which case a new colormap is created for the window and its children, or the name of another window (which must be on the same screen and have the same visual as $widget), in which case the new window will use the colormap from the specified window. If the <b>colormap</b> option is not specified, the new window uses the default colormap of its screen. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Name:	<b>container</b></dt> 
 
<dt>Class:	<b>Container</b></dt> 
 
<dt>Switch:	<b>-container</b></dt> 
<dd>The value must be a boolean. If true, it means that this window will be used as a container in which some other application will be embedded (for example, a Tk toplevel can be embedded using the <b>-use</b> option). The window will support the appropriate window manager protocols for things like geometry requests. The window should not have any children of its own in this application. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies the desired height for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd> 
<dt>Name:	<b>menu</b></dt> 
 
<dt>Class:	<b>Menu</b></dt> 
 
<dt>Switch:	<b>-menu</b></dt> 
<dd>Specifies a menu widget to be used as a menubar. On the Macintosh, the menubar will be displayed accross the top of the main monitor. On Microsoft Windows and all UNIX platforms, the menu will appear accross the toplevel window as part of the window dressing maintained by the window manager.</dd> 
<dt>Name:	<b>&quot;&quot;</b></dt> 
 
<dt>Class:	<b>&quot;&quot;</b></dt> 
 
<dt>Switch:	<b>-screen</b></dt> 
<dd>Specifies the screen on which to place the new window. Any valid screen name may be used, even one associated with a different display. Defaults to the same screen as its parent. This option is special in that it may not be specified via the option database, and it may not be modified with the <b>configure</b> method.</dd> 
<dt>Switch:	<b>-title</b></dt> 
<dd>Specifies the title of the toplevel window.</dd> 
<dt>Name:	<b>use</b></dt> 
 
<dt>Class:	<b>Use</b></dt> 
 
<dt>Switch:	<b>-use</b></dt> 
<dd>This option is used for embedding. If the value isn't an empty string, it must be the the window identifier of a container window, specified as a hexadecimal string like the ones returned by the <b>winfo id</b> command. The toplevel widget will be created as a child of the given container instead of the root window for the screen. If the container window is in a Tk application, it must be a frame or toplevel widget for which the <b>-container</b> option was specified. This option may not be changed with the <b>configure</b> method.</dd> 
<dt>Name:	<b>visual</b></dt> 
 
<dt>Class:	<b>Visual</b></dt> 
 
<dt>Switch:	<b>-visual</b></dt> 
<dd>Specifies visual information for the new window in any of the forms accepted by <b>Tk_GetVisual</b>. If this option is not specified, the new window will use the default visual for its screen. The <b>visual</b> option may not be modified with the <b>configure</b> method.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies the desired width for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Toplevel</b> method creates a new toplevel widget (given by the $widget argument). Additional options, described above, may be specified on the command line or in the option database to configure aspects of the toplevel such as its background color and relief. The <b>toplevel</b> command returns the path name of the new window.</p>
<p>A toplevel is similar to a frame except that it is created as a top-level window: its X parent is the root window of a screen rather than the logical parent from its path name. The primary purpose of a toplevel is to serve as a container for dialog boxes and other collections of widgets. The only visible features of a toplevel are its background color and an optional 3-D border to make the toplevel appear raised or sunken.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Toplevel</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class, and the Tk::Wm class.</p> <h2>BINDINGS</h2>
<p>When a new toplevel is created, it has no default event bindings: toplevels are not intended to be interactive.</p> <h2>SEE ALSO</h2>
<p>Tk::Widget Tk::Wm</p> <h2>KEYWORDS</h2>
<p>toplevel, widget</p>
