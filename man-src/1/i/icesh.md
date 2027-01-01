---
title: "icesh(1)"
name: "icesh"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icesh/"
description: "icesh provides two types of commands:"
---

<h3>NAME</h3>
<pre> icesh - control window properties and the IceWM window manager
</pre> <h3>SYNOPSIS</h3>
<dl> 
<dt><b>icesh</b> <i>OPTIONS|ACTIONS</i>+</dt> 

</dl> <h3>DESCRIPTION</h3>
<p><b>icesh</b> provides two types of commands:</p>
<dl> 
<dt>1. Commands to directly interact with icewm:</dt> 
<dd>These are listed in the section &quot;MANAGER ACTIONS&quot; below. They are easy to use, because they don't require to select one or more windows. For example, &quot;icesh restart&quot; will restart icewm and &quot;icesh clients&quot; lists the applications that are managed by icewm.</dd> 
<dt>2. Commands that operate on a selection of windows:</dt> 
<dd>See the section &quot;WINDOW ACTIONS&quot; below. For example, &quot;icesh close&quot; is a request to close a window, but which window? Now icesh will turn the mouse pointer into a crosshair. Click on a window and a close request will be sent to that application. <p>The power of icesh lies in its ability to programmatically select one or more windows and operate on that selection. This can be used in scripts and in <b>icewm-keys</b>(5) to define your own window management hotkeys. For example, to immediately close all xterm windows do &quot;icesh -c xterm close&quot;.</p> <p>There are a dozen &quot;SELECT OPTIONS&quot; to select windows. They start with a '-' or a '+'. The '-' starts a new selection, while the '+' adds more windows to an existing selection.</p> <p>This selection of windows can be reduced by &quot;FILTER OPTIONS&quot;. These remove unwanted windows from the current selection. Multiple filter options can be given. For example, &quot;icesh -c xterm -W this close&quot; will close only those xterms that are shown on the current workspace. The xterms on other workspaces are filtered out by the &quot;-W this&quot; filter option.</p> </dd>
</dl>
<p>There is no limit to the number of commands, selections, filters and actions that you can give to a single icesh command. They are processed and evaluated one by one from left to right. This makes icesh a small declarative programming language. Have a look at some examples near the end of this document.</p> <h3>OPTIONS</h3>
<p><b>icesh</b> recognizes the following options:</p> <h3>SELECT OPTIONS</h3>
<p>Select options specify the window or windows to which subsequent actions apply. If none is given, but an action does require a window, then a selection crosshair is shown to select the desired window interactively. The manager actions do not require window options.</p>
<p>The following options <i>select</i> one or more client windows. If needed, they can be repeated for successive actions.</p>
<dl> 
<dt><b>-a</b>, <b>-all</b></dt> 
<dd>Selects all client windows of the window manager.</dd> 
<dt><b>-f</b>, <b>-focus</b>, <b>+f</b>, <b>+focus</b></dt> 
<dd>Selects the application window that is currently focused. The option with minus sign replaces the existing selection with the focused window. With a plus sign the focused window is added to an existing selection.</dd> 
<dt><b>+g</b>, <b>+group</b></dt> 
<dd>Extend the current selection with client windows that belong to the same application window group.</dd> 
<dt><b>-r</b>, <b>-root</b>, <b>+r</b>, <b>+root</b></dt> 
<dd>Selects the root window. The option with minus sign replaces the existing selection with the root window. With a plus sign the root window is added to an existing selection.</dd> 
<dt><b>-s</b>, <b>-shown</b></dt> 
<dd>Selects all client windows that are on the current workspace.</dd> 
<dt><b>-t</b>, <b>-top</b></dt> 
<dd>Selects all toplevel windows from the display unconditionally. This includes windows that have never been mapped and windows with the override redirect bit set to evade management.</dd> 
<dt><b>-w</b>, <b>-window</b>, <b>+w</b>, <b>+window</b> <i>WINDOW_ID</i></dt> 
<dd>Specifies the identifier of the window, <i>WINDOW_ID</i>, for which the action applies. Special identifiers are <b>root</b> for the root window and <b>focus</b> for the currently focused window. The option with minus sign replaces the existing selection. With a plus sign the window is added to an existing selection.</dd> 
<dt><b>-x</b>, <b>-xembed</b></dt> 
<dd>Selects all windows that are embedded using the <i>XEMBED</i> protocol.</dd> 
<dt><b>+c</b>, <b>+class</b> <i>CLASS</i></dt> 
<dd>Extend the current selection with client windows that have a <i>WM_CLASS</i> property equal to <i>CLASS</i>. This is the resource instance and class name. If <i>CLASS</i> contains a period, only windows with exactly the same <i>WM_CLASS</i> property are matched. If there is no period, windows of the same class and windows of the same instance are selected.</dd> 
<dt><b>+C</b>, <b>+Class</b></dt> 
<dd>Extend the current selection with client windows that have a <i>WM_CLASS</i> property <i>similar</i> to the already selected set of windows.</dd> 
<dt><b>-D</b>, <b>-Dockapps</b></dt> 
<dd>Selects all Dockapp applications that are managed by icewm.</dd> 
<dt><b>+P</b>, <b>+Pid</b></dt> 
<dd>Extend the current selection with client windows that have the same process identifier as one of the selected windows.</dd> 
<dt><b>-T</b></dt> 
<dd>Selects the IceWM taskbar.</dd> 
<dt><b>-A</b>, <b>-Await</b></dt> 
<dd>Wait for one or more new client windows to appear and make that the new selection.</dd>
</dl> <h3>FILTER OPTIONS</h3>
<p>The following options <i>filter</i> the currently selected set of windows. If no previous <i>select</i> option was given then a <b>-all</b> option is implicitly assumed to filter all client windows.</p>
<dl> 
<dt><b>-c</b>, <b>-class</b> <i>CLASS</i></dt> 
<dd>Filters the set of windows on their <i>WM_CLASS</i> property. This is the resource instance and class name. If <i>CLASS</i> contains a period, only windows with exactly the same <i>WM_CLASS</i> property are matched. If there is no period, windows of the same class and windows of the same instance (aka. <i>-name</i>) are selected.</dd> 
<dt><b>-l</b>, <b>-last</b></dt> 
<dd>Filter clients and keep only the most recent client.</dd> 
<dt><b>-m</b>, <b>-machine</b> <i>HOST</i></dt> 
<dd>Filters clients by host name. Clients with a WM_CLIENT_MACHINE property equal to <i>HOST</i> are selected.</dd> 
<dt><b>-n</b>, <b>-name</b> <i>NAME</i></dt> 
<dd>Filters clients by _NET_WM_NAME or WM_NAME. <i>NAME</i> matches any part of the property value. To match at the beginning use a &quot;^&quot; prefix. To match at the end use a &quot;$&quot; suffix.</dd> 
<dt><b>-p</b>, <b>-pid</b> <i>PID</i></dt> 
<dd>Filters clients by process ID. Clients are selected that have a process ID of <i>PID</i>, when libXRes is at version 1.2, or that have a _NET_WM_PID property equal to <i>PID</i>.</dd> 
<dt><b>-u</b>, <b>-unmapped</b></dt> 
<dd>Filter clients and keep those that are currently not viewable. These are hidden, minimized, rolled-up, or on another workspace.</dd> 
<dt><b>-v</b>, <b>-viewable</b></dt> 
<dd>Filter clients and keep only those that are currently viewable. These clients are mapped on the current workspace.</dd> 
<dt><b>-k</b>, <b>-kovered</b></dt> 
<dd>Filter clients and keep only those that are currently viewable and that are at least partially covered by another viewable window.</dd> 
<dt><b>-G</b>, <b>-Gravity</b> <i>GRAVITY</i></dt> 
<dd>Filters clients by the window gravity field of the WM_NORMAL_HINTS property. Clients with a gravity equal to <i>GRAVITY</i> are selected. If <i>GRAVITY</i> starts with an exclamation mark then the filtering is inverted.</dd> 
<dt><b>-L</b>, <b>-Layer</b> <i>LAYER</i></dt> 
<dd>Filters clients by <i>GNOME window layer</i>, which can either be a layer name or a layer number. See EXPRESSIONS below. If <i>LAYER</i> starts with an exclamation mark then the filtering is inverted.</dd> 
<dt><b>-N</b>, <b>-Netstate</b> <i>STATE</i></dt> 
<dd>Filters clients by <i>EWMH window state</i>. Clients that have at least an EWMH window state of <i>STATE</i> are selected. This state refers to details like <b>MINIZED</b> or <b>MAXIMIZED</b>. See EXPRESSIONS below. If <i>STATE</i> starts with an exclamation mark then the filtering is inverted. A question mark &quot;?&quot; filters clients with any bit set in <i>STATE</i>.</dd> 
<dt><b>-P</b>, <b>-Property</b> <i>PROP[=value]</i></dt> 
<dd>Filters clients by property. Clients that have a property <i>PROP</i> are selected. If the optional <i>value</i> is given, the match succeeds only if <i>PROP</i> is a string, window, cardinal, or atom, with a value equal to <i>value</i>. The filtering is inverted if <i>PROP</i> starts with an exclamation mark.</dd> 
<dt><b>-R</b>, <b>-Role</b> <i>ROLE</i></dt> 
<dd>Filters clients by WM_WINDOW_ROLE. Clients that have a WM_WINDOW_ROLE property value equal to <i>ROLE</i> are selected. The filtering is inverted if <i>ROLE</i> starts with an exclamation mark.</dd> 
<dt><b>-W</b>, <b>-Workspace</b> <i>WORKSPACE</i></dt> 
<dd>Filter clients by workspace. Workspace <i>WORKSPACE</i> is either a workspace name, or a workspace number counting from zero, or the word &quot;this&quot; for the current workspace, or the word &quot;All&quot; for all workspaces. If <i>WORKSPACE</i> starts with an exclamation mark then the filtering is inverted.</dd> 
<dt><b>-X</b>, <b>-Xinerama</b> <i>MONITOR</i></dt> 
<dd>Limit clients by <i>RandR</i>/<i>Xinerama</i> monitor. Only operate on clients that are displayed on <i>MONITOR</i>, where <i>MONITOR</i> can be &quot;All&quot; for all monitors, &quot;this&quot; for the monitor where the active window is displayed, or a monitor number starting from zero. See the output of &quot;randr&quot; or &quot;xinerama&quot; below.</dd> 
<dt><b>-Z</b>, <b>-Zerminal</b></dt> 
<dd>Keep only terminals: clients that have forked a shell.</dd>
</dl> <h3>GENERAL OPTIONS</h3>
<p>The following options are identical for every IceWM command.</p>
<dl> 
<dt><b>-d</b>, <b>-display</b> <i>DISPLAY</i></dt> 
<dd>Specifies the X11 DISPLAY. If unspecified, defaults to <b>$DISPLAY</b><b></b>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief usage statement to <i>stdout</i> and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version to <i>stdout</i> and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions to <i>stdout</i> for the program and exit.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't complain if no matching windows could be found.</dd>
</dl> <h3>ACTIONS</h3>
<p><b>icesh</b> expects one or more action arguments. There are two kinds of actions: <i>window actions</i> and <i>manager actions</i>. The first operates on the selected windows. The second directly interacts with the <b>icewm</b> window manager.</p> <h3>WINDOW ACTIONS</h3>
<p>The following actions affect the selected window or windows.</p>
<dl> 
<dt><b>activate</b></dt> 
<dd>Activate the window, aka. <i>to focus</i>.</dd> 
<dt><b>close</b></dt> 
<dd>Send a close request to the client that created the window.</dd> 
<dt><b>kill</b></dt> 
<dd>Force an immediate close down of the client that created the window.</dd> 
<dt><b>id</b></dt> 
<dd>Print window identifiers for the selected windows.</dd> 
<dt><b>pid</b></dt> 
<dd>Print process identifiers for the selected windows.</dd> 
<dt><b>list</b></dt> 
<dd>Show window details, like geometry and names.</dd> 
<dt><b>lower</b></dt> 
<dd>Lower the window.</dd> 
<dt><b>raise</b></dt> 
<dd>Raise the window.</dd> 
<dt><b>above</b></dt> 
<dd>Stack the window above others.</dd> 
<dt><b>below</b></dt> 
<dd>Stack the window below others.</dd> 
<dt><b>rollup</b></dt> 
<dd>Rollup the specified window.</dd> 
<dt><b>fullscreen</b></dt> 
<dd>Set the window to fullscreen.</dd> 
<dt><b>maximize</b></dt> 
<dd>Maximize the window.</dd> 
<dt><b>horizontal</b></dt> 
<dd>Maximize the window only horizontally.</dd> 
<dt><b>vertical</b></dt> 
<dd>Maximize the window only vertically.</dd> 
<dt><b>minimize</b></dt> 
<dd>Minimize the window.</dd> 
<dt><b>restore</b></dt> 
<dd>Restore the window to normal and clear urgency.</dd> 
<dt><b>hide</b></dt> 
<dd>Hide the window.</dd> 
<dt><b>unhide</b></dt> 
<dd>Reveal the window.</dd> 
<dt><b>skip</b></dt> 
<dd>Don't show the window on the taskbar.</dd> 
<dt><b>unskip</b></dt> 
<dd>Do show the window on the taskbar.</dd> 
<dt><b>sticky</b></dt> 
<dd>Show the window on all workspaces.</dd> 
<dt><b>unsticky</b></dt> 
<dd>Show the window on just one workspace.</dd> 
<dt><b>urgent</b></dt> 
<dd>Set the urgency flag to flash the task button.</dd> 
<dt><b>resize</b> <i>WIDTH</i> <i>HEIGHT</i></dt> 
<dd>Resize window to <i>WIDTH</i> by <i>HEIGHT</i> window units. For text based applications like terminals, a window unit is the size of a single character cell.</dd> 
<dt><b>sizeto</b> <i>WIDTH</i> <i>HEIGHT</i></dt> 
<dd>Resize window to <i>WIDTH</i> by <i>HEIGHT</i> pixels. If <i>WIDTH</i> or <i>HEIGHT</i> ends with a percent sign &quot;%&quot;, then they refer to a percentage of the desktop work area. For instance, &quot;sizeto 50% 100%&quot; resizes to half the desktop width and whatever height is available above or below the taskbar.</dd> 
<dt><b>sizeby</b> <i>WIDTH</i> <i>HEIGHT</i></dt> 
<dd>Resize window by <i>WIDTH</i> by <i>HEIGHT</i> pixels. If <i>WIDTH</i> or <i>HEIGHT</i> ends with a percent sign &quot;%&quot;, then they refer to a percentage of the current window size. For instance, &quot;sizeby 50% 200&quot; increases the width by 50% and increases the height by 200 pixels.</dd> 
<dt><b>move</b> <i>X</i> <i>Y</i></dt> 
<dd>Move the selected window or windows to the screen position <i>X</i> <i>Y</i>. To specify <i>X</i> or <i>Y</i> values relative to the right side or bottom side precede the value with an extra minus sign, like in &quot;move -+10 --20&quot;. When <i>X</i> or <i>Y</i> end with a percent sign &quot;%&quot;, they refer to a percentage of the desktop work area.</dd> 
<dt><b>moveby</b> <i>X</i> <i>Y</i></dt> 
<dd>Displace window by <i>X</i> <i>Y</i> pixels.</dd> 
<dt><b>mousemove</b></dt> 
<dd>Start a mouse controlled movement of the window.</dd> 
<dt><b>center</b></dt> 
<dd>Position the window in the center of the desktop work area.</dd> 
<dt><b>left</b></dt> 
<dd>Position the window against the left side of the desktop work area.</dd> 
<dt><b>right</b></dt> 
<dd>Position the window against the right side of the desktop work area.</dd> 
<dt><b>top</b></dt> 
<dd>Position the window against the top side of the desktop work area.</dd> 
<dt><b>bottom</b></dt> 
<dd>Position the window against the bottom side of the desktop work area.</dd> 
<dt><b>setIconTitle</b> <i>TITLE</i></dt> 
<dd>Set the icon title to <i>TITLE</i>.</dd> 
<dt><b>getIconTitle</b></dt> 
<dd>Print the icon title.</dd> 
<dt><b>setWindowTitle</b> <i>TITLE</i></dt> 
<dd>Set the window title to <i>TITLE</i>.</dd> 
<dt><b>getWindowTitle</b></dt> 
<dd>Print the window title.</dd> 
<dt><b>setGeometry</b> <i>GEOMETRY</i></dt> 
<dd>Set the window geometry to <i>GEOMETRY</i>. This geometry should be specified in a format that can be parsed by <b><a href="/docs/linux/man/3-xparsegeometry/">XParseGeometry</a></b>(3). Negative offsets are with respect to the bottom or right side of the screen. Use &quot;+-&quot; for a truly negative position.</dd> 
<dt><b>getGeometry</b></dt> 
<dd>Print the window geometry.</dd> 
<dt><b>setClass</b> <i>CLASS</i></dt> 
<dd>Set the resource name and class to <i>CLASS</i>, which should be a resource name and a resource class connected by a dot. To preserve either the existing name or class, use a percentage sign for that part.</dd> 
<dt><b>getClass</b></dt> 
<dd>Print the resource name and class.</dd> 
<dt><b>netState</b> <i>[STATE]</i></dt> 
<dd>If <i>STATE</i> is omitted then it shows the <i>EWMH window state</i>. If <i>STATE</i> starts with a &quot;+&quot; then flags in <i>STATE</i> are appended to the existing <i>EWMH window state</i>. If <i>STATE</i> starts with a &quot;-&quot; then flags in <i>STATE</i> are removed from the existing <i>EWMH window</i> <i>state</i>. If <i>STATE</i> starts with a &quot;^&quot; then flags in <i>STATE</i> are toggled with respect to the existing <i>EWMH window state</i>. If <i>STATE</i> starts with a &quot;=&quot; then the <i>EWMH window state</i> is set to <i>STATE</i>. See EXPRESSIONS below. A list of <i>EWMH flags</i> can be found in the output of &quot;icesh symbols&quot;.</dd> 
<dt><b>setLayer</b> <i>LAYER</i></dt> 
<dd>Move the specified window to another <i>window layer</i>. See EXPRESSIONS below for a list of <i>LAYER</i> symbols.</dd> 
<dt><b>getLayer</b></dt> 
<dd>Print the <i>window layer</i> for the specified window.</dd> 
<dt><b>setWorkspace</b> <i>WORKSPACE</i></dt> 
<dd>Move the specified window to another workspace. Select the root window to change the current workspace. If <i>WORKSPACE</i> is &quot;All&quot; then the specified window becomes visible on all workspaces. Specify &quot;this&quot; for the current workspace, &quot;next&quot; for the subsequent workspace or &quot;prev&quot; for the preceding workspace.</dd> 
<dt><b>getWorkspace</b></dt> 
<dd>Print the workspace for the specified window.</dd> 
<dt><b>opacity</b> [<i>OPACITY</i>]</dt> 
<dd>Print the window opacity if <i>OPACITY</i> is not given, otherwise set the window opacity to <i>OPACITY</i>.</dd> 
<dt><b>setTrayOption</b> <i>TRAYOPTION</i></dt> 
<dd>Set the <i>IceWM tray option</i> for the specified window to <i>TRAYOPTION</i>. See <i>IceWM tray options</i>, below, for <i>TRAYOPTION</i> symbols.</dd> 
<dt><b>getTrayOption</b></dt> 
<dd>Print the <i>IceWM tray option</i> for the specified window.</dd> 
<dt><b>setNormalGravity</b> <i>GRAVITY</i></dt> 
<dd>Set the window gravity field in the WM_NORMAL_HINTS property for the specified window to <i>GRAVITY</i>. See below for <i>GRAVITY</i> symbols.</dd> 
<dt><b>getNormalGravity</b></dt> 
<dd>Print the window gravity from the WM_NORMAL_HINTS property for the specified window.</dd> 
<dt><b>setWindowGravity</b> <i>GRAVITY</i></dt> 
<dd>Set the window gravity for the specified window to <i>GRAVITY</i>. See below for <i>GRAVITY</i> symbols.</dd> 
<dt><b>getWindowGravity</b></dt> 
<dd>Print the window gravity for the specified window.</dd> 
<dt><b>setBitGravity</b> <i>GRAVITY</i></dt> 
<dd>Set the bit gravity&gt; for the specified window to <i>GRAVITY</i>. See below for <i>GRAVITY</i> symbols.</dd> 
<dt><b>getBitGravity</b></dt> 
<dd>Print the bit gravity for the specified window.</dd> 
<dt><b>motif</b> [<b>funcs</b> <i>FUNCTIONS</i> | <b>decor</b> <i>DECORATIONS</i> | <b>remove</b>]</dt> 
<dd>Query, set or modify the &quot;_MOTIF_WM_HINTS&quot; property for the specified window. Without arguments <b>motif</b> will show the current value, but only if the window has such a property. The property can be removed or reset with the <b>remove</b> argument. With <b>funcs</b> and <b>decor</b> individual fields of this property can be enabled or disabled. If <i>FUNCTIONS</i> or <i>DECORATIONS</i> starts with a minus or plus sign then the existing value is modified, otherwise it is set to the new value. Note that if &quot;All&quot; is set, other set fields are disabled and cleared fields are enabled.</dd> 
<dt><b>borderless</b></dt> 
<dd>Hide the frame borders and title.</dd> 
<dt><b>bordered</b></dt> 
<dd>Show the frame borders and title.</dd> 
<dt><b>denormal</b></dt> 
<dd>Remove the WM_NORMAL_HINTS property, if it exists. This lifts font-size restrictions on resizing, especially for terminals.</dd> 
<dt><b>prop</b> <i>PROPERTY</i></dt> 
<dd>Print the value of property <i>PROPERTY</i>, if it is present.</dd> 
<dt><b>properties</b></dt> 
<dd>Print all properties and their values.</dd> 
<dt><b>frame</b></dt> 
<dd>Print the identifier of the window frame.</dd> 
<dt><b>extents</b></dt> 
<dd>Print the window identifier and the frame border sizes: left, right, top and bottom.</dd> 
<dt><b>focusmodel</b></dt> 
<dd>Print the ICCCM focus model as advertised by the client window. This is either Locally, Passive, Globally or NoInput.</dd> 
<dt><b>override</b> [<i>0|1</i>]</dt> 
<dd>Print the override redirect status for the window, or if either 0 or 1 is given, then disable or enable the override redirect status.</dd> 
<dt><b>tabto</b> <i>label</i></dt> 
<dd>Move the windows as tabs to a frame that has &quot;frame&quot; label <i>label</i>. Such a frame is created if needed.</dd> 
<dt><b>untab</b></dt> 
<dd>Move each window to its own frame, if it is currently tabbed.</dd> 
<dt><b>loadicon</b> <i>image.pam</i></dt> 
<dd>Load an icon from file, which must be in the PAM image format, with dimensions at most 256, a depth of 4, and type <i>RGB_ALPHA</i>.</dd> 
<dt><b>saveicon</b> <i>file000.pam</i></dt> 
<dd>Save an icon to a new file in the PAM image format. Digits are increased to generate a unique new filename for each window. The window must have a <i>_NET_WM_ICON</i> property.</dd> 
<dt><b>usertime</b></dt> 
<dd>Show the time of last user interaction in milliseconds.</dd> 
<dt><b>click</b> <i>window-x</i> <i>window-y</i> <i>button</i></dt> 
<dd>Send a button press and release event at position (<i>window-x</i>, <i>window-y</i>). A negative position is relative to the bottom right corner. The mouse pointer is warped to the position before sending the events. The button number should be between 1 and 5 inclusive.</dd> 
<dt><b>monitors</b> <i>top</i> <i>bottom</i> <i>left</i> <i>right</i></dt> 
<dd>This sets the monitors to use for fullscreen. Top, bottom, left, and right are indices of the <i>icesh xinerama</i> command.</dd> 
<dt><b>spy</b></dt> 
<dd>Observe the selected windows and report any changes. This includes focus, visibility, position, size and all window properties. To monitor all of the protocol request messages that client applications may send to icewm, also spy on the root window.</dd> 
<dt><b>stacking</b></dt> 
<dd>Sort the list of windows from topmost to bottom-most.</dd> 
<dt><b>reverse</b></dt> 
<dd>Reverse the order of the list of windows.</dd> 
<dt><b>switchmenu</b></dt> 
<dd>Output the list as a menu for icewm's QuickSwitch. This action is to be used in a <b>switchkey</b> directive in the &quot;keys&quot; file.</dd> 
<dt><b>print</b> <i>format</i></dt> 
<dd>For each window in the selection, print a line according to <i>format</i>. Here common backslash-escapes are recognized as well as the following percent formatting options:</dd>
</dl> <dl> 
<dt><b>%</b></dt> 
<dd>A literal percent sign.</dd> 
<dt><b>h</b></dt> 
<dd>The window height.</dd> 
<dt><b>w</b></dt> 
<dd>The window width.</dd> 
<dt><b>x</b></dt> 
<dd>The window x-position.</dd> 
<dt><b>y</b></dt> 
<dd>The window y-position.</dd> 
<dt><b>g</b></dt> 
<dd>The window geometry.</dd> 
<dt><b>i</b></dt> 
<dd>The window identifying handle.</dd> 
<dt><b>o</b></dt> 
<dd>An icon name.</dd> 
<dt><b>p</b></dt> 
<dd>The process-ID of the window application.</dd> 
<dt><b>c</b></dt> 
<dd>The WM_CLASS property of the window.</dd> 
<dt><b>m</b></dt> 
<dd>The WM_CLIENT_MACHINE property of the window.</dd> 
<dt><b>t</b></dt> 
<dd>The window title.</dd> 
<dt><b>W</b></dt> 
<dd>The current workspace of the window.</dd>
</dl> <p>Each percent format option may start with a minus sign for left-alignment and have a numeric field width.</p> <h3>MANAGER ACTIONS</h3>
<p>The following actions control the IceWM window manager and therefore do not require a window <i>select</i> or <i>filter</i> option:</p>
<dl> 
<dt><b>listWorkspaces</b></dt> 
<dd>List the names of all workspaces.</dd> 
<dt><b>current</b></dt> 
<dd>Show the number and name of the current workspace.</dd> 
<dt><b>goto</b> <i>WORKSPACE</i></dt> 
<dd>Change the current workspace to <i>WORKSPACE</i>. Specify &quot;next&quot; for the subsequent workspace or &quot;prev&quot; for the preceding workspace.</dd> 
<dt><b>workspaces</b> [<i>COUNT</i>]</dt> 
<dd>Print the number of workspaces if <i>COUNT</i> is not given, otherwise set the number of workspaces to <i>COUNT</i>.</dd> 
<dt><b>getWorkspaceName</b> <i>INDEX</i></dt> 
<dd>Print the name of workspace <i>INDEX</i>, where <i>INDEX</i> is a workspace number starting from zero.</dd> 
<dt><b>getWorkspaceNames</b></dt> 
<dd>Print the name of all workspaces, one per line of output.</dd> 
<dt><b>setWorkspaceName</b> <i>INDEX</i> <i>NAME</i></dt> 
<dd>Change the name of the workspace <i>INDEX</i> to <i>NAME</i>, where <i>INDEX</i> is a workspace number starting from zero.</dd> 
<dt><b>setWorkspaceNames</b> <i>NAME</i> [<i>NAME</i>]*</dt> 
<dd>Change the workspace names to the list of <i>NAME</i>s.</dd> 
<dt><b>addWorkspace</b> <i>NAME</i></dt> 
<dd>Create a new workspace with name <i>NAME</i>.</dd> 
<dt><b>desktop</b> [<i>SHOWING</i>]</dt> 
<dd>If <i>SHOWING</i> is 1 then set &quot;showing the desktop&quot; mode. If <i>SHOWING</i> is 0 then turn off &quot;showing the desktop&quot;. Print the current mode if <i>SHOWING</i> is not given.</dd> 
<dt><b>workarea</b></dt> 
<dd>Print the dimensions of the work area for the current workspace. This is the desktop, but minus space occupied by dock and panel windows.</dd> 
<dt><b>randr</b></dt> 
<dd>Summarize the <i>RandR</i> configuration.</dd> 
<dt><b>xinerama</b></dt> 
<dd>Summarize the <i>Xinerama</i> configuration.</dd> 
<dt><b>check</b></dt> 
<dd>Print information about the current window manager, like name, version, class, locale, command, host name and pid.</dd> 
<dt><b>clients</b></dt> 
<dd>List all managed client windows, their titles and geometries.</dd> 
<dt><b>shown</b></dt> 
<dd>List all mapped client windows for the current desktop, their titles and geometries.</dd> 
<dt><b>windows</b></dt> 
<dd>List all toplevel windows, their titles and geometries.</dd> 
<dt><b>systray</b></dt> 
<dd>List applications that are managed by the IceWM system tray.</dd> 
<dt><b>xembed</b></dt> 
<dd>List application windows that are embedded using the <i>XEMBED</i> protocol. This is another way to discover system tray applications.</dd> 
<dt><b>logout</b></dt> 
<dd>Let icewm execute the &quot;LogoutCommand&quot;.</dd> 
<dt><b>reboot</b></dt> 
<dd>Let icewm execute the &quot;RebootCommand&quot;.</dd> 
<dt><b>shutdown</b></dt> 
<dd>Let icewm execute the &quot;ShutdownCommand&quot;.</dd> 
<dt><b>cancel</b></dt> 
<dd>Let icewm cancel the logout/reboot/shutdown.</dd> 
<dt><b>about</b></dt> 
<dd>Let icewm show the about window.</dd> 
<dt><b>windowlist</b></dt> 
<dd>Let icewm show the window list window.</dd> 
<dt><b>restart</b></dt> 
<dd>Let icewm restart itself.</dd> 
<dt><b>suspend</b></dt> 
<dd>Let icewm execute the &quot;SuspendCommand&quot;.</dd> 
<dt><b>hibernate</b></dt> 
<dd>Let icewm execute the &quot;HibernateCommand&quot;.</dd> 
<dt><b>winoptions</b></dt> 
<dd>Let icewm reload the &quot;winoptions&quot;. This only affects new windows.</dd> 
<dt><b>keys</b></dt> 
<dd>Let icewm reload the &quot;keys&quot; file.</dd> 
<dt><b>toolbar</b></dt> 
<dd>Let icewm reload the &quot;toolbar&quot; file.</dd> 
<dt><b>refresh</b></dt> 
<dd>Let icewm refresh the desktop background.</dd> 
<dt><b>guievents</b></dt> 
<dd>Monitor the <b>ICEWM_GUI_EVENT</b> property and report all changes. Hit &quot;Ctrl+C&quot; to abort this and continue with the next command.</dd> 
<dt><b>delay</b> [<i>time</i>]</dt> 
<dd>Stop execution for <i>time</i> or 0.1 seconds.</dd> 
<dt><b>runonce</b> <i>program</i> [<i>arguments...</i>]</dt> 
<dd>This action is meant to be used together with the <b>-class</b> option. Only if no window is matched by <i>WM_CLASS</i> then <i>program</i> [<i>arguments...</i>] is executed.</dd> 
<dt><b>loop</b> [<i>count</i>]</dt> 
<dd>Loop back to the beginning of the command and repeat. The optional <i>count</i> limits the number of repetitions.</dd> 
<dt><b>pick</b></dt> 
<dd>Choose a window by a mouse button click.</dd> 
<dt><b>x11time</b></dt> 
<dd>Show the current X11 server time in milliseconds.</dd> 
<dt><b>sync</b></dt> 
<dd>Synchronize with the IceWM window manager. That is, wait for icewm to process all previous actions.</dd> 
<dt><b>symbols</b></dt> 
<dd>List all named symbols.</dd>
</dl> <h3>CONDITIONALS</h3>
<p>Icesh supports &quot;if-then-else&quot; expressions. The full syntax is:</p>

<pre>    if selection
    then
        actions
    elif selection
    then
        actions
    else
        actions
    end
</pre>
<p>Where &quot;selection&quot; is a sequence of selection and filtering options, which evaluates to <b>true</b> when it is non-empty. That is, if one or more windows fulfilled the condition. If it is empty, then its &quot;actions&quot; clause is ignored and the subsequent &quot;elif&quot; or &quot;else&quot; clause is tried or taken. Each clause is optional.</p>
<p>Whenever a selection condition evaluates to <b>false</b>, the window selection that existed before the &quot;if&quot; clause is immediately restored. This also happens after an &quot;end&quot; clause.</p> <h3>EXPRESSIONS</h3>
<p>Some of the window actions require one or two <i>EXPRESSION</i> arguments.</p>
<dl> 
<dt><b>EXPRESSION</b> ::= <i>SYMBOL</i> | <i>EXPRESSION</i> { &quot;+&quot; | &quot;|&quot; | &quot;-&quot; } <i>SYMBOL</i></dt> 

</dl>
<p>This says that an expression is either a <i>SYMBOL</i> or an expression which is combined with an operator to a <i>SYMBOL</i>. In other words, an expression is a sequence of symbols, which are combined using operators, where an operator may be a plus, a vertical bar or a minus.</p>
<p>Each <i>SYMBOL</i> may be either a number or a named symbol from one of the following applicable domains, depending upon the context in which it is used:</p>
<dl> 
<dt><i>Window layer</i></dt> 
<dd>Named symbols of the domain <i>Window layer</i> (numeric range: 0-15):  <pre>    Desktop                (0)
    Below                  (2)
    Normal                 (4)
    OnTop                  (6)
    Dock                   (8)
    AboveDock             (10)
    Menu                  (12)
    Fullscreen            (14)
    AboveAll              (15)
    </pre> <p>These symbols are used with the <i>LAYER</i> argument to the &quot;setLayer&quot; action.</p> </dd> 
<dt><i>IceWM tray option</i></dt> 
<dd>Named symbols of the domain <i>IceWM tray option</i> (numeric range: 0-2):  <pre>    Ignore                 (0)
    Minimized              (1)
    Exclusive              (2)
    </pre> <p>These symbols are used with the <i>TRAYOPTION</i> argument to the &quot;setTrayOption&quot; action.</p> </dd> 
<dt><i>Gravity symbols</i></dt> 
<dd>Named symbols for window and bit gravity (numeric range: 0-10):  <pre>    ForgetGravity         (0)
    NorthWestGravity      (1)
    NorthGravity          (2)
    NorthEastGravity      (3)
    WestGravity           (4)
    CenterGravity         (5)
    EastGravity           (6)
    SouthWestGravity      (7)
    SouthGravity          (8)
    SouthEastGravity      (9)
    StaticGravity         (10)
    </pre> </dd> 
<dt><i>Motif functions</i></dt> 
<dd> <pre>    All                  (1)
    Resize               (2)
    Move                 (4)
    Minimize             (8)
    Maximize             (16)
    Close                (32)
    </pre> </dd> 
<dt><i>Motif decorations</i></dt> 
<dd> <pre>    All                  (1)
    Border               (2)
    Resize               (4)
    Title                (8)
    Menu                 (16)
    Minimize             (32)
    Maximize             (64)
    </pre> </dd> 
<dt><i>EWMH window state symbols</i></dt> 
<dd>Named symbols of the domain <i>EWMH state</i> (numeric range: 0-8191):  <pre>    ABOVE                 (1)
    BELOW                 (2)
    DEMANDS_ATTENTION     (4)
    FOCUSED               (8)
    FULLSCREEN            (16)
    HIDDEN                (32)
    MAXIMIZED_HORZ        (64)
    MAXIMIZED_VERT        (128)
    MODAL                 (256)
    SHADED                (512)
    SKIP_PAGER            (1024)
    SKIP_TASKBAR          (2048)
    STICKY                (4096)
    </pre> </dd>
</dl> <h3>EXAMPLES</h3>
<p>List all workspace names:</p>

<pre>    icesh listWorkspaces
</pre>
<p>Example output:</p>

<pre>    workspace #0: `main'
    workspace #1: `web'
    workspace #2: `doc'
    workspace #3: `dev'
</pre>
<p>Close terminal work and activate terminal fun.</p>

<pre>    icesh -c work.XTerm close -a -c fun.XTerm activate
</pre>
<p>Print opacity for all xterms.</p>

<pre>    icesh -c XTerm opacity
</pre>
<p>Change opacity for all xterms.</p>

<pre>    icesh -c XTerm opacity 84
</pre>
<p>Move all windows on workspace &quot;Top&quot; to the current workspace.</p>

<pre>    icesh -W &quot;Top&quot; setWorkspace &quot;this&quot;
</pre>
<p>Restore all hidden clients, minimize all clients on the current workspace and activate Firefox.</p>

<pre>    icesh -N HIDDEN restore -a -W &quot;this&quot; minimize -a -c Firefox activate
</pre>
<p>Resize the focused window to occupy the right half of the desktop area.</p>

<pre>    icesh -f sizeto 49% 100% top right raise
</pre>
<p>Toggle the frame border of the focused window.</p>

<pre>    if icesh -f motif | grep -q 'decor:$'; then \
        icesh -f motif decor All; else icesh -f motif decor &quot;&quot;; fi
</pre>
<p>Here is a different solution using conditionals.</p>

<pre>    icesh -f if -P _NET_FRAME_EXTENTS=0 then bordered else borderless
</pre>
<p>Here is a conditional to either toggle the visibility of a roxterm that has a WM_WINDOW_ROLE value of &quot;special&quot; or start it with <b>runonce</b>.</p>

<pre>    icesh if -c roxterm.Roxterm -R special then \
        if -v then hide \
        elif -u then setWorkspace this activate end \
        else runonce roxterm --role=special
</pre>
<p>Collect all urxvt terminals from the fourth workspace in a single frame on the current workspace.</p>

<pre>    icesh -W 3 -c urxvt tabto myfunnyname
</pre>
<p>Use the loop construct conditionally to wait for a certain window to appear.</p>

<pre>    icesh -t if -n Tooltip then list else delay 0.05 loop end
</pre> <h3>ENVIRONMENT</h3>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>The default display.</dd>
</dl> <h3>EXIT STATUS</h3>
<dl> 
<dt><b>0</b></dt> 
<dd>The last action completed successfully.</dd> 
<dt><b>1</b></dt> 
<dd>The last action completed unsuccessfully, or no window met the condition.</dd> 
<dt><b>2</b></dt> 
<dd>A conditional has invalid syntax.</dd> 
<dt><b>3</b></dt> 
<dd>The display could not be opened.</dd> 
<dt><b>4</b></dt> 
<dd>The X server reports an error while processing a request.</dd>
</dl> <h3>COMPLIANCE</h3>
<p><b>icesh</b> is largely compliant with the EWMH and ICCCM specifications. Some commands, like manager actions, are specific to IceWM.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b><a href="/docs/linux/man/1-wmctrl/">wmctrl</a></b>(1), <b><a href="/docs/linux/man/1-xdotool/">xdotool</a></b>(1), <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1), <b><a href="/docs/linux/man/3-xparsegeometry/">XParseGeometry</a></b>(3).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
