---

title: "xwininfo(1)"
name: "xwininfo"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xwininfo/"
description: "xwininfo – window information utility for X"
---

<p>xwininfo – window information utility for X</p> <h2>SYNOPSIS</h2>
<pre><code>xwininfo [-help] [-id wdid] [-root] [-name
    wdname] [-int] [-children] [-tree] [-stats] [-bits] [-events] [-size]
    [-wm] [-shape] [-frame] [-all] [-english] [-metric] [-display
    host:dpy] [-version]</code></pre><h2>DESCRIPTION</h2>
<p><i>Xwininfo</i> is a utility for displaying information about windows. Various information is displayed depending on which options are selected. If no options are chosen, <b>-stats</b> is assumed.</p>
<p>The user has the option of selecting the target window with the mouse (by clicking any mouse button in the desired window) or by specifying its window id on the command line with the <b>-id</b> option. Or instead of specifying the window by its id number, the <b>-name</b> option may be used to specify which window is desired by name. There is also a special <b>-root</b> option to quickly obtain information on the screen's root window.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print out the `Usage:' command syntax summary.</dd> 
<dt><b>-id <i>wdid</i></b></dt> 
<dd>This option allows the user to specify a target window <i>wdid</i> on the command line rather than using the mouse to select the target window. This is very useful in debugging X applications where the target window is not mapped to the screen or where the use of the mouse might be impossible or interfere with the application.</dd> 
<dt><b>-name <i>wdname</i></b></dt> 
<dd>This option allows the user to specify that the window named <i>wdname</i> is the target window on the command line rather than using the mouse to select the target window.</dd> 
<dt><b>-root</b></dt> 
<dd>This option specifies that X's root window is the target window. This is useful in situations where the root window is completely obscured.</dd> 
<dt><b>-int</b></dt> 
<dd>This option specifies that all X window ids should be displayed as integer values. The default is to display them as hexadecimal values.</dd> 
<dt><b>-children</b></dt> 
<dd>This option causes the root, parent, and children windows' ids and names of the selected window to be displayed.</dd> 
<dt><b>-tree</b></dt> 
<dd>This option is like <b>-children</b> but displays all children recursively.</dd> 
<dt><b>-stats</b></dt> 
<dd>This option causes the display of various attributes pertaining to the location and appearance of the selected window. Information displayed includes the location of the window, its width and height, its depth, border width, visual id and class, colormap id if any, map state, backing-store hint, and location of the corners.</dd> 
<dt><b>-bits</b></dt> 
<dd>This option causes the display of various attributes pertaining to the selected window's raw bits and how the selected window is to be stored. Displayed information includes the selected window's bit gravity, window gravity, backing-store hint, backing-planes value, backing pixel, and whether or not the window has save-under set.</dd> 
<dt><b>-events</b></dt> 
<dd>This option causes the selected window's event masks to be displayed. Both the event mask of events wanted by some client and the event mask of events not to propagate are displayed.</dd> 
<dt><b>-size</b></dt> 
<dd>This option causes the selected window's sizing hints to be displayed. Displayed information includes: for both the normal size hints and the zoom size hints, the user supplied location if any; the program supplied location if any; the user supplied size if any; the program supplied size if any; the minimum size if any; the maximum size if any; the resize increments if any; and the minimum and maximum aspect ratios if any.</dd> 
<dt><b>-wm</b></dt> 
<dd>This option causes the selected window's window manager hints to be displayed. Information displayed may include whether or not the application accepts input, what the window's icon window # and name is, where the window's icon should go, and what the window's initial state should be.</dd> 
<dt><b>-shape</b></dt> 
<dd>This option causes the selected window's window and border shape extents to be displayed.</dd> 
<dt><b>-frame</b></dt> 
<dd>This option causes window manager frames to be considered when manually selecting windows.</dd> 
<dt><b>-metric</b></dt> 
<dd>This option causes all individual height, width, and x and y positions to be displayed in millimeters as well as number of pixels, based on what the server thinks the resolution is. Geometry specifications that are in <b>+x+y</b> form are not changed.</dd> 
<dt><b>-english</b></dt> 
<dd>This option causes all individual height, width, and x and y positions to be displayed in inches (and feet, yards, and miles if necessary) as well as number of pixels. <b>-metric</b> and <b>-english</b> may both be enabled at the same time.</dd> 
<dt><b>-all</b></dt> 
<dd>This option is a quick way to ask for all information possible.</dd> 
<dt><b>-d, -display <i>host:dpy</i></b></dt> 
<dd>This option allows you to specify the server to connect to; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-version</b></dt> 
<dd>This option indicates that <i>xwininfo</i> should print its version information and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<p>The following is a sample summary taken with no options specified:</p>
<p>xwininfo: Window id: 0x60000f &quot;xterm&quot;</p>
<p> <br/> Absolute upper-left X: 2 <br/> Absolute upper-left Y: 85 <br/> Relative upper-left X: 0 <br/> Relative upper-left Y: 25 <br/> Width: 579 <br/> Height: 316 <br/> Depth: 8 <br/> Visual: 0x1e <br/> Visual Class: PseudoColor <br/> Border width: 0 <br/> Class: InputOutput <br/> Colormap: 0x27 (installed) <br/> Bit Gravity State: NorthWestGravity <br/> Window Gravity State: NorthWestGravity <br/> Backing Store State: NotUseful <br/> Save Under State: no <br/> Map State: IsViewable <br/> Override Redirect State: no <br/> Corners: +2+85 -699+85 -699-623 +2-623 <br/> -geometry 80x24+0+58</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>To get the default host and display number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-xprop/">xprop</a></i>(1), <i><a href="/docs/linux/man/1-xdpyinfo/">xdpyinfo</a></i>(1), <i><a href="/docs/linux/man/1-xdriinfo/">xdriinfo</a></i>(1), <i><a href="/docs/linux/man/1-xvinfo/">xvinfo</a></i>(1), <i><a href="/docs/linux/man/1-glxinfo/">glxinfo</a></i>(1)</p> <h2>BUGS</h2>
<p>Using <b>-stats -bits</b> shows some redundant information.</p>
<p>The <b>-geometry</b> string displayed must make assumptions about the window's border width and the behavior of the application and the window manager. As a result, the location given is not always correct.</p> <h2>AUTHOR</h2>
<p>Mark Lillibridge, MIT Project Athena</p>
