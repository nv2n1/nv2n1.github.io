---
title: "toplevel(3)"
name: "toplevel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-toplevel/"
description: "toplevel – Create and manipulate 'toplevel' main and popup window widgets"
---

<p>toplevel – Create and manipulate 'toplevel' main and popup window widgets</p> <h2>SYNOPSIS</h2>
<pre><code>toplevel pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-borderwidth	-highlightcolor	-pady</b>
<b>-cursor	-highlightthickness	-relief</b>
<b>-highlightbackground	-padx	-takefocus</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-background</b>
Database Name:	<b>background</b>
Database Class:	<b>Background</b></pre>
<dl> 
 
<dd>This option is the same as the standard <b>-background</b> option except that its value may also be specified as an empty string. In this case, the widget will display no background or border, and no colors will be consumed from its colormap for its background and border.</dd>
</dl>

<pre>Command-Line Name:	<b>-class</b>
Database Name:	<b>class</b>
Database Class:	<b>Class</b></pre>
<dl> 
 
<dd>Specifies a class for the window. This class will be used when querying the option database for the window's other options, and it will also be used later for other purposes such as bindings. Some window managers display the class name for windows in their dock while some others display the window title. The <b>-class</b> option may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-colormap</b>
Database Name:	<b>colormap</b>
Database Class:	<b>Colormap</b></pre>
<dl> 
 
<dd>Specifies a colormap to use for the window. The value may be either <b>new</b>, in which case a new colormap is created for the window and its children, or the name of another window (which must be on the same screen and have the same visual as <i>pathName</i>), in which case the new window will use the colormap from the specified window. If the <b>-colormap</b> option is not specified, the new window uses the default colormap of its screen. This option may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-container</b>
Database Name:	<b>container</b>
Database Class:	<b>Container</b></pre>
<dl> 
 
<dd>The value must be a boolean. If true, it means that this window will be used as a container in which some other application will be embedded (for example, a Tk toplevel can be embedded using the <b>-use</b> option). The window will support the appropriate window manager protocols for things like geometry requests. The window should not have any children of its own in this application. This option may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies the desired height for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl>

<pre>Command-Line Name:	<b>-menu</b>
Database Name:	<b>menu</b>
Database Class:	<b>Menu</b></pre>
<dl> 
 
<dd>Specifies a menu widget to be used as a menubar. On the Macintosh, the menubar will be displayed across the top of the main monitor. On Microsoft Windows and all UNIX platforms, the menu will appear across the toplevel window as part of the window dressing maintained by the window manager.</dd>
</dl>

<pre>Command-Line Name:	<b>-screen</b>
Database Name:	<b></b>
Database Class:	<b></b></pre>
<dl> 
 
<dd>Specifies the screen on which to place the new window. Any valid screen name may be used, even one associated with a different display. Defaults to the same screen as its parent. This option is special in that it may not be specified via the option database, and it may not be modified with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-use</b>
Database Name:	<b>use</b>
Database Class:	<b>Use</b></pre>
<dl> 
 
<dd>This option is used for embedding. If the value is not an empty string, it must be the window identifier of a container window, specified as a hexadecimal string like the ones returned by the <b>winfo id</b> command. The toplevel widget will be created as a child of the given container instead of the root window for the screen. If the container window is in a Tk application, it must be a frame or toplevel widget for which the <b>-container</b> option was specified. This option may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-visual</b>
Database Name:	<b>visual</b>
Database Class:	<b>Visual</b></pre>
<dl> 
 
<dd>Specifies visual information for the new window in any of the forms accepted by <b>Tk_GetVisual</b>. If this option is not specified, the new window will use the default visual for its screen. The <b>-visual</b> option may not be modified with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies the desired width for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>toplevel</b> command creates a new toplevel widget (given by the <i>pathName</i> argument). Additional options, described above, may be specified on the command line or in the option database to configure aspects of the toplevel such as its background color and relief. The <b>toplevel</b> command returns the path name of the new window.</p>
<p>A toplevel is similar to a <b>frame</b> except that it is created as a top-level window: its X parent is the root window of a screen rather than the logical parent from its Tk path name. The primary purpose of a toplevel is to serve as a container for dialog boxes and other collections of widgets. The only visible features of a toplevel are its background color and an optional 3-D border to make the toplevel appear raised or sunken.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>toplevel</b> command creates a new Tcl command whose name is the same as the path name of the toplevel's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
 <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>PathName</i> is the name of the command, which is the same as the toplevel widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for toplevel widgets:</p>
<dl> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>toplevel</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>toplevel</b> command.</dd>
</dl> <h2>BINDINGS</h2>
<p>When a new toplevel is created, it has no default event bindings: toplevels are not intended to be interactive.</p>
<p>Be aware that bindings on toplevels may receive events from subwidgets.</p> <h2>SEE ALSO</h2>
<p>bind(3tk), bindtags(3tk), frame(3tk), wm(3tk)</p> <h2>KEYWORDS</h2>
<p>toplevel, widget</p>
