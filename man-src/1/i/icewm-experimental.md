---
title: "icewm-experimental(1)"
name: "icewm-experimental"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icewm-experimental/"
description: "icewm-experimental – icewm [OPTIONS]"
---

<h3>NAME</h3>
<pre> icewm - lightweight X11 window manager
</pre> <h3>SYNOPSIS</h3>
<p><b>icewm</b> [<i>OPTIONS</i>]</p> <h3>DESCRIPTION</h3>
<p><b>icewm</b> is a small and fast window manager for the X11 window system. It is best started by <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1), which also starts <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1).</p>
<p><b>icewm</b> is called <i>re-parenting</i>, because it draws frames around application windows. Drag this frame with the mouse, to move or resize a window.</p>
<p>Because windows may overlap, <b>icewm</b> is also a stacking window manager. Many windows may exist, some hidden behind others.</p>
<p><b>icewm</b> supports a configurable number of virtual desktops. These are called workspaces. Related windows are grouped on a dedicated workspace. By switching between workspaces, the user can attend to different tasks, while keeping oversight. This is supported by a task bar and a pager.</p>
<p>The installation comes with several themes. Choose a theme via a menu. Install extra themes automatically with the <b>--install</b> option.</p>
<p><b>icewm</b> is compliant with the ICCCM and EWMH window manager specifications.</p> <h3>PROGRAMS</h3>
<p>The <b>icewm</b> package includes several programs:</p>
<dl> 
<dt><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1)</dt> 
<dd>The actual window manager. It positions application windows on screen and decorates them with borders. It gives input focus to the current active application. <b>icewm</b> supports different focus modes, which are explained below. It draws a small task bar at the bottom of the screen, that gives easy access to programs, to virtual desktops, to active applications, and to a small set of monitoring applets.</dd> 
<dt><b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1)</dt> 
<dd>The background setting application. It can assign plain background color or images in different formats to the X background. Each workspace can have its own background. It supports semitransparency. Semitransparent background image and colour can be configured. When the background image has changed then <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1) can be notified to update the background. Multi-head monitor setups are fully supported. See the <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1).</dd> 
<dt><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1)</dt> 
<dd><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) is the preferred program to start the IceWM system. It first loads additional environment variables from the optional <i>env</i> file. Then it starts <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1) and <b>icewm</b>. It also runs the <i>startup</i> script and implements basic session management. On termination the <i>shutdown</i> script will be run first, then <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) will terminate <b>icewm</b> and <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1). <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) will also start the optional <b><a href="/docs/linux/man/1-icesound/">icesound</a></b>(1) if you give it the <b>--sound</b> option. See <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1).</dd> 
<dt><b><a href="/docs/linux/man/1-icesh/">icesh</a></b>(1)</dt> 
<dd>A powerful tool to control window properties and to interact with the window manager. It is typically used in shell scripts. See <b><a href="/docs/linux/man/1-icesh/">icesh</a></b>(1).</dd> 
<dt><b><a href="/docs/linux/man/1-icehelp/">icehelp</a></b>(1)</dt> 
<dd>A small document browser that is used by <b>icewm</b> to display the 'IceWM manual' and some man pages.</dd> 
<dt><b><a href="/docs/linux/man/1-icewmhint/">icewmhint</a></b>(1)</dt> 
<dd>A utility for passing IceWM-specific window options to <b>icewm</b>. The options are used to configure the first application that is started subsequently. See <b><a href="/docs/linux/man/1-icewmhint/">icewmhint</a></b>(1).</dd> 
<dt><b><a href="/docs/linux/man/1-icesound/">icesound</a></b>(1)</dt> 
<dd>Plays audio files on GUI events that are raised by <b>icewm</b>. It supports ALSA, AO and OSS. See the <b><a href="/docs/linux/man/1-icesound/">icesound</a></b>(1) man page.</dd> 
<dt><b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1)</dt> 
<dd>Generate an <b>icewm</b> menu with executable desktop applications according to XDG specifications. See the <b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1) man page.</dd> 
<dt><b><a href="/docs/linux/man/1-icewm-set-gnomewm/">icewm-set-gnomewm</a></b>(1)</dt> 
<dd>Configures GNOME to start IceWM instead of its own WM.</dd>
</dl> <h3>OPTIONS</h3> <h3>COMMON OPTIONS</h3>
<p>Each of the IceWM executables supports the following options:</p>
<dl> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Use <i>FILE</i> as the source of configuration options. By default <b>icewm</b> looks for a file named <i>preferences</i>. This is a readable text file that can be modified with the help of a text editor.</dd> 
<dt><b>-t</b>, <b>--theme</b>=<i>NAME</i></dt> 
<dd>Use <i>NAME</i> as the name of the <b>icewm</b> theme to use. A theme defines the look and feel of <b>icewm</b>, like colors, fonts and buttons.</dd> 
<dt><b>-d</b>, <b>--display</b>=<i>DISPLAY</i></dt> 
<dd>Connect to the X11 server on <i>DISPLAY</i>. By default the environment variable &quot;DISPLAY&quot; is used.</dd> 
<dt><b>-o</b>, <b>--output=FILE</b></dt> 
<dd>Redirect all output to <i>FILE</i>. A leading tilde or environment variable is expanded.</dd> 
<dt><b>--sync</b></dt> 
<dd>This option specifies to use a slower synchronous communication mode with the X11 server. This is irrelevant for normal use.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives a complete list of all the available command-line options with some very brief explanation.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Shows the software release version for this program.</dd>
</dl> <h3>ICEWM OPTIONS</h3>
<p>The <b>icewm</b> program supports some additional options:</p>
<dl> 
<dt><b>-a</b>, <b>--alpha</b></dt> 
<dd>Use a 32-bit visual for translucency. This can also be set in the preferences file as &quot;Alpha=1&quot;.</dd> 
<dt><b>--replace</b></dt> 
<dd>Instructs <b>icewm</b> to replace an existing window manager. Provided that the window manager being replaced is ICCCM 2.0 compliant, once it notices that it is to be replaced it will cease operations and typically stop execution. This allows <b>icewm</b> to establish itself as the only active window manager.</dd> 
<dt><b>-r</b>, <b>--restart</b></dt> 
<dd>Tell <b>icewm</b> to restart itself. This reloads the configuration from file. If no window manager is active, then it starts one.</dd> 
<dt><b>-s</b>, <b>--splash</b>=<i>IMAGE</i></dt> 
<dd>Briefly show <i>IMAGE</i> on startup in the center of the screen. This can also be set in the preferences file as Splash=&quot;image.jpg&quot;.</dd> 
<dt><b>--configured</b></dt> 
<dd>Shows a list of configuration options that were enabled when <b>icewm</b> was compiled from source code. This can be helpful if one suspects some functionality may be missing.</dd> 
<dt><b>--directories</b></dt> 
<dd>Gives a list of directories where <b>icewm</b> will look for configuration data. This list is printed in the actual order in which <b>icewm</b> uses it to search for configuration files.</dd> 
<dt><b>-l</b>, <b>--list-themes</b></dt> 
<dd><b>icewm</b> will search all the configuration directories for theme files and print a list of all found themes.</dd> 
<dt><b>-i</b>, <b>--install</b>=<i>THEME</i></dt> 
<dd>Install <i>THEME</i> from icewm-extra and exit. When <i>THEME</i> is <i>list</i>, print a listing of available themes to install. This option requires the presence of the <i>lzip</i>, <i>tar</i> and <i>wget</i> or <i>curl</i> commands.</dd> 
<dt><b>-p</b>, <b>--postpreferences</b></dt> 
<dd>This gives a long list of all the internal <b>icewm</b> options with their actual values after <b>icewm</b> has processed all of the configuration and theme files. In some advanced scenarios this can be helpful to inspect which configuration was chosen or whether option formatting was correct.</dd> 
<dt><b>--rewrite-preferences</b></dt> 
<dd>Overwrite an existing preferences file with an icewm default preferences, but preserve all modifications insofar they deviate from the defaults.</dd> 
<dt><b>--extensions</b></dt> 
<dd>Give a list of the current X extensions, their versions and status.</dd> 
<dt><b>--trace</b>=<i>conf</i>,<i>font</i>,<i>icon</i>,<i>prog</i>,<i>systray</i></dt> 
<dd>Enable tracing of the paths that are used to load configuration, fonts, icons, executed programs, and/or system tray applets.</dd>
</dl> <h3>USAGE</h3> <h3>TASKBAR</h3>
<p>On startup <b>icewm</b> launches the task bar at the bottom of the screen. The task bar consists from left to right of the following components:</p>
<p>The <i>Menu</i> button in the lower left corner gives access to the <b>icewm</b> root menu. This menu has sub-menus to start applications, to control <b>icewm</b> settings, and the <b>icewm</b> <i>Logout</i> menu.</p>
<p>The <i>Show Desktop</i> button unmaps all application windows to fully uncover the desktop.</p>
<p>The <i>Window List Menu</i> button gives access to a menu with a list of active windows for the current workspace and a list of workspaces with sub-menus for their active application windows.</p>
<p>The <i>Toolbar</i> is a list of icons for applications that are defined in the toolbar configuration file.</p>
<p>The <i>Workspace Pane</i> shows one button for each workspace. The current workspace is indicated by a pressed button. Clicking another workspace switches to that workspace. Press left mouse, then the Shift key, then release the left mouse, takes the current window to that workspace. Press left, then Alt, then release left, moves only the focused window to other workspace, without changing the current workspace.</p>
<p>The workspaces are defined in the <i>preferences</i> file. To change a name for only this session, double-click, edit the name and hit Enter. When &quot;PagerShowPreview&quot; is turned on, a small graphical window summary for each workspace is shown. They support drag-and-drop: dragging a Firefox tab to a workspace button changes the current workspace. Then releasing it moves that tab to a new window in that workspace.</p>
<p>The <i>Task Pane</i> consists of a list of wide buttons for each application that is running on the current workspace, or all workspaces if &quot;TaskBarShowAllWindows=1&quot;. Each task button shows the application icon and the application title. The active application is indicated by a pressed button. This is the application that has input focus. Clicking another button activates that application: it is brought to the foreground and receives input focus. Clicking the button of an active application minimizes it. To minimize an inactive application, click its button while &quot;Ctrl&quot; is down.</p>
<p>The window buttons can be dragged with the left mouse button to rearrange their order. A window can be closed with &quot;Alt&quot; + middle button, lowered with &quot;Ctrl&quot; + middle button, or brought to the current workspace with &quot;Shift&quot; + middle button when &quot;TaskBarShowAllWindows=1&quot;.</p>
<p>If there are not many application buttons then a stretch of plain task bar is visible. Clicking on it with the right mouse button gives the task bar menu. Even with a full task pane, this menu can be usually accessed by right-clicking the bottom right corner of the taskbar.</p>
<p>The <i>Tray Applet</i> shows system tray objects.</p>
<p>The <i>APM Applet</i> shows battery power status.</p>
<p>The <i>Net Applet</i> shows network activity. Network devices to monitor are given by the &quot;NetworkStatusDevice&quot; option.</p>
<p>The <i>Memory Applet</i> monitors memory usage.</p>
<p>The <i>CPU Applet</i> monitors processor utilization.</p>
<p>The <i>Mailbox Applet</i> monitors mailbox status changes. See the section MAILBOX MONITORING below.</p>
<p>The <i>Clock Applet</i> shows the current time and date. It is configured by the &quot;TimeFormat&quot; option.</p>
<p>The <i>Task Bar Collapse</i> button collapses the task bar and hides it.</p>
<p>Not all <b>icewm</b> applets may show up on the task bar. They must have been enabled during configuration of the <b>icewm</b> software. Their appearance is also controlled by options in the <i>preferences</i> file.</p> <h3>INPUT FOCUS</h3>
<p>Of all visible windows only one can be the active window. This is the window that has input focus. It is the primary receiver of keyboard and mouse events and hence one can interact with the application that created that window. A primary task of a window manager is to allow the user to switch input focus between different windows. The primary means to do this is the mouse pointer. By moving the mouse pointer over the screen to another window, and perhaps also by clicking on a window, input focus can be directed.</p>
<p>The &quot;FocusMode&quot; option controls the way <b>icewm</b> gives input focus to applications. It is initialized by the <i>focus_mode</i> configuration file. The focus mode is set via the <i>Focus</i> menu. <b>icewm</b> supports six focus models:</p>
<dl> 
<dt><b>1. Click-to-focus</b></dt> 
<dd>The default focus mode. In this mode changing input focus requires to click a window with the left mouse button. The window is raised if needed. When an application requests focus its task pane button flashes. This gives the option to honor this request or to ignore it. When a new application window appears it automatically receives focus. Also when a hidden application raises to the front it receives focus.</dd> 
<dt><b>2. Sloppy-mouse-focus</b></dt> 
<dd>Sets input focus merely by moving the mouse pointer over a window. It is called sloppy, because if the mouse then leaves the window and moves to the desktop background the input focus remains with the last active window. When a window receives focus it is raised. When an application requests focus its task pane button flashes. A new application or an application that raises to the front automatically receives focus.</dd> 
<dt><b>3. Explicit-focus</b></dt> 
<dd>Focus is even more user-controlled than <b>Click-to-focus</b>. When a window receives focus it is not raised by default, unless the frame border is clicked. No flashing occurs when an application requests focus. When a new application window appears it does not receive focus. Only by explicit clicking on a window is focus directed.</dd> 
<dt><b>4. Strict-mouse-focus</b></dt> 
<dd>Like <b>Sloppy</b> but focus remains with the last window. New applications don't receive focus and are mapped behind other windows. When an application raises to the front it still does not get focus.</dd> 
<dt><b>5. Quiet-sloppy-focus</b></dt> 
<dd>Like <b>Sloppy</b> but no disturbing flashing occurs on the task bar when an application requests focus.</dd> 
<dt><b>6. Custom-mode</b></dt> 
<dd>A focus mode that is defined by the following ten options: &quot;ClickToFocus&quot;, &quot;FocusOnAppRaise&quot;, &quot;RequestFocusOnAppRaise&quot;, &quot;RaiseOnFocus&quot;, &quot;RaiseOnClickClient&quot;, &quot;FocusChangesWorkspace&quot;, &quot;FocusOnMap&quot;, &quot;FocusOnMapTransient&quot;, &quot;FocusOnMapTransientActive&quot;, &quot;MapInactiveOnTop&quot;. <p>All non-Custom focus modes override these ten options.</p> </dd>
</dl>
<p>Apart from the mouse, <b>icewm</b> supports changing input focus in two ways by keyboard. By pressing &quot;Alt+Esc&quot; or &quot;Alt+Shift+Esc&quot;, input focus is immediately changed to the next or previous window, which will be raised to make it fully visible. The other method involves the quick switch.</p> <h3>QUICK SWITCH</h3>
<p>The <b>QuickSwitch</b> is a means to quickly and interactively change the input focus to another window. It is activated by pressing the &quot;Alt+Tab&quot; or &quot;Alt+Shift+Tab&quot; key combination. A window pops up in the centre of the screen with a list of windows to choose from. A narrow band indicates a selection: the candidate window that will be activated to receive input focus when the Alt key is released.</p>
<p>The selection can be changed by repeatedly pressing the Tab key, while keeping the Alt key down. If a Shift key is also down, the direction of traversal is reversed. Or use the scroll wheel of the mouse. Or use one of the digit keys to select the corresponding window from the list. By pressing the first letter of the application class name, the next such application is selected. All navigation keys are also supported.</p>
<p>To make a selected window the active window, just release the Alt key, or hit the Return key, or click on it. To cancel the QuickSwitch, press Escape or click outside of the QuickSwitch window.</p>
<p>A selected window can be closed by Delete, &quot;Alt+F4&quot;, or the middle mouse button. The right mouse button opens the system menu for the selected window. While the QuickSwitch window is up, one can still change workspace with the usual workspace hotkeys.</p>
<p>The QuickSwitch has three distinct modes: vertical, horizontal and preview. The window list can include all windows or be limited to the current workspace. There is an option to raise the selected candidate. See the many preferences available for the QuickSwitch.</p>
<p>The preview mode shows a small preview window for every application window that has been shown earlier by icewm. When the preview quick switch is active, this preview is continuously updated. This mode works best with a desktop background manager that updates the &quot;_XROOTPMAP_ID&quot; property on the root window, such as <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1), <b><a href="/docs/linux/man/1-nitrogen/">nitrogen</a></b>(1), <b>hsetroot</b>(1) or <b><a href="/docs/linux/man/1-feh/">feh</a></b>(1).</p> <h3>WINDOW PLACEMENT</h3>
<p>A second important task of a window manager is to place new windows on the screen. By default <b>icewm</b> chooses a placement with minimal overlap, but this is determined by the &quot;SmartPlacement&quot; option in the <i>preferences</i> file. If &quot;SmartPlacement&quot; is turned off then windows are placed in sequence from left to right and top to bottom. One can also turn on &quot;ManualPlacement&quot;. Then new windows appear initially in the top left corner and the mouse cursor changes into a fist. By moving the fist cursor to a suitable location and clicking the new window will appear at the mouse click location.</p> <h3>WINDOW LAYERS</h3>
<p>Windows can overlap. Which window appears on top is determined by three features. Newer windows appear over older windows. By clicking on a window it is raised to the top. But both are overruled by the window layer. Windows can be placed in different layers via the <i>Layers</i> menu. Click with the right mouse button on the window frame and select <i>Layer</i>. From there choose one of seven window layers. These are ordered from higher to lower. Windows in higher layers appear over windows in lower layers.</p>
<p>There are 16 layers in total, but most are seldom or never used. They are numbered from zero for the lowest layer to fifteen for the topmost. Their names with their layer number are: Desktop (0), Below (2), Normal (4), OnTop (6), Dock (8), AboveDock (10), Menu (12), Fullscreen (14) and AboveAll (15). By default every window appears in the <i>Normal</i> layer. Then <i>Below</i> and <i>OnTop</i> are used frequently to position windows below or above most others. Icewm menus appear in the <i>Menu</i> layer and the <i>Fullscreen</i> layer is reserved for windows in the fullscreen mode. The default layer for each application can be set with a <i>winoption</i>.</p>
<p>Windows placed in the <i>Dock</i> layer can be set to be always visible by setting the &quot;LimitByDockLayer&quot; preference to 1. Then other windows are preferably not placed over such windows, unless they have explicit positioning information to do so. Maximized windows also don't overlap with these <i>DockLayer</i> windows. The <i>DoNotCover</i> winoption is similar.</p> <h3>DOCKED APPLICATIONS</h3>
<p>Icewm has native support for Window Maker dockapps. It has a Dock container called <b>DockApps</b>, which appears automatically when dockapps are started. The position and layer of this container are controlled by the &quot;DockApps&quot; preference. It is a space separated list of keywords. The keywords &quot;right, left, center, down, high&quot; control the position, while &quot;above, dock, ontop, normal, below, desktop&quot; set the layer. When <b>DockApps</b> is set to the empty string, support for dockapps is disabled. The dockapps in the container can be controlled using the mouse when the <b>Ctrl</b> key is pressed down. Drag with the left mouse button, close with the middle mouse button, select a menu with the right mouse button and rotate with the scroll wheel.</p>
<p>If maximizing a window should not overlap the <i>DockApps</i> container, put it in the <i>dock</i> layer and set the preference <b>LimitByDockLayer=1</b>.</p> <h3>TABBED WINDOWS</h3>
<p>A window frame may contain multiple client windows. Only one client can be visible, while the others are hidden. This is called tabbing. This can be helpful to reduce the number of visible windows. To create a tab, drag the title bar with the middle mouse button, while holding down a shift key, onto the title bar of another frame. The two title bars will start to flash to indicate that they can merge. Release the mouse button to merge the client of the upper window to the lower frame. Now the lower frame will have multiple clients, called tabs. The title bar will show a vertical bar with triple dots to indicate this. To change the current tab either:</p>
<ul> <li>Click on the triple dots next to the vertical bar.</li> <li>Use &quot;KeyWinNext=Alt+F6&quot; to select the next tab.</li> <li>Use &quot;KeyWinPrev=Alt+Shift+F6&quot; for the previous tab.</li> <li>Use the QuickSwitch.</li> <li>Use the window list window.</li> <li>Use a submenu in the window menu.</li>
</ul>
<p>To change the mouse binding for creating tabs, modify <b>MouseWinTabbing</b>=&quot;Shift+Pointer_Button2&quot;. Another useful setting is <b>MouseWinTabbing</b>=&quot;Pointer_Button1&quot;.</p>
<p>&quot;Alt+F4&quot; closes all tabs. To close just the active tab add to &quot;keys&quot;:</p>

<pre>    key &quot;Ctrl+Shift+F4&quot;     icesh -f close
</pre>
<p>To move the active tab to its own window frame by key, add to &quot;keys&quot;:</p>

<pre>    key &quot;Alt+u&quot;             icesh -f untab
</pre>
<p>To open all chrome windows in the same frame add this to &quot;winoptions&quot;:</p>

<pre>    google-chrome.frame:    chrome
</pre> <h3>WORKSPACES</h3>
<p><b>icewm</b> supports multiple virtual desktops called workspaces. A workspace is like a screen where a subset of all application windows are mapped. Thanks to multiple workspaces we can more easily manage a large number of applications. The number of workspaces and their names are configurable in the <i>preferences</i> file through the &quot;WorkspaceNames&quot; option. By default four workspaces are created with the names 1, 2, 3 and 4 thus:</p>

<pre> WorkspaceNames=&quot; 1 &quot;, &quot; 2 &quot;, &quot; 3 &quot;, &quot; 4 &quot;
</pre>
<p>This syntax is typical for <b>icewm</b> options that receive multiple values. It is a list of comma-separated values each of which can be quoted.</p>
<p>The workspaces are visible on the toolbar. One can switch to a different workspace by pressing the workspace button in the toolbar, but after becoming familiar with the 'keyboard shortcuts' below one will want to use a hotkey to choose a workspace. If the &quot;EdgeSwitch&quot; options is enabled in the <i>preferences</i> file (with sub-options &quot;HorizontalEdgeSwitch&quot; and &quot;VerticalEdgeSwitch&quot;) then one can move to the next or previous workspace by moving the mouse to the edge of the screen. The &quot;ContinuousEdgeSwitch&quot; option enables continuous movement to subsequent workspaces. The &quot;EdgeSwitchDelay&quot; option says how long to wait before a change of workspace occurs.</p>
<p>To move an application window to a different workspace one can use a keyboard shortcut. Another option is to select the <i>Move To</i> submenu in the window menu of the window frame.</p> <h3>DRAG AND DROP</h3>
<p>The task bar supports drag and drop operations. When a drag is in progress, the destination window can be activated by hovering the drag icon over the task button for that window. Alternatively, the current workspace can be changed by hovering the drag icon over the desired workspace button. When edge switching is enabled, the current workspace can also be changed by bringing the drag icon to the screen edge.</p> <h3>ADDRESS BAR</h3>
<p>The task bar contains a command-line prompt called the address bar, if <b>EnableAddressBar</b>=1. It is always shown when <b>ShowAddressBar</b>=1, otherwise it is activated by <b>KeySysAddressBar</b>=&quot;Alt+Ctrl+space&quot;. In it a shell command can be typed. On <i>Enter</i> it is executed by the <b>AddressBarCommand</b>=&quot;/bin/sh&quot;. On <i>Control+Enter</i> this command is executed in a new terminal as given by <b>TerminalCommand</b>. <i>Escape</i> cancels editing the address bar command.</p>
<p>Commands are executed relative to the working directory of icewm. This is shown by &quot;pwd&quot;. Change it with &quot;cd&quot;. Without argument &quot;cd&quot; defaults to the home directory. With one argument it is changed. This argument is expanded when it starts with a dollar or tilde. When it is equal to &quot;-&quot;, it reverts to the previous directory.</p>
<p>The address bar has a history that is navigable by <i>Up</i> and <i>Down</i>. This history is saved in a file <i>ahistory</i> in your icewm directory and restored when icewm starts.</p>
<p>Completion is supported using <i>Tab</i> or <i>Ctrl+I</i>. The leading command is completed from directories in your PATH, while file arguments are expanded from the location in the file system. In addition usernames and environment variables can also be expanded. For example, &quot;echo $TMP&quot; and <i>Tab</i> may expand to &quot;echo $TMPDIR&quot; and &quot;echo ~ro&quot; and <i>Tab</i> may expand to &quot;echo ~root&quot;.</p>
<p>The address bar implements cut/copy/paste and these editing operations:</p>
<dl> 
<dt>Ctrl+a: select all</dt> 
 
<dt>Ctrl+backslash: deselect all</dt> 
 
<dt>Ctrl+u: delete selected or to line start</dt> 
 
<dt>Ctrl+v: paste selected</dt> 
 
<dt>Ctrl+w: delete selected or previous word</dt> 
 
<dt>Ctrl+x: cut selection</dt> 
 
<dt>Ctrl+c: copy selection</dt> 
 
<dt>Ctrl+i: completion</dt> 
 
<dt>Ctrl+Left: back a word</dt> 
 
<dt>Ctrl+Right: forward a word</dt> 
 
<dt>Ctrl+Shift+Backspace: delete to beginning</dt> 
 
<dt>Ctrl+Shift+Delete: delete to end</dt> 
 
<dt>Ctrl+Delete: delete word</dt> 
 
<dt>Ctrl+Backspace: delete previous word</dt> 
 
<dt>Shift+Delete: cut selection</dt> 
 
<dt>Shift+Insert: paste selected</dt> 
 
<dt>Tab: completion</dt> 
 
<dt>Left: move cursor left</dt> 
 
<dt>Right: move cursor right</dt> 
 
<dt>Home: move cursor to line start</dt> 
 
<dt>End: move cursor to line end</dt> 
 
<dt>Delete: delete next character</dt> 
 
<dt>Backspace: delete previous character</dt> 

</dl> <h3>WINDOW LIST</h3>
<p>The window list window shows a list of all workspaces. For each workspace it shows the window titles of the windows that are mapped on it. The bottom entry reads &quot;All Workspaces&quot;. It holds the sticky windows. These windows are mapped in all workspaces.</p>
<p>The window list window is normally hidden. Choose one of the following four methods to make it visible:</p>
<ul> <li>Select the bottom window list menu entry.</li> <li>Press the &quot;KeySysWindowList=Ctrl+Alt+Esc&quot; key.</li> <li>Press the right Windows key if &quot;Win95Keys=1&quot;</li> <li>Press the &quot;DesktopWinListButton=2&quot; mouse button in the root window.</li> <li>Press the middle mouse button in a workspace button on the task bar.</li>
</ul>
<p>A single-click on a window entry selects it. A group of windows can be selected by &quot;Shift+Pointer_Button1&quot; or by dragging with the left mouse button. Use &quot;Ctrl+Pointer_Button1&quot; to individually select windows in a multi-selection. A right mouse click over a selection will popup the system menu for this selection. To close the selected windows, press &quot;Delete&quot;. Press &quot;Shift+Delete&quot; to forcefully kill them. Right mouse click below the sticky windows for a menu with window arranging actions.</p>
<p>Double-click on a workspace to switch to it. Double-click on a window to activate it. Or navigate by arrow keys and press Enter. The space bar toggles a selection of a window. &quot;Ctrl+a&quot; and &quot;Ctrl+/&quot; will select the entire list of windows. &quot;Ctrl+\\&quot; deselects everything. Press the first letter of a window title to navigate to it and select it. If titles of multiple windows start with the same letter then repeatedly pressing the first letter cycles over those windows. &quot;Home&quot; selects the first entry and &quot;End&quot; the last. &quot;PageUp&quot; and &quot;PageDown&quot; move up or down by ten entries. Combine this with the &quot;Shift&quot; key to extend a selection over the range of motion.</p> <h3>SYSTEM DIALOG</h3>
<p>The system dialog offers quick access to a set of general controls. It can lock the screen, suspend the system, logout or cancel a pending logout, reboot the system, shutdown the system, show the window list, restart icewm, show the about dialog, reload the winoptions file or the keys file. It is activated by <b>KeySysDialog</b>=&quot;Ctrl+Alt+Del&quot;. To cancel it, hit the Escape key.</p> <h3>MAILBOX MONITORING</h3>
<p>The task bar can show one or more icons to reflect the status of a mailbox. The mailbox can be a local file or a remote POP or IMAP account. For this a couple of options must be set. First, <i>TaskBarShowMailboxStatus</i> must be enabled, which it is by default. Then the location of the mailbox must be set. Icewm first looks for <i>MailBoxPath</i> in preferences. If this is unset, it looks at the environment variables &quot;MAILPATH&quot; and &quot;MAIL&quot;. <i>MailBoxPath</i> may contain a space-separated list of mailboxes, while &quot;MAILPATH&quot; may contain a colon-separated list of mailboxes. If a mailbox starts with a slash &quot;/&quot;, then it is a local file, otherwise a URL. These are six examples of possible mailboxes:</p>

<pre>    file:///var/spool/mail/captnmark
    file:///home/captnmark/Maildir/
    pop3://markus:%2f%40%3a@maol.ch/
    pop3s://markus:password@pop.gmail.com/
    imap://mathias@localhost/INBOX.Maillisten.icewm-user
    imaps://mathias:password@imap.gmail.com/INBOX
</pre>
<p>The POP3S and IMAPS schemes use &quot;openssl&quot; for TLS/SSL encryption. Note that for IceWM to access Gmail you must first configure your Gmail account to enable POP3 or IMAP access. Make sure you have secure file permissions on your IceWM preferences file and the directory that contains it.</p>
<p>Reserved characters in the password, like <i>slash</i>, <i>at</i> and <i>colon</i> can be specified using escape sequences with a hexadecimal encoding like %2f for the slash or %40 for the at sign. For example, to hex-encode &quot;!p@a%s&amp;s~&quot; use this Perl snippet:</p>

<pre>    perl -e 'foreach(split(&quot;&quot;, $ARGV[0])) { printf &quot;%%%02x&quot;, ord($_); };
    print &quot;\n&quot;;' '!p@a%s&amp;s~'
</pre>
<p>Which will print:</p>

<pre>    %21%40%23%24%25%5e%26%2a%7e
</pre>
<p>This is the hex-encoded password. However, it is unwise to store a password in your preferences. Consider a wallet extension for IceWM.</p>
<p>IceWM will check a mailbox periodically. The period in seconds can be set by the <i>MailCheckDelay</i> option, which is 30 seconds by default.</p>
<p>Whenever new mail arrives, the mailbox icon will be highlighted. The color will indicate if the mail has been read or not. Hovering the mouse over the mailbox icon will show a tooltip with more details. A command can be also be run on new mail. Set the <i>NewMailCommand</i> option. Its environment will have these variables set by IceWM:</p>
<dl> 
<dt>ICEWM_MAILBOX</dt> 
<dd>The mailbox index number of <i>MailBoxPath</i> starting from 1.</dd> 
<dt>ICEWM_COUNT</dt> 
<dd>The total number of messages in this mailbox.</dd> 
<dt>ICEWM_UNREAD</dt> 
<dd>The number of unread messages in this mailbox.</dd>
</dl> <h3>KEYBOARD LAYOUT SWITCHING</h3>
<p>To control keyboard layouts on the task bar, define in <i>preferences</i> the option <b>KeyboardLayouts</b> to a comma-separated list of your preferred keyboard layouts. For example:</p>

<pre>  KeyboardLayouts = &quot;de&quot;, &quot;fr&quot;, &quot;jp&quot;
</pre>
<p>A keyboard layout can simply be a name. Usually this is a two-letter country code. See the directory <i>/usr/share/X11/xkb/symbols</i> for a list of available keyboard layouts for your system. If it is enclosed in double quotes, it can also be a space-separated list of command-line arguments to an invocation of the &quot;setxkbmap&quot; program.</p>
<p>The first layout is the default. It will be installed when icewm starts. The task bar will show the current keyboard layout. If an icon can be found for the first two letters of the layout, then that icon will be shown. Otherwise the first two letters of the name of the layout will be shown.</p>
<p>Click on the current keyboard layout to cycle through all the available keyboard layouts, or use the <b>KeySysKeyboardNext</b> key. Click with the right mouse button to open a menu of all available keyboard layouts.</p>
<p>It is also possible to configure a default keyboard layout for each program individually in the <b><a href="/docs/linux/man/5-icewm-winoptions/">icewm-winoptions</a></b>(5) file. Whenever such a program receives input focus, icewm will install this configured keyboard layout automatically. The keyboard status on the task bar will be updated to reflect this.</p>
<p>Please note that for keyboard layout switching to work, the &quot;setxkbmap&quot; program must be installed. To see your current keyboard layout settings, do &quot;setxkbmap -query&quot;.</p> <h3>KEYBOARD SHORTCUTS</h3>
<p><b>icewm</b> supports a large number of hotkeys to activate some behaviour with a single key combination. These are all configurable in the <i>preferences</i> file. Here we give their preferences name, followed by their default value in double quotes, and a short descriptions of their effect.</p>
<p>Note that all use one or more key modifiers. Icewm supports the following modifiers: Alt, AltGr, Ctrl, Hyper, Meta, Shift, Super. Setting <b>ModSuperIsCtrlAlt=1</b> makes the Super modifier an alias for Ctrl+Alt.</p>
<dl> 
<dt><b>KeyWinRaise</b>=&quot;Alt+F1&quot;</dt> 
<dd>Raises the window that currently has input focus.</dd> 
<dt><b>KeyWinOccupyAll</b>=&quot;Alt+F2&quot;</dt> 
<dd>Makes the active window occupy all workspaces.</dd> 
<dt><b>KeyWinLower</b>=&quot;Alt+F3&quot;</dt> 
<dd>Lowers the window that currently has input focus.</dd> 
<dt><b>KeyWinClose</b>=&quot;Alt+F4&quot;</dt> 
<dd>Closes the active window.</dd> 
<dt><b>KeyWinRestore</b>=&quot;Alt+F5&quot;</dt> 
<dd>Restores the active window to its visible state.</dd> 
<dt><b>KeyWinNext</b>=&quot;Alt+F6&quot;</dt> 
<dd>Switches focus to the next window.</dd> 
<dt><b>KeyWinPrev</b>=&quot;Alt+Shift+F6&quot;</dt> 
<dd>Switches focus to the previous window.</dd> 
<dt><b>KeyWinMove</b>=&quot;Alt+F7&quot;</dt> 
<dd>Starts movement of the active window.</dd> 
<dt><b>KeyWinSize</b>=&quot;Alt+F8&quot;</dt> 
<dd>Starts resizing of the active window.</dd> 
<dt><b>KeyWinMinimize</b>=&quot;Alt+F9&quot;</dt> 
<dd>Iconifies the active window.</dd> 
<dt><b>KeyWinMaximize</b>=&quot;Alt+F10&quot;</dt> 
<dd>Maximizes the active window with borders.</dd> 
<dt><b>KeyWinMaximizeVert</b>=&quot;Alt+Shift+F10&quot;</dt> 
<dd>Maximizes the active window vertically.</dd> 
<dt><b>KeyWinMaximizeHoriz</b>=&quot;undefined&quot;</dt> 
<dd>Maximizes the active window horizontally.</dd> 
<dt><b>KeyWinFullscreen</b>=&quot;Alt+F11&quot;</dt> 
<dd>Maximizes the active window without borders.</dd> 
<dt><b>KeyWinRollup</b>=&quot;Alt+F12&quot;</dt> 
<dd>Rolls up the active window.</dd> 
<dt><b>KeyWinHide</b>=&quot;Alt+Shift+F12&quot;</dt> 
<dd>Hides the active window.</dd> 
<dt><b>KeyWinMenu</b>=&quot;Alt+space&quot;</dt> 
<dd>Posts the window menu.</dd> 
<dt><b>KeyWinArrangeNW</b>=&quot;Ctrl+Alt+KP_7&quot;</dt> 
<dd>Moves the active window to the top left corner of the screen.</dd> 
<dt><b>KeyWinArrangeN</b>=&quot;Ctrl+Alt+KP_8&quot;</dt> 
<dd>Moves the active window to the top middle of the screen.</dd> 
<dt><b>KeyWinArrangeNE</b>=&quot;Ctrl+Alt+KP_9&quot;</dt> 
<dd>Moves the active window to the top right of the screen.</dd> 
<dt><b>KeyWinArrangeE</b>=&quot;Ctrl+Alt+KP_6&quot;</dt> 
<dd>Moves the active window to the middle right of the screen.</dd> 
<dt><b>KeyWinArrangeSE</b>=&quot;Ctrl+Alt+KP_3&quot;</dt> 
<dd>Moves the active window to the bottom right of the screen.</dd> 
<dt><b>KeyWinArrangeS</b>=&quot;Ctrl+Alt+KP_2&quot;</dt> 
<dd>Moves the active window to the bottom middle of the screen.</dd> 
<dt><b>KeyWinArrangeSW</b>=&quot;Ctrl+Alt+KP_1&quot;</dt> 
<dd>Moves the active window to the bottom left of the screen.</dd> 
<dt><b>KeyWinArrangeW</b>=&quot;Ctrl+Alt+KP_4&quot;</dt> 
<dd>Moves the active window to the middle left of the screen.</dd> 
<dt><b>KeyWinArrangeC</b>=&quot;Ctrl+Alt+KP_5&quot;</dt> 
<dd>Moves the active window to the center of the screen.</dd> 
<dt><b>KeyWinTileLeft</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the left half of the screen.</dd> 
<dt><b>KeyWinTileRight</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the right half of the screen.</dd> 
<dt><b>KeyWinTileTop</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the top half of the screen.</dd> 
<dt><b>KeyWinTileBottom</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the bottom half of the screen.</dd> 
<dt><b>KeyWinTileTopLeft</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the top left quarter of the screen.</dd> 
<dt><b>KeyWinTileTopRight</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the top right quarter of the screen.</dd> 
<dt><b>KeyWinTileBottomLeft</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the bottom left quarter of the screen.</dd> 
<dt><b>KeyWinTileBottomRight</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the bottom right quarter of the screen.</dd> 
<dt><b>KeyWinTileCenter</b>=&quot;&quot;</dt> 
<dd>Let the active window occupy the center quarter of the screen.</dd> 
<dt><b>KeyWinSmartPlace</b>=&quot;Ctrl+Alt+Shift+KP_5&quot;</dt> 
<dd>Smart place the active window.</dd> 
<dt><b>KeySysWinMenu</b>=&quot;Shift+Esc&quot;</dt> 
<dd>Posts the system window menu.</dd> 
<dt><b>KeySysWinNext</b>=&quot;Alt+Esc&quot;</dt> 
<dd>Give focus to the next window and raise it.</dd> 
<dt><b>KeySysWinPrev</b>=&quot;Alt+Shift+Esc&quot;</dt> 
<dd>Give focus to the previous window and raise it.</dd> 
<dt><b>KeySysDialog</b>=&quot;Ctrl+Alt+Del&quot;</dt> 
<dd>Opens the IceWM system dialog in the center of the screen.</dd> 
<dt><b>KeySysMenu</b>=&quot;Ctrl+Esc&quot;</dt> 
<dd>Activates the IceWM root menu in the lower left corner.</dd> 
<dt><b>KeySysWindowList</b>=&quot;Alt+Ctrl+Esc&quot;</dt> 
<dd>Opens the IceWM system window list in the center of the screen.</dd> 
<dt><b>KeySysAddressBar</b>=&quot;Alt+Ctrl+space&quot;</dt> 
<dd>Opens the address bar in the task bar where a command can be typed.</dd> 
<dt><b>KeySysWorkspacePrev</b>=&quot;Alt+Ctrl+Left&quot;</dt> 
<dd>Goes one workspace to the left.</dd> 
<dt><b>KeySysWorkspaceNext</b>=&quot;Alt+Ctrl+Right&quot;</dt> 
<dd>Goes one workspace to the right.</dd> 
<dt><b>KeySysWorkspaceLast</b>=&quot;Alt+Ctrl+Down&quot;</dt> 
<dd>Goes to the previous workspace.</dd> 
<dt><b>KeySysWorkspacePrevTakeWin</b>=&quot;Alt+Ctrl+Shift+Left&quot;</dt> 
<dd>Takes the active window one workspace to the left.</dd> 
<dt><b>KeySysWorkspaceNextTakeWin</b>=&quot;Alt+Ctrl+Shift+Right&quot;</dt> 
<dd>Takes the active window one workspace to the right.</dd> 
<dt><b>KeySysWorkspaceLastTakeWin</b>=&quot;Alt+Ctrl+Shift+Down&quot;</dt> 
<dd>Takes the active window to the previous workspace.</dd> 
<dt><b>KeySysWorkspace1</b>=&quot;Alt+Ctrl+1&quot;</dt> 
<dd>Goes to workspace 1.</dd> 
<dt><b>KeySysWorkspace2</b>=&quot;Alt+Ctrl+2&quot;</dt> 
<dd>Goes to workspace 2.</dd> 
<dt><b>KeySysWorkspace3</b>=&quot;Alt+Ctrl+3&quot;</dt> 
<dd>Goes to workspace 3.</dd> 
<dt><b>KeySysWorkspace4</b>=&quot;Alt+Ctrl+4&quot;</dt> 
<dd>Goes to workspace 4.</dd> 
<dt><b>KeySysWorkspace5</b>=&quot;Alt+Ctrl+5&quot;</dt> 
<dd>Goes to workspace 5.</dd> 
<dt><b>KeySysWorkspace6</b>=&quot;Alt+Ctrl+6&quot;</dt> 
<dd>Goes to workspace 6.</dd> 
<dt><b>KeySysWorkspace7</b>=&quot;Alt+Ctrl+7&quot;</dt> 
<dd>Goes to workspace 7.</dd> 
<dt><b>KeySysWorkspace8</b>=&quot;Alt+Ctrl+8&quot;</dt> 
<dd>Goes to workspace 8.</dd> 
<dt><b>KeySysWorkspace9</b>=&quot;Alt+Ctrl+9&quot;</dt> 
<dd>Goes to workspace 9.</dd> 
<dt><b>KeySysWorkspace10</b>=&quot;Alt+Ctrl+0&quot;</dt> 
<dd>Goes to workspace 10.</dd> 
<dt><b>KeySysWorkspace11</b>=&quot;Alt+Ctrl+minus&quot;</dt> 
<dd>Goes to workspace 11.</dd> 
<dt><b>KeySysWorkspace12</b>=&quot;Alt+Ctrl+equal&quot;</dt> 
<dd>Goes to workspace 12.</dd> 
<dt><b>KeySysWorkspace1TakeWin</b>=&quot;Alt+Ctrl+Shift+1&quot;</dt> 
<dd>Takes the active window to workspace 1.</dd> 
<dt><b>KeySysWorkspace2TakeWin</b>=&quot;Alt+Ctrl+Shift+2&quot;</dt> 
<dd>Takes the active window to workspace 2.</dd> 
<dt><b>KeySysWorkspace3TakeWin</b>=&quot;Alt+Ctrl+Shift+3&quot;</dt> 
<dd>Takes the active window to workspace 3.</dd> 
<dt><b>KeySysWorkspace4TakeWin</b>=&quot;Alt+Ctrl+Shift+4&quot;</dt> 
<dd>Takes the active window to workspace 4.</dd> 
<dt><b>KeySysWorkspace5TakeWin</b>=&quot;Alt+Ctrl+Shift+5&quot;</dt> 
<dd>Takes the active window to workspace 5.</dd> 
<dt><b>KeySysWorkspace6TakeWin</b>=&quot;Alt+Ctrl+Shift+6&quot;</dt> 
<dd>Takes the active window to workspace 6.</dd> 
<dt><b>KeySysWorkspace7TakeWin</b>=&quot;Alt+Ctrl+Shift+7&quot;</dt> 
<dd>Takes the active window to workspace 7.</dd> 
<dt><b>KeySysWorkspace8TakeWin</b>=&quot;Alt+Ctrl+Shift+8&quot;</dt> 
<dd>Takes the active window to workspace 8.</dd> 
<dt><b>KeySysWorkspace9TakeWin</b>=&quot;Alt+Ctrl+Shift+9&quot;</dt> 
<dd>Takes the active window to workspace 9.</dd> 
<dt><b>KeySysWorkspace10TakeWin</b>=&quot;Alt+Ctrl+Shift+0&quot;</dt> 
<dd>Takes the active window to workspace 10.</dd> 
<dt><b>KeySysWorkspace11TakeWin</b>=&quot;Alt+Ctrl+Shift+minus&quot;</dt> 
<dd>Takes the active window to workspace 11.</dd> 
<dt><b>KeySysWorkspace12TakeWin</b>=&quot;Alt+Ctrl+Shift+equal&quot;</dt> 
<dd>Takes the active window to workspace 12.</dd> 
<dt><b>KeySysTileVertical</b>=&quot;Alt+Shift+F2&quot;</dt> 
<dd>Tiles all windows from left to right maximized vertically.</dd> 
<dt><b>KeySysTileHorizontal</b>=&quot;Alt+Shift+F3&quot;</dt> 
<dd>Tiles all windows from top to bottom maximized horizontally.</dd> 
<dt><b>KeySysCascade</b>=&quot;Alt+Shift+F4&quot;</dt> 
<dd>Makes a horizontal cascade of all windows which are maximized vertically.</dd> 
<dt><b>KeySysArrange</b>=&quot;Alt+Shift+F5&quot;</dt> 
<dd>Rearranges the windows.</dd> 
<dt><b>KeySysUndoArrange</b>=&quot;Alt+Shift+F7&quot;</dt> 
<dd>Undoes arrangement.</dd> 
<dt><b>KeySysArrangeIcons</b>=&quot;Alt+Shift+F8&quot;</dt> 
<dd>Rearranges icons.</dd> 
<dt><b>KeySysMinimizeAll</b>=&quot;Alt+Shift+F9&quot;</dt> 
<dd>Minimizes all windows.</dd> 
<dt><b>KeySysHideAll</b>=&quot;Alt+Shift+F11&quot;</dt> 
<dd>Hides all windows.</dd> 
<dt><b>KeySysShowDesktop</b>=&quot;Alt+Ctrl+d&quot;</dt> 
<dd>Unmaps all windows to show the desktop.</dd> 
<dt><b>KeySysCollapseTaskBar</b>=&quot;Alt+Ctrl+h&quot;</dt> 
<dd>Hides the task bar.</dd> 
<dt><b>KeyTaskBarSwitchNext</b>=&quot;undefined&quot;</dt> 
<dd>Switches to the next window in the task bar.</dd> 
<dt><b>KeyTaskBarSwitchPrev</b>=&quot;undefined&quot;</dt> 
<dd>Switches to the previous window in the task bar.</dd> 
<dt><b>KeyTaskBarMoveNext</b>=&quot;undefined&quot;</dt> 
<dd>Moves the task bar button of the current window right.</dd> 
<dt><b>KeyTaskBarMovePrev</b>=&quot;undefined&quot;</dt> 
<dd>Moves the task bar button of the current window left.</dd> 
<dt><b>KeySysWinListMenu</b>=&quot;undefined&quot;</dt> 
<dd>Shows the window list menu.</dd> 
<dt><b>KeySysKeyboardNext</b>=&quot;undefined&quot;</dt> 
<dd>Switch to the next keyboard layout in the KeyboardLayouts list.</dd> 
<dt><b>KeySysSwitchNext</b>=&quot;Alt+Tab&quot;</dt> 
<dd>Opens the &quot;QuickSwitch&quot; popup (see &quot;INPUT FOCUS&quot;) and/or moves the selector in the &quot;QuickSwitch&quot; popup.</dd> 
<dt><b>KeySysSwitchLast</b>=&quot;Alt+Shift+Tab&quot;</dt> 
<dd>Works like &quot;KeySysSwitchNext&quot; but moving in the opposite direction.</dd> 
<dt><b>KeySysSwitchClass</b>=&quot;Alt+grave&quot;</dt> 
<dd>Is like &quot;KeySysSwitchNext&quot; but only for windows with the same WM_CLASS property as the currently focused window.</dd>
</dl> <h3>MOUSE BINDINGS</h3>
<p>You can control windows by a modified mouse button press:</p>
<dl> 
<dt><b>MouseWinMove</b>=&quot;Alt+Pointer_Button1&quot;</dt> 
<dd>Moves the window under the mouse over the screen.</dd> 
<dt><b>MouseWinSize</b>=&quot;Alt+Pointer_Button3&quot;</dt> 
<dd>Resizes the window. Keep the key and button pressed. To enlarge the window move the mouse button away from the center. To shrink it move towards the centre.</dd> 
<dt><b>MouseWinRaise</b>=&quot;Ctrl+Alt+Pointer_Button1&quot;</dt> 
<dd>Raises the window under the mouse.</dd> 
<dt><b>MouseWinLower</b>=&quot;Ctrl+Alt+Pointer_Button1&quot;</dt> 
<dd>Lowers the window under the mouse. If this is equal to &quot;MouseWinRaise&quot; and the window can be raised then &quot;MouseWinRaise&quot; takes preference over &quot;MouseWinLower&quot;.</dd> 
<dt><b>MouseWinTabbing</b>=&quot;Shift+Pointer_Button2&quot;</dt> 
<dd>Mouse binding to create tabs. Drag the title bar with this button over another title bar. When they start to flash, release the button to merge the frame tabs.</dd>
</dl>
<p>The title frame of a window also listens for mouse clicks. A left double-click maximizes the window (&quot;TitleBarMaximizeButton=1&quot;). When Shift is also pressed it only maximizes vertically. Press Alt+Shift to maximize horizontally.</p>
<p>Middle double-clicking rolls up the window (&quot;TitleBarRollupButton=2&quot;). Also press Shift to maximize horizontally. If <b>TitleBarRollupButton</b> is either 4 or 5 then the scroll wheel controls rolling up or down.</p>
<p>Press a mouse button on the title bar and drag it to move the window. To drag a maximized window, keep the Shift key down. A &quot;Alt+Pointer_Button1&quot; click in the title bar lowers the window.</p>
<p>When the mouse is on the window frame then a left click raises the window. Dragging with the left button down resizes the window. Clicking the right button pops up the context menu. Dragging with the right button moves the window.</p>
<p>Double-clicking on the frame border (or corner) maximizes just that side of the window. Another double-click restores that side. Double-clicking on the border can also undo a maximization in that dimension.</p>
<p>Clicking on the desktop activates a menu. The middle button shows the window list (&quot;DesktopWinListButton=2&quot;). The right button shows the root menu (&quot;DesktopMenuButton=3&quot;). If you press &quot;Ctrl+Alt&quot; then the mouse wheel will focus all applications in turn.</p> <h3>SIGNALS</h3>
<p><b>icewm</b> supports the following signals:</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd><b>icewm</b> will restart itself. It is a way to reload the configuration.</dd> 
<dt><b>SIGINT</b>, <b>SIGTERM</b></dt> 
<dd><b>icewm</b> will cease to manage application windows and terminate.</dd> 
<dt><b>SIGQUIT</b></dt> 
<dd><b>icewm</b> will initiate the logout procedure. If a &quot;LogoutCommand&quot; preferences option was configured it will be executed.</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Toggle the logging of X11 events, if &quot;logevents&quot; was configured.</dd>
</dl> <h3>ENVIRONMENT VARIABLES</h3>
<dl> 
<dt><b>ICEWM_PRIVCFG</b></dt> 
<dd>The directory for user private configuration files. When this environment variable is not specified, the default directory is <i>$XDG_CONFIG_HOME</i><i>/icewm</i> when that directory exists, otherwise the default value is <i></i><i>$HOME</i><i>/.icewm</i>.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>The name of the X11 server. See <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1) or <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1). This value can be overridden by the <b>--display</b> option.</dd> 
<dt><b>MAILPATH</b>, <b>MAIL</b></dt> 
<dd>Gives the location of your mailbox. If the schema is omitted the local &quot;file&quot; schema is assumed. This is used by the mailbox applet in the task bar to show the status of your mailbox. If the &quot;MailBoxPath&quot; option in the <i>preferences</i> file is set, then that one takes precedence.</dd>
</dl> <h3>FILES</h3> <h3>CONFIGURATION DIRECTORIES</h3>
<p><b>icewm</b> looks for configuration files in the following directories, in the given order, until it finds one:</p>
<dl> 
<dt><i>$ICEWM_PRIVCFG</i><i>/</i></dt> 
<dd>Contains user-specific configurations. When <b>ICEWM_PRIVCFG</b> is specified, this directory takes precedence over <i>$XDG_CONFIG_HOME</i><i>/icewm</i> and <i></i><i>$HOME</i><i>/.icewm</i>.</dd> 
<dt><i>$XDG_CONFIG_HOME</i><i>/icewm/</i></dt> 
<dd>Contains user-specific configurations. When this directory exists it take precedence over <i>$HOME</i><i>/.icewm</i>.</dd> 
<dt><i>$HOME</i><i>/.icewm/</i></dt> 
<dd>Contains user-specific configurations. This is the historical default directory.</dd> 
<dt><i>/etc/X11/icewm/</i></dt> 
<dd>Contains system-wide customized defaults. Please note that your local installation may have been configured to use a different system location. The output of &quot;icewm --directories&quot; will show this location.</dd> 
<dt><i>/usr/share/icewm/</i></dt> 
<dd>Default local installation settings.</dd>
</dl> <h3>CONFIGURATION FILES</h3>
<dl> 
<dt><i>env</i></dt> 
<dd><b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) loads additional environment variables from the file <i>env</i>. Each line is subjected to POSIX shell expansion by <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3). Comment lines starting by a hash-sign (&quot;#&quot;) are ignored. <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) will load those expanded lines that contain a name, followed by an equals sign, followed by the value (which may be empty). <p>See <b><a href="/docs/linux/man/5-icewm-env/">icewm-env</a></b>(5).</p> </dd> 
<dt><i>focus_mode</i></dt> 
<dd>Defines the initial value for &quot;FocusMode&quot;. Its default value is &quot;FocusMode=1&quot; (Click-to-focus). This can be changed via the menu. <b>icewm</b> will save the Focus menu choice in this file. <p>See <b><a href="/docs/linux/man/5-icewm-focus_mode/">icewm-focus_mode</a></b>(5).</p> </dd> 
<dt><i>keys</i></dt> 
<dd>Global keybindings to launch applications, which need not be window manager related. Each non-empty line starts with the word &quot;key&quot;. After one or more spaces follows a double-quoted string of the bound X11 key combination like &quot;Alt+Ctrl+Shift+X&quot;. Then after at least one space follows a shell command-line that will be executed by <b>icewm</b> whenever this key combination is pressed. For example, the following line creates a hotkey to reload the <b>icewm</b> configuration:  <pre> key &quot;Ctrl+Shift+r&quot;      icesh restart
    </pre> <p>See <b><a href="/docs/linux/man/5-icewm-keys/">icewm-keys</a></b>(5).</p> </dd> 
<dt><i>menu</i></dt> 
<dd>A menu of applications; usually customized by the user. <b>icewm</b> provides the <b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1) program to generate a default menu. Similar programs are <b>xdg_menu</b>(1), <b>mmaker</b>(1) (MenuMaker), <b>xde-menu</b>(1), <b>xdgmenumaker</b>(1). <p>See <b><a href="/docs/linux/man/5-icewm-menu/">icewm-menu</a></b>(5).</p> </dd> 
<dt><i>preferences</i></dt> 
<dd>Contains general settings like paths, colors and fonts, but also options to control the <b>icewm</b> focus behaviour and the applets that are started in the task bar. The <b>icewm</b> installation will provide a default <i>preferences</i> file, which can be copied to the <b>icewm</b> user configuration directory and modified. <p>See <b><a href="/docs/linux/man/5-icewm-preferences/">icewm-preferences</a></b>(5).</p> </dd> 
<dt><i>prefoverride</i></dt> 
<dd>Settings which override the settings from a theme. Some of the <b>icewm</b> configuration options from the preferences file that control the look-and-feel may be overridden by the theme, if the theme designer thinks this is desirable. However, this <i>prefoverride</i> file will again override this for a few specific options of your choosing. It is safe to leave this file empty initially. <p>See <b><a href="/docs/linux/man/5-icewm-prefoverride/">icewm-prefoverride</a></b>(5).</p> </dd> 
<dt><i>programs</i></dt> 
<dd>An automatically generated menu of applications. This could be used by <b>wmconfig</b>(1), menu or similar programs to give easy access to all the desktop applications that are installed on the system. <p>See <b><a href="/docs/linux/man/5-icewm-programs/">icewm-programs</a></b>(5).</p> </dd> 
<dt><i>theme</i></dt> 
<dd>This file contains the name of the default theme. On startup <b>icewm</b> reads this file to obtain the theme name, unless <b>icewm</b> was started with the <b>--theme</b> option. Whenever a different theme is selected from the <b>icewm</b> Menu then the theme file is overwritten with the name of the selected theme. This theme file contains the keyword &quot;Theme&quot;, followed by an equals sign, followed by a double-quoted string with the theme name. The theme name is the name of the theme directory, followed by a slash, followed by the theme file. Usually the theme file is just <i>default.theme</i>, but a theme may have alternatives. Alternatives are small tweaks of a theme. These are specified in their own <i>.theme</i> file, which replaces <i>default.theme</i>. If no theme file exists then <b>icewm</b> will use as default &quot;Theme=&quot;icedesert/default.theme&quot;&quot;. <p>See <b><a href="/docs/linux/man/5-icewm-theme/">icewm-theme</a></b>(5).</p> </dd> 
<dt><i>toolbar</i></dt> 
<dd>Contains names of quick to launch applications with icons for the task bar. Each non-empty non-comment line starts with the keyword <b>prog</b>. After one or more spaces follows a name, which is displayed in a tool tip whenever the mouse cursor hovers over the toolbar icon. This name may be a double quoted string. Then follows the bare name of the icon to use without extensions. This icon will be shown in the toolbar. The last component is a shell command-line that will be executed whenever the user presses the icon in the toolbar. For example, the following line in toolbar will create a button with tool tip &quot;Mozilla Firefox&quot; with the <i>firefox</i> icon that launches <b><a href="/docs/linux/man/1-firefox/">firefox</a></b>(1) when clicked:  <pre> prog  &quot;Mozilla Firefox&quot;  firefox  /usr/bin/firefox --private-window
    </pre> <p>See <b><a href="/docs/linux/man/5-icewm-toolbar/">icewm-toolbar</a></b>(5).</p> </dd> 
<dt><i>winoptions</i></dt> 
<dd>Contains settings to control window appearance and behaviour that are specific to applications or groups of applications. Options can control the border, whether it appears on the task bar, the window list, the system tray and the workspaces. Also its layer, geometry, whether it can be moved, resized and closed. <p>See <b><a href="/docs/linux/man/5-icewm-winoptions/">icewm-winoptions</a></b>(5).</p> </dd> 
<dt><i>startup</i></dt> 
<dd>Contains commands to be executed on <b>icewm</b> startup. This is an executable script with commands to tweak X11 settings and launch some applications that need to be active whenever <b>icewm</b> is started. It is run by <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) when <b>icewm</b> starts. <p>See <b><a href="/docs/linux/man/5-icewm-startup/">icewm-startup</a></b>(5).</p> </dd> 
<dt><i>shutdown</i></dt> 
<dd>Contains commands to be executed on <b>icewm</b> shutdown. This is an executable script with commands to be executed in the last stage of <b>icewm</b> termination. Typically they may undo some of the effects of the <i>startup</i> script. It is run by <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1) when <b>icewm</b> terminates. <p>See <b><a href="/docs/linux/man/5-icewm-shutdown/">icewm-shutdown</a></b>(5).</p> </dd>
</dl> <h3>CONFIGURATION SUBDIRECTORIES</h3>
<dl> 
<dt><i>cursors</i></dt> 
<dd>May contain cursor icons in the XPM image format. These overrule cursors provided by a theme. There are 3 direction cursors: <i>left.xpm</i>, <i>right.xpm</i>, <i>move.xpm</i>, 8 resize cursors: <i>sizeR.xpm</i>, <i>sizeTR.xpm</i>, <i>sizeT.xpm</i>, <i>sizeTL.xpm</i>, <i>sizeL.xpm</i>, <i>sizeBL.xpm</i>, <i>sizeB.xpm</i>, <i>sizeBR.xpm</i>, and 4 scroll cursors: <i>scrollL.xpm</i>, <i>scrollR.xpm</i>, <i>scrollU.xpm</i>, and <i>scrollD.xpm</i>. <p>By default an XPM header defines four dimensions: width, height, colors and chars-per-pixel. For cursors this must be extended to six. The last two are the <i>x-hotspot</i> and the <i>y-hotspot</i>. These define which point in the XPM image is the sensitive point for the mouse pointer.</p> <p>Instead of XPM images, a theme may use Xcursor files instead. These then don't have a filename extension.</p> <p>When a theme doesn't define a cursor, icewm falls back to the system cursor themes for Xcursor, if they are installed. This is configurable by the following environment variables:</p> </dd>
</dl> <dl> 
<dt>XCURSOR_PATH</dt> 
<dd>Where to look for themed cursors.</dd> 
<dt>XCURSOR_SIZE</dt> 
<dd>The cursor size in pixels.</dd> 
<dt>XCURSOR_THEME</dt> 
<dd>The name of the cursor theme.</dd>
</dl> <p>The last two can also be set as an X-resource:</p>

<pre>    Xcursor.size:       24
    Xcursor.theme:      whiteglass
</pre>
<p>Otherwise core X11 cursors are used.</p> <dl> 
<dt><i>icons</i></dt> 
<dd>Contains icons for applications and keyboard layouts. These can be in XPM, PNG or SVG format. The filename of an <i>application icon</i> may follow a specific naming pattern, like <i>app_32x32.xpm</i>. They start with a base name, which usually is just a single word. Then follows an underscore, followed by a size specification, as in &quot;SIZExSIZE&quot;. This is followed by a dot and the file extension, where the extension denotes the icon image format. Common sizes are 16, 32 and 48. This depends on the respective &quot;IconSize&quot; preferences options.</dd> 
<dt><i>ledclock</i></dt> 
<dd>Pictures of digits for the LED clock which is displayed in the bottom-right corner of the task bar. These can be seen when the &quot;TaskBarShowClock&quot; and &quot;TaskBarClockLeds&quot; options are both set to 1.</dd> 
<dt><i>mailbox</i></dt> 
<dd>Icons that are used to display different states of the mailbox applet in the task bar. There are five states and each has its own icon: <i>mail.xpm</i>, <i>newmail.xpm</i>, <i>unreadmail.xpm</i>, <i>nomail.xpm</i>, <i>errmail.xpm</i>.</dd> 
<dt><i>sounds</i></dt> 
<dd>Audio files that are played by <b><a href="/docs/linux/man/1-icesound/">icesound</a></b>(1) on GUI events. These are: <i>startup.wav</i>, <i>shutdown.wav</i>, <i>restart.wav</i>, <i>launchApp.wav</i>, <i>workspaceChange.wav</i>, <i>windowOpen.wav</i>, <i>windowClose.wav</i>, <i>dialogOpen.wav</i>, <i>dialogClose.wav</i>, <i>windowMax.wav</i>, <i>windowRestore.wav</i>, <i>windowMin.wav</i>, <i>windowHide.wav</i>, <i>windowRollup.wav</i>, <i>windowMoved.wav</i>, <i>windowSized.wav</i>, <i>windowLower.wav</i>.</dd> 
<dt><i>taskbar</i></dt> 
<dd>Pictures to customize the look of the task bar. These include: <i>taskbarbg.xpm</i>, <i>taskbuttonactive.xpm</i>, <i>taskbuttonbg.xpm</i>, <i>taskbuttonminimized.xpm</i>, <i>toolbuttonbg.xpm</i>, <i>workspacebuttonactive.xpm</i>, <i>workspacebuttonbg.xpm</i>.</dd> 
<dt><i>themes</i></dt> 
<dd>A directory to store themes. Each theme is stored in its own sub-directory in the <i>themes</i> directory. A theme contains at least a <i>default.theme</i> file, and optionally theme alternatives which are additional files that have a <i>.theme</i> file name extension and that contain tweaks of the <i>default.theme</i> file. How to create a theme is explained in the IceWM Theme Creation Howto.</dd> 
<dt><i>workspace</i></dt> 
<dd>If &quot;PagerShowPreview&quot; is disabled, icewm looks in the &quot;workspace&quot; directory for images to draw on a workspace button. The image filename should have the name of the workspace. The image extension is optional.</dd>
</dl> <h3>OPACITY</h3>
<p>IceWM supports window opacity and transparency in connection with an external compositor like <b><a href="/docs/linux/man/1-compton/">compton</a></b>(1) or <b>picom</b>(1). If a client window sets the &quot;_NET_WM_WINDOW_OPACITY&quot; property on its window, then <b>icewm</b> will copy this to the outer frame window, where the compositor will read it and adjust the opacity accordingly.</p>
<p>The opacity can also be set in the <b><a href="/docs/linux/man/5-icewm-winoptions/">icewm-winoptions</a></b>(5) file. <b><a href="/docs/linux/man/1-icesh/">icesh</a></b>(1) can control the opacity level of running applications.</p>
<p>The _NET_WM_WINDOW_TYPE properties that <b>icewm</b> sets on its windows are <i>DIALOG</i>, <i>NOTIFICATION</i>, <i>POPUP_MENU</i> and <i>TOOLTIP</i>. The output of &quot;icesh windows&quot; shows their WM_CLASS values. These can be helpful to configure compton.</p> <h3>EXAMPLES</h3>
<p>Examples of the above configuration files can be found in the default installation path or in the system-wide defaults. See the output of &quot;icewm --directories&quot; for their locations.</p> <h3>CONFORMING TO</h3>
<p>ICCCM 2.0: partial. NetWM/EWMH: extensive. See the file <i>COMPLIANCE</i> in the distribution for full details.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icehelp/">icehelp</a></b>(1), <b><a href="/docs/linux/man/1-icesh/">icesh</a></b>(1), <b><a href="/docs/linux/man/1-icesound/">icesound</a></b>(1), <b><a href="/docs/linux/man/5-icewm-env/">icewm-env</a></b>(5), <b><a href="/docs/linux/man/5-icewm-focus_mode/">icewm-focus_mode</a></b>(5), <b><a href="/docs/linux/man/5-icewm-keys/">icewm-keys</a></b>(5), <b><a href="/docs/linux/man/5-icewm-menu/">icewm-menu</a></b>(5), <b><a href="/docs/linux/man/1-icewm-menu-fdo/">icewm-menu-fdo</a></b>(1), <b><a href="/docs/linux/man/1-icewm-menu-xrandr/">icewm-menu-xrandr</a></b>(1), <b><a href="/docs/linux/man/5-icewm-preferences/">icewm-preferences</a></b>(5), <b><a href="/docs/linux/man/5-icewm-prefoverride/">icewm-prefoverride</a></b>(5), <b><a href="/docs/linux/man/5-icewm-programs/">icewm-programs</a></b>(5), <b><a href="/docs/linux/man/1-icewm-session/">icewm-session</a></b>(1), <b><a href="/docs/linux/man/1-icewm-set-gnomewm/">icewm-set-gnomewm</a></b>(1), <b><a href="/docs/linux/man/5-icewm-shutdown/">icewm-shutdown</a></b>(5), <b><a href="/docs/linux/man/5-icewm-startup/">icewm-startup</a></b>(5), <b><a href="/docs/linux/man/5-icewm-theme/">icewm-theme</a></b>(5), <b><a href="/docs/linux/man/5-icewm-toolbar/">icewm-toolbar</a></b>(5), <b><a href="/docs/linux/man/5-icewm-winoptions/">icewm-winoptions</a></b>(5), <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1), <b><a href="/docs/linux/man/1-icewmhint/">icewmhint</a></b>(1), <b><a href="/docs/linux/man/1-setxkbmap/">setxkbmap</a></b>(1), <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b><a href="/docs/linux/man/1-xinit/">xinit</a></b>(1), <b><a href="/docs/linux/man/1-xprop/">xprop</a></b>(1), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1), <b><a href="/docs/linux/man/1-wmctrl/">wmctrl</a></b>(1).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
