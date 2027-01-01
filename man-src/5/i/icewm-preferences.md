---
title: "icewm-preferences(5)"
name: "icewm-preferences"
section: "5"
letter: "i"
url: "/docs/linux/man/5-icewm-preferences/"
description: "icewm-preferences – Contains general settings like paths, colors and fonts, but also options to control the icewm focus behaviour and the applets that are started in the task bar."
---

<h3>NAME</h3>
<pre> icewm-preferences - icewm preferences configuration file
</pre> <h3>SYNOPSIS</h3>
<pre> $ICEWM_PRIVCFG/preferences
 $XDG_CONFIG_HOME/icewm/preferences
 $HOME/.icewm/preferences
 /etc/X11/icewm/preferences
 /usr/share/icewm/preferences
</pre> <h3>DESCRIPTION</h3>
<p>Contains general settings like paths, colors and fonts, but also options to control the <b>icewm</b> focus behaviour and the applets that are started in the task bar. The <b>icewm</b> installation will provide a default <i>preferences</i> file, that can be copied to the <b>icewm</b> user configuration directory and modified.</p> <h3>FORMAT</h3> <h3>FOCUS AND BEHAVIOR</h3>
<p>The following preferences affect focus and general behavior of <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1):</p>
<dl> 
<dt><b>Alpha</b>=0</dt> 
<dd>Use a 32-bit visual for alpha blending</dd> 
<dt><b>Synchronize</b>=0</dt> 
<dd>Synchronize X11 for debugging (slow)</dd> 
<dt><b>LogEvents</b>=0</dt> 
<dd>Enable event logging for debugging</dd> 
<dt><b>OutputFile</b>=&quot;&quot;</dt> 
<dd>Redirect all output to <i>FILE</i>. A leading tilde or environment variable is expanded. This file is truncated on startup if it exceeds 5 KB.</dd> 
<dt><b>Splash</b>=&quot;&quot;</dt> 
<dd>Splash image on startup (IceWM.jpg)</dd> 
<dt><b>Trace</b>=&quot;&quot;</dt> 
<dd>Enable tracing for the given list of modules. Modules that are traceable include <b>conf, font, icon, prog, systray</b>.</dd> 
<dt><b>ClickToFocus</b>=1</dt> 
<dd>Focus windows by clicking in them.</dd> 
<dt><b>FocusOnAppRaise</b>=0</dt> 
<dd>Focus windows when applications request that they be raised.</dd> 
<dt><b>RequestFocusOnAppRaise</b>=1</dt> 
<dd>Request focus (flashing in taskbar) when application requests raise.</dd> 
<dt><b>RaiseOnFocus</b>=1</dt> 
<dd>Raise windows when focused.</dd> 
<dt><b>FocusOnClickClient</b>=1</dt> 
<dd>Focus window when client area clicked.</dd> 
<dt><b>RaiseOnClickClient</b>=1</dt> 
<dd>Raise window when client area clicked.</dd> 
<dt><b>RaiseOnClickTitleBar</b>=1</dt> 
<dd>Raise window when title bar is clicked.</dd> 
<dt><b>RaiseOnClickButton</b>=1</dt> 
<dd>Raise window when frame button is clicked.</dd> 
<dt><b>RaiseOnClickFrame</b>=1</dt> 
<dd>Raise window when frame border is clicked.</dd> 
<dt><b>LowerOnClickWhenRaised</b>=0</dt> 
<dd>Lower the active window when clicked again.</dd> 
<dt><b>PassFirstClickToClient</b>=1</dt> 
<dd>Pass focusing click on client area to client.</dd> 
<dt><b>FocusChangesWorkspace</b>=0</dt> 
<dd>Change to the workspace of newly focused windows.</dd> 
<dt><b>FocusCurrentWorkspace</b>=0</dt> 
<dd>Move newly focused windows to current workspace.</dd> 
<dt><b>FocusOnMap</b>=1</dt> 
<dd>Focus normal window when initially mapped.</dd> 
<dt><b>FocusOnMapTransient</b>=0</dt> 
<dd>Focus dialog window when initially mapped.</dd> 
<dt><b>FocusOnMapTransientActive</b>=1</dt> 
<dd>Focus dialog window when initially mapped only if parent frame focused.</dd> 
<dt><b>MapInactiveOnTop</b>=1</dt> 
<dd>Put new windows on top even if not focusing them.</dd> 
<dt><b>PointerColormap</b>=1</dt> 
<dd>Colormap focus follows pointer.</dd> 
<dt><b>DontRotateMenuPointer</b>=1</dt> 
<dd>Don't rotate the cursor for popup menus.</dd> 
<dt><b>LimitSize</b>=1</dt> 
<dd>Limit size of windows to screen.</dd> 
<dt><b>LimitPosition</b>=1</dt> 
<dd>Limit position of windows to screen.</dd> 
<dt><b>LimitByDockLayer</b>=0</dt> 
<dd>Let the Dock layer limit the workspace (incompatible with GNOME Panel).</dd> 
<dt><b>ConsiderHBorder</b>=0</dt> 
<dd>Consider border frames when maximizing horizontally.</dd> 
<dt><b>ConsiderVBorder</b>=0</dt> 
<dd>Consider border frames when maximizing vertically.</dd> 
<dt><b>ConsiderSizeHintsMaximized</b>=1</dt> 
<dd>Consider XSizeHints if frame is maximized. Turning this off allows the titlebar to cover the width of the screen.</dd> 
<dt><b>CenterMaximizedWindows</b>=0</dt> 
<dd>Center maximized windows that can't fit the screen (like terminals).</dd> 
<dt><b>HideBordersMaximized</b>=0</dt> 
<dd>Hide window borders if window is maximized.</dd> 
<dt><b>SizeMaximized</b>=0</dt> 
<dd>Maximized windows can be resized.</dd> 
<dt><b>ShowMoveSizeStatus</b>=1</dt> 
<dd>Show position status window during move/resize.</dd> 
<dt><b>ShowWorkspaceStatus</b>=1</dt> 
<dd>Show name of current workspace while switching.</dd> 
<dt><b>MinimizeToDesktop</b>=0</dt> 
<dd>Display mini-icons on desktop for minimized windows.</dd> 
<dt><b>MiniIconsPlaceHorizontal</b>=0</dt> 
<dd>Place the mini-icons horizontal instead of vertical.</dd> 
<dt><b>MiniIconsRightToLeft</b>=0</dt> 
<dd>Place new mini-icons from right to left.</dd> 
<dt><b>MiniIconsBottomToTop</b>=0</dt> 
<dd>Place new mini-icons from bottom to top.</dd> 
<dt><b>StrongPointerFocus</b>=0</dt> 
<dd>Always maintain focus under mouse window. Makes some keyboard support non-functional or unreliable.</dd> 
<dt><b>OpaqueMove</b>=1</dt> 
<dd>Opaque window move.</dd> 
<dt><b>OpaqueResize</b>=1</dt> 
<dd>Opaque window resize.</dd> 
<dt><b>ManualPlacement</b>=0</dt> 
<dd>Windows initially placed manually by user.</dd> 
<dt><b>SmartPlacement</b>=1</dt> 
<dd>Smart window placement (minimal overlap).</dd> 
<dt><b>HideTitleBarWhenMaximized</b>=0</dt> 
<dd>Hide title bar when maximized.</dd> 
<dt><b>CenterLarge</b>=0</dt> 
<dd>Center large windows.</dd> 
<dt><b>CenterTransientsOnOwner</b>=1</dt> 
<dd>Center dialogs on owner window.</dd> 
<dt><b>MenuMouseTracking</b>=0</dt> 
<dd>Menus track mouse even with no mouse buttons held.</dd> 
<dt><b>AutoRaise</b>=0</dt> 
<dd>Raise windows when the mouse pointer enters, after a delay of <i>AutoRaiseDelay</i> milliseconds. Note that &quot;RaiseOnFocus=1&quot; may interfere.</dd> 
<dt><b>DelayPointerFocus</b>=1</dt> 
<dd>Delay pointer focusing when mouse moves.</dd> 
<dt><b>Win95Keys</b>=1</dt> 
<dd>Support the Windows/Super key modifier to activate special functions. The left Super key toggles the Start menu, while the right Super key toggles the Window list window.</dd> 
<dt><b>ModSuperIsCtrlAlt</b>=0</dt> 
<dd>Treat the Super/Win key modifier as a synonym for the Ctrl+Alt modifier combination. The default key bindings have many occurrences of Ctrl+Alt. If you enable this, then the Super modifier is an alternative way to activate them.</dd> 
<dt><b>UseMouseWheel</b>=0</dt> 
<dd>Support mouse wheel. When pressing Ctrl+Alt rotating the mouse wheel on the root window will cycle the focus over the windows.</dd> 
<dt><b>TaskBarTaskGrouping</b>=0</dt> 
<dd>Group applications with the same class name under a single task button. 0 disables it, 1 shows the number of windows, 2 shows bread crumbs, 3 shows a number + bread crumbs.</dd> 
<dt><b>ShowPopupsAbovePointer</b>=0</dt> 
<dd>Show popup menus above mouse pointer.</dd> 
<dt><b>ReplayMenuCancelClick</b>=0</dt> 
<dd>Send the clicks outside menus to target window.</dd> 
<dt><b>ClientWindowMouseActions</b>=1</dt> 
<dd>Allow mouse actions on client windows. This is buggy with some programs.</dd> 
<dt><b>GrabRootWindow</b>=1</dt> 
<dd>Manage root window (EXPERIMENTAL - normally enabled!).</dd> 
<dt><b>SnapMove</b>=1</dt> 
<dd>Snap to nearest screen edge/window when moving windows.</dd> 
<dt><b>SnapDistance</b>=8 [0-64]</dt> 
<dd>Distance in pixels before windows snap together.</dd> 
<dt><b>ArrangeWindowsOnScreenSizeChange</b>=1</dt> 
<dd>Automatically arrange windows when screen size changes.</dd> 
<dt><b>AllowFullscreen</b>=1</dt> 
<dd>Allow to switch a window to fullscreen.</dd> 
<dt><b>FullscreenUseAllMonitors</b>=0</dt> 
<dd>Span over all available screens if window goes into fullscreen.</dd> 
<dt><b>MsgBoxDefaultAction</b>=0 [0-1]</dt> 
<dd>Preselect to Cancel (0) or the OK (1) button in message boxes.</dd> 
<dt><b>NetWorkAreaBehaviour</b>=0 [0-2]</dt> 
<dd>NET_WORKAREA behaviour: 0 (single/multi-monitor with STRUT information, like metacity), 1 (always full desktop), 2 (single monitor with STRUT, multi-monitor without STRUT).</dd>
</dl> <h3>QUICK SWITCH</h3>
<dl> 
<dt><b>QuickSwitch</b>=1</dt> 
<dd>Enable Alt+Tab window switching.</dd> 
<dt><b>QuickSwitchToMinimized</b>=1</dt> 
<dd>Enable Alt+Tab to minimized windows.</dd> 
<dt><b>QuickSwitchToHidden</b>=1</dt> 
<dd>Enable Alt+Tab to hidden windows.</dd> 
<dt><b>QuickSwitchToUrgent</b>=1</dt> 
<dd>Prioritize Alt+Tab to urgent windows.</dd> 
<dt><b>QuickSwitchToAllWorkspaces</b>=0</dt> 
<dd>Include windows from all workspaces in Alt+Tab.</dd> 
<dt><b>QuickSwitchGroupWorkspaces</b>=1</dt> 
<dd>Group windows by workspace together in Alt+Tab.</dd> 
<dt><b>QuickSwitchPersistence</b>=0</dt> 
<dd>Time in seconds to remember the state of Alt+Tab.</dd> 
<dt><b>QuickSwitchPreview</b>=0</dt> 
<dd>Use a QuickSwitch that shows previews of applications.</dd> 
<dt><b>QuickSwitchRaiseCandidate</b>=0</dt> 
<dd>Raise a selected window while Alt+Tabbing in the QuickSwitch.</dd> 
<dt><b>QuickSwitchAllIcons</b>=1</dt> 
<dd>Show all reachable icons when quick switching.</dd> 
<dt><b>QuickSwitchTextFirst</b>=0</dt> 
<dd>Show the window title above (all reachable) icons.</dd> 
<dt><b>QuickSwitchSmallWindow</b>=0</dt> 
<dd>Create a smaller QuickSwitch window of 1/3 screen width.</dd> 
<dt><b>QuickSwitchVertical</b>=1</dt> 
<dd>Place the icons and titles vertical instead of horizontal.</dd> 
<dt><b>QuickSwitchHugeIcon</b>=0</dt> 
<dd>Show the huge (48x48) of the window icon for the active window.</dd> 
<dt><b>QuickSwitchFillSelection</b>=0</dt> 
<dd>Fill the rectangle highlighting the current icon.</dd>
</dl> <h3>EDGE SWITCHING</h3>
<dl> 
<dt><b>EdgeSwitch</b>=0</dt> 
<dd>Workspace switches by moving mouse to left/right screen edge.</dd> 
<dt><b>HorizontalEdgeSwitch</b>=0</dt> 
<dd>Workspace switches by moving mouse to left/right screen edge.</dd> 
<dt><b>VerticalEdgeSwitch</b>=0</dt> 
<dd>Workspace switches by moving mouse to top/bottom screen edge.</dd> 
<dt><b>ContinuousEdgeSwitch</b>=1</dt> 
<dd>Workspace switches continuously when moving mouse to screen edge.</dd> 
<dt><b>EdgeResistance</b>=32 [0-10000]</dt> 
<dd>Resistance in pixels when trying to move windows off the screen (10000 = infinite).</dd>
</dl> <h3>TASK BAR</h3>
<p>The following preferences affect the <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) task bar:</p>
<dl> 
<dt><b>ShowTaskBar</b>=1</dt> 
<dd>Show task bar.</dd> 
<dt><b>TaskBarAtTop</b>=0</dt> 
<dd>Task bar at top of the screen.</dd> 
<dt><b>TaskBarKeepBelow</b>=0</dt> 
<dd>Keep the task bar below regular windows.</dd> 
<dt><b>TaskBarAutoHide</b>=0</dt> 
<dd>Auto hide task bar after delay.</dd> 
<dt><b>TaskBarFullscreenAutoShow</b>=1</dt> 
<dd>Auto show task bar when fullscreen window active.</dd> 
<dt><b>TaskBarShowClock</b>=1</dt> 
<dd>Show clock on task bar.</dd> 
<dt><b>TaskBarShowAPMStatus</b>=0</dt> 
<dd>Show battery status monitor on task bar.</dd> 
<dt><b>TaskBarShowAPMAuto</b>=1</dt> 
<dd>Enable TaskBarShowAPMStatus if a battery is present.</dd> 
<dt><b>TaskBarShowAPMTime</b>=1</dt> 
<dd>Show battery status on task bar in time-format</dd> 
<dt><b>TaskBarShowAPMGraph</b>=1</dt> 
<dd>Show battery status in graph mode.</dd> 
<dt><b>TaskBarShowMailboxStatus</b>=1</dt> 
<dd>Show mailbox status on task bar.</dd> 
<dt><b>TaskBarMailboxStatusBeepOnNewMail</b>=0</dt> 
<dd>Beep when new mail arrives.</dd> 
<dt><b>TaskBarMailboxStatusCountMessages</b>=0</dt> 
<dd>Count messages in mailbox.</dd> 
<dt><b>TaskBarShowWorkspaces</b>=1</dt> 
<dd>Show workspace switching buttons on task bar.</dd> 
<dt><b>TaskBarShowWindows</b>=1</dt> 
<dd>Show windows on the taskbar.</dd> 
<dt><b>TaskBarShowShowDesktopButton</b>=1</dt> 
<dd>Show 'show desktop' button on taskbar. If set to 2, it will move the icon to the right side, after the clock.</dd> 
<dt><b>ShowEllipsis</b>=1</dt> 
<dd>Show Ellipsis in taskbar items.</dd> 
<dt><b>TaskBarShowTray</b>=1</dt> 
<dd>Show windows in the tray.</dd> 
<dt><b>TaskBarEnableSystemTray</b>=1</dt> 
<dd>Enable the system tray in the taskbar.</dd> 
<dt><b>TrayShowAllWindows</b>=1</dt> 
<dd>Show windows from all workspaces on tray.</dd> 
<dt><b>TaskBarShowTransientWindows</b>=1</dt> 
<dd>Show transient (dialogs, ...) windows on task bar.</dd> 
<dt><b>TaskBarShowAllWindows</b>=0</dt> 
<dd>Show windows from all workspaces on task bar.</dd> 
<dt><b>TaskBarShowWindowIcons</b>=1</dt> 
<dd>Show icons of windows on task buttons of the task bar.</dd> 
<dt><b>TaskBarShowWindowTitles</b>=1</dt> 
<dd>Show titles of windows on task buttons of the task bar.</dd> 
<dt><b>TaskBarShowStartMenu</b>=1</dt> 
<dd>Show 'Start' menu on task bar.</dd> 
<dt><b>TaskBarShowWindowListMenu</b>=1</dt> 
<dd>Show 'window list' menu on task bar.</dd> 
<dt><b>TaskBarShowCPUStatus</b>=1</dt> 
<dd>Show CPU status on task bar (Linux &amp; Solaris).</dd> 
<dt><b>CPUStatusShowRamUsage</b>=1</dt> 
<dd>Show RAM usage in CPU status tool tip.</dd> 
<dt><b>CPUStatusShowSwapUsage</b>=1</dt> 
<dd>Show swap usage in CPU status tool tip.</dd> 
<dt><b>CPUStatusShowAcpiTemp</b>=1</dt> 
<dd>Show ACPI temperature in CPU status tool tip.</dd> 
<dt><b>CPUStatusShowAcpiTempInGraph</b>=0</dt> 
<dd>Show ACPI temperature in CPU status bar.</dd> 
<dt><b>CPUStatusShowCpuFreq</b>=1</dt> 
<dd>Show CPU frequency in CPU status tool tip.</dd> 
<dt><b>NetStatusShowOnlyRunning</b>=0</dt> 
<dd>Show network status only for connected devices, such as an active Ethernet link or associated wireless interface. If false, any network interface that has been brought up will be displayed.</dd> 
<dt><b>TaskBarShowMEMStatus</b>=1</dt> 
<dd>Show memory usage status on task bar (Linux only).</dd> 
<dt><b>TaskBarShowNetStatus</b>=1</dt> 
<dd>Show network status on task bar (Linux only).</dd> 
<dt><b>TaskBarShowCollapseButton</b>=0</dt> 
<dd>Show a button to collapse the taskbar.</dd> 
<dt><b>TaskBarDoubleHeight</b>=0</dt> 
<dd>Use double-height task bar.</dd> 
<dt><b>TaskBarWorkspacesLeft</b>=1</dt> 
<dd>Place workspace pager on left, not right.</dd> 
<dt><b>TaskBarWorkspacesTop</b>=0</dt> 
<dd>Place workspace pager on top row when using dual-height taskbar.</dd> 
<dt><b>TaskBarWorkspacesLimit</b>=&quot;&quot;</dt> 
<dd>Limit the number of taskbar workspaces buttons that are shown on the workspaces pane of the taskbar. If the numeric value has a &quot;p&quot; suffix then the limitation is in pixels. A &quot;%&quot; suffix limits by percentage of desktop width. By default a &quot;B&quot; suffix is assumed for number of buttons.</dd> 
<dt><b>TaskBarUseMouseWheel</b>=1</dt> 
<dd>Enable mouse wheel cycling over workspaces and task buttons in taskbar.</dd> 
<dt><b>PagerShowPreview</b>=1</dt> 
<dd>Show a mini desktop preview on each workspace button.</dd> 
<dt><b>PagerShowWindowIcons</b>=1</dt> 
<dd>Draw window icons inside large enough preview windows on pager (if PagerShowPreview=1).</dd> 
<dt><b>PagerShowMinimized</b>=1</dt> 
<dd>Draw even minimized windows as unfilled rectangles (if PagerShowPreview=1).</dd> 
<dt><b>PagerShowBorders</b>=1</dt> 
<dd>Draw border around workspace buttons (if PagerShowPreview=1).</dd> 
<dt><b>PagerShowLabels</b>=1</dt> 
<dd>Show workspace name label on workspace button (if PagerShowPreview=1)</dd> 
<dt><b>PagerShowNumbers</b>=1</dt> 
<dd>Show number of workspace on workspace button (if PagerShowPreview=1).</dd> 
<dt><b>TaskBarLaunchOnSingleClick</b>=1</dt> 
<dd>Execute taskbar applet commands (like MailCommand, ClockCommand, ...) on single click.</dd> 
<dt><b>EnableAddressBar</b>=1</dt> 
<dd>Enable address bar functionality in taskbar.</dd> 
<dt><b>ShowAddressBar</b>=1</dt> 
<dd>Show address bar in task bar.</dd> 
<dt><b>MultiByte</b>=1</dt> 
<dd>Overrides automatic multiple byte detection.</dd> 
<dt><b>ConfirmLogout</b>=1</dt> 
<dd>Confirm logout.</dd> 
<dt><b>ShapesProtectClientWindow</b>=1</dt> 
<dd>Don't cut client windows by shapes set trough frame corner pixmap.</dd> 
<dt><b>XRRDisable</b>=1</dt> 
<dd>Disable use of new XRANDR API for dual head (nvidia workaround).</dd> 
<dt><b>PreferFreetypeFonts</b>=1</dt> 
<dd>Favour Xft fonts over core X11 fonts where possible.</dd> 
<dt><b>MailBoxPath</b>=&quot;&quot;</dt> 
<dd>A list of paths of your mailboxes separated by spaces. If this is empty, $MAILPATH or $MAIL is used instead. <p>Path to a mbox file. Remote mail boxes are accessed by specifying an URL using the Common Internet Scheme Syntax (RFC 1738):</p>  <pre>    `scheme://[user[:password]@]server[:port][/path]`.
    </pre> <p>Supported schemes are &quot;pop3&quot;, &quot;imap&quot; and &quot;file&quot;. When the scheme is omitted <i>file://</i> is prepended silently. IMAP subfolders can be accessed by using the path component. Reserved characters like <i>slash</i> (&quot;/&quot;), <i>at</i> (&quot;@&quot;) and <i>colon</i> (&quot;:&quot;) can be specified using escape sequences with a hexadecimal encoding like %2f for the slash or %40 for the at sign. For example:</p>  <pre>    file:///var/spool/mail/captnmark
    pop3://markus:%2f%40%3a@maol.ch/
    imap://mathias@localhost/INBOX.Maillisten.icewm-user
    </pre> </dd> 
<dt><b>NetworkStatusDevice</b>=&quot;eth0 wlan0&quot;</dt> 
<dd>Network devices for which to show status.</dd> 
<dt><b>TimeFormat</b>=&quot;%X&quot;</dt> 
<dd>The clock time format. See the strftime manpage for the meaning of all the percent options. It is possible to define multiple clocks for different time zones in a single <i>TimeFormat</i>. A new clock is defined by the beginning of the string, and by each time zone specification that starts with &quot;TZ=...&quot;, followed by a space. For example, <b>TimeFormat</b>=&quot;%X TZ=Asia/Aden %T TZ=Asia/Baku %T&quot; defines 3 clocks.</dd> 
<dt><b>TimeFormatAlt</b>=&quot;&quot;</dt> 
<dd>Alternate Clock Time format shown every other second.</dd> 
<dt><b>DateFormat</b>=&quot;%c&quot;</dt> 
<dd>Clock Date format for tooltip (strftime format string).</dd> 
<dt><b>DockApps</b>=&quot;right high desktop&quot;</dt> 
<dd>Support DockApps (right, left, center, down, high, above, dock, ontop, normal, below, desktop, or empty to disable). The first five control positioning, while the next six set the layer. Control with Ctrl+Mouse.</dd> 
<dt><b>XRRPrimaryScreenName</b>=&quot;&quot;</dt> 
<dd>Screen/output name of the primary screen.</dd> 
<dt><b>AcpiIgnoreBatteries</b>=&quot;&quot;</dt> 
<dd>List of battery names (directories) in /proc/acpi/battery to ignore. Useful when more slots are built-in, but only one battery is used.</dd> 
<dt><b>TaskBarCPUSamples</b>=20 [2-1000]</dt> 
<dd>The width of the CPU Monitor applet in pixels.</dd> 
<dt><b>TaskBarMEMSamples</b>=20 [2-1000]</dt> 
<dd>The width of the Memory Monitor applet in pixels.</dd> 
<dt><b>TaskBarNetSamples</b>=20 [2-1000]</dt> 
<dd>The width of the Net Monitor applet in pixels.</dd> 
<dt><b>TaskbarButtonWidthDivisor</b>=3 [1-25]</dt> 
<dd>Default number of tasks in taskbar.</dd> 
<dt><b>TaskBarWidthPercentage</b>=100 [0-100]</dt> 
<dd>Task bar width as percentage of the screen width.</dd> 
<dt><b>TaskBarJustify</b>=&quot;left&quot;</dt> 
<dd>Taskbar justify left, right or center.</dd> 
<dt><b>TaskBarApmGraphWidth</b>=10 [1-1000]</dt> 
<dd>Width of battery Monitor.</dd> 
<dt><b>XineramaPrimaryScreen</b>=0 [0-63]</dt> 
<dd>Primary screen for xinerama (taskbar, ...).</dd> 
<dt><b>KeyboardLayouts</b>=&quot;&quot;</dt> 
<dd>A comma-separated list of keyboard layouts. A layout may be enclosed in double quotes. Each layout is a name with optional arguments, that is to be parsed by the &quot;setxkbmap&quot; program. To support changing keyboard layouts, the &quot;setxkbmap&quot; program must be installed. The first in the list is the default layout. Programs may have their own keyboard layout defined in the <i>winoptions</i> file. The first two letters of a layout are used to locate an icon image file.</dd>
</dl> <h3>MENUS</h3>
<dl> 
<dt><b>AutoReloadMenus</b>=1</dt> 
<dd>Reload menu files automatically.</dd> 
<dt><b>ShowProgramsMenu</b>=0</dt> 
<dd>Show programs submenu.</dd> 
<dt><b>ShowSettingsMenu</b>=1</dt> 
<dd>Show settings submenu.</dd> 
<dt><b>ShowFocusModeMenu</b>=1</dt> 
<dd>Show focus mode submenu.</dd> 
<dt><b>ShowThemesMenu</b>=1</dt> 
<dd>Show themes submenu.</dd> 
<dt><b>ShowLogoutMenu</b>=1</dt> 
<dd>Show logout menu.</dd> 
<dt><b>ShowHelp</b>=1</dt> 
<dd>Show the help menu item.</dd> 
<dt><b>ShowLogoutSubMenu</b>=1</dt> 
<dd>Show logout submenu.</dd> 
<dt><b>ShowAbout</b>=1</dt> 
<dd>Show the about menu item.</dd> 
<dt><b>ShowRun</b>=1</dt> 
<dd>Show the run menu item.</dd> 
<dt><b>ShowWindowList</b>=1</dt> 
<dd>Show the window menu item.</dd> 
<dt><b>MenuMaximalWidth</b>=0 [0-16384]</dt> 
<dd>Maximal width of popup menus, 2/3 of the screen's width if set to zero.</dd> 
<dt><b>NestedThemeMenuMinNumber</b>=25 [0-1234]</dt> 
<dd>Minimal number of themes after which the Themes menu becomes nested (0=disabled).</dd>
</dl> <h3>TIMINGS</h3>
<dl> 
<dt><b>DelayFuzziness</b>=10 (0-100)</dt> 
<dd>Delay fuzziness, to allow merging of multiple timer timeouts into one (notebook power saving).</dd> 
<dt><b>ClickMotionDistance</b>=4 [0-32]</dt> 
<dd>Pointer motion distance before click gets interpreted as drag.</dd> 
<dt><b>ClickMotionDelay</b>=200 [0-2000]</dt> 
<dd>Delay before click gets interpreted as drag.</dd> 
<dt><b>MultiClickTime</b>=400 [0-5000]</dt> 
<dd>Multiple click time.</dd> 
<dt><b>MenuActivateDelay</b>=40 [0-5000]</dt> 
<dd>Delay before activating menu items.</dd> 
<dt><b>SubmenuMenuActivateDelay</b>=300 [0-5000]</dt> 
<dd>Delay before activating menu submenus.</dd> 
<dt><b>ToolTipIcon</b>=1</dt> 
<dd>Show an application icon in toolbar and tray tooltips.</dd> 
<dt><b>ToolTipDelay</b>=1000 [0-5000]</dt> 
<dd>Delay before tooltip window is displayed.</dd> 
<dt><b>ToolTipTime</b>=0 [0-60000]</dt> 
<dd>Time before tooltip window is hidden (0 means never).</dd> 
<dt><b>AutoHideDelay</b>=300 [0-5000]</dt> 
<dd>Delay before task bar is hidden.</dd> 
<dt><b>AutoShowDelay</b>=500 [0-5000]</dt> 
<dd>Delay before task bar is shown.</dd> 
<dt><b>AutoRaiseDelay</b>=400 [0-5000]</dt> 
<dd>Delay before windows are auto raised if &quot;AutoRaise=1&quot;.</dd> 
<dt><b>PointerFocusDelay</b>=200 [0-1000]</dt> 
<dd>Delay for pointer focus switching.</dd> 
<dt><b>EdgeSwitchDelay</b>=600 [0-5000]</dt> 
<dd>Screen edge workspace switching delay.</dd> 
<dt><b>ScrollBarStartDelay</b>=500 [0-5000]</dt> 
<dd>Initial scroll bar autoscroll delay.</dd> 
<dt><b>ScrollBarDelay</b>=30 [0-5000]</dt> 
<dd>Scroll bar autoscroll delay.</dd> 
<dt><b>AutoScrollStartDelay</b>=500 [0-5000]</dt> 
<dd>Auto scroll start delay.</dd> 
<dt><b>AutoScrollDelay</b>=60 [0-5000]</dt> 
<dd>Auto scroll delay.</dd> 
<dt><b>WorkspaceStatusTime</b>=2500 [0-2500]</dt> 
<dd>Time before workspace status window is hidden.</dd> 
<dt><b>MailCheckDelay</b>=30 [0-86400]</dt> 
<dd>Delay between new-mail checks. (seconds).</dd> 
<dt><b>TaskBarCPUDelay</b>=500 [10-3600000]</dt> 
<dd>Delay between CPU Monitor samples in ms.</dd> 
<dt><b>TaskBarMEMDelay</b>=500 [10-3600000]</dt> 
<dd>Delay between Memory Monitor samples in ms.</dd> 
<dt><b>TaskBarNetDelay</b>=500 [10-3600000]</dt> 
<dd>Delay between Net Monitor samples in ms.</dd> 
<dt><b>FocusRequestFlashTime</b>=0 [0-86400]</dt> 
<dd>Number of seconds the taskbar app will blink when requesting focus (0 = forever).</dd> 
<dt><b>FocusRequestFlashInterval</b>=250 [0-30000]</dt> 
<dd>Taskbar blink interval (ms) when requesting focus (0 = blinking disabled).</dd> 
<dt><b>BatteryPollingPeriod</b>=10 [2-3600]</dt> 
<dd>Delay between power status updates (seconds).</dd> 
<dt><b>PingTimeout</b>=3 [0-86400]</dt> 
<dd>Timeout in seconds for applications to respond to the _NET_WM_PING protocol.</dd>
</dl> <h3>BUTTONS AND KEYS</h3>
<dl> 
<dt><b>UseRootButtons</b>=255 [0-255]</dt> 
<dd>Bitmask of root window button click to use in window manager.</dd> 
<dt><b>ButtonRaiseMask</b>=1 [0-255]</dt> 
<dd>Bitmask of buttons that raise the window when pressed.</dd> 
<dt><b>DesktopWinMenuButton</b>=0 [0-20]</dt> 
<dd>Desktop mouse-button click to show the window list menu.</dd> 
<dt><b>DesktopWinListButton</b>=2 # [0-20]</dt> 
<dd>Desktop mouse-button click to show the window list</dd> 
<dt><b>DesktopMenuButton</b>=3 [0-20]</dt> 
<dd>Desktop mouse-button click to show the root menu.</dd> 
<dt><b>TitleBarMaximizeButton</b>=1 [0-5]</dt> 
<dd>Title bar mouse-button double-click to maximize the window to full screen with the frame border visible. Press Shift to maximize only in the vertical direction. Press Alt+Shift to maximize only in the horizontal direction.</dd> 
<dt><b>TitleBarRollupButton</b>=2 [0-5]</dt> 
<dd>Title bar mouse-button double-click to rollup the window. Press Shift to maximize in the horizontal direction.</dd>
</dl> <h3>WORKSPACES</h3>
<dl> 
<dt><b>WorkspaceNames</b>=&quot; 1 &quot;, &quot; 2 &quot;, &quot; 3 &quot;, &quot; 4 &quot;</dt> 
<dd>Create four workspaces with names  1 , 2 ,  3  and 4 .</dd>
</dl> <h3>PATHS</h3>
<dl> 
<dt><b>IconPath</b>=&quot;/usr/local/share/icons:/usr/local/share/pixmaps:/usr/share/icons:/usr/share/pixmaps&quot;</dt> 
<dd>Icon search path (colon separated). Also, the icons/ subdirectory in IceWM resource folders are searched first.</dd> 
<dt><b>IconThemes</b>=&quot;*:-HighContrast&quot;</dt> 
<dd>List of icon themes (colon separated), acting as additional filter of icon subdirectories in any of the <b>IconPath</b> folders. Expressions can be wildcards, also special wildcards (starting with <b>-</b>) can exclude matched themes from selection.</dd> 
<dt><b>MailBoxPath</b>=&quot;&quot;</dt> 
<dd>A colon separated list of paths of your mailboxes. If this is empty, $MAILPATH or $MAIL is used instead.</dd>
</dl> <h3>PROGRAMS</h3>
<dl> 
<dt><b>MailCommand</b>=&quot;xterm -name mutt -e mutt&quot;</dt> 
<dd>Command to run on mailbox.</dd> 
<dt><b>MailClassHint</b>=&quot;mutt.XTerm&quot;</dt> 
<dd><b>WM_CLASS</b> to allow <b>runonce</b> for <b>MailCommand</b>.</dd> 
<dt><b>NewMailCommand</b>=&quot;&quot;</dt> 
<dd>Command to run when new mail arrives.</dd> 
<dt><b>LockCommand</b>=&quot;&quot;</dt> 
<dd>Command to lock display/screensaver.</dd> 
<dt><b>ClockCommand</b>=&quot;xclock -name icewm -title Clock&quot;</dt> 
<dd>Command to run on clock.</dd> 
<dt><b>ClockClassHint</b>=&quot;icewm.XClock&quot;</dt> 
<dd><b>WM_CLASS</b> to allow <b>runonce</b> for <b>ClockCommand</b>.</dd> 
<dt><b>RunCommand</b>=&quot;&quot;</dt> 
<dd>Command to select and run a program.</dd> 
<dt><b>OpenCommand</b>=&quot;&quot;</dt> 
<dd>Command to open a file or directory from the Start menu.</dd> 
<dt><b>TerminalCommand</b>=&quot;xterm&quot;</dt> 
<dd>Terminal emulator must accept -e option.</dd> 
<dt><b>LogoutCommand</b>=&quot;&quot;</dt> 
<dd>Command to start logout.</dd> 
<dt><b>LogoutCancelCommand</b>=&quot;&quot;</dt> 
<dd>Command to cancel logout.</dd> 
<dt><b>ShutdownCommand</b>=&quot;/bin/sh -c &quot;{ test -e /run/systemd/system &amp;&amp; systemctl poweroff || loginctl poweroff; }&quot;&quot;</dt> 
<dd>Command to shutdown the system.</dd> 
<dt><b>RebootCommand</b>=&quot;/bin/sh -c &quot;{ test -e /run/systemd/system &amp;&amp; systemctl reboot || loginctl reboot; }&quot;&quot;</dt> 
<dd>Command to reboot the system.</dd> 
<dt><b>SuspendCommand</b>=&quot;test -e /run/systemd/system &amp;&amp; systemctl suspend || loginctl suspend&quot;</dt> 
<dd>Command to send the system to standby mode</dd> 
<dt><b>SuspendCommand</b>=&quot;test -e /run/systemd/system &amp;&amp; systemctl hibernate || loginctl hibernate&quot;</dt> 
<dd>Command to hibernate the system.</dd> 
<dt><b>CPUStatusCommand</b>=&quot;xterm -name top -title Process\ Status -e top&quot;</dt> 
<dd>Command to run on CPU status.</dd> 
<dt><b>CPUStatusClassHint</b>=&quot;top.XTerm&quot;</dt> 
<dd><b>WM_CLASS</b> to allow <b>runonce</b> for <b>CPUStatusCommand</b>.</dd> 
<dt><b>CPUStatusCombine</b>=1 0/1</dt> 
<dd>Combine all CPUs to one.</dd> 
<dt><b>NetStatusCommand</b>=&quot;xterm -name netstat -title 'Network Status' -e netstat -c&quot;</dt> 
<dd>Command to run on Net status.</dd> 
<dt><b>NetStatusClassHint</b>=&quot;netstat.XTerm&quot;</dt> 
<dd><b>WM_CLASS</b> to allow <b>runonce</b> for <b>NetStatusCommand</b>.</dd> 
<dt><b>AddressBarCommand</b>=&quot;&quot;</dt> 
<dd>Command to run for address bar entries.</dd> 
<dt><b>InputIgnorePrefix</b>=&quot;nohup|(nice[[:space:]]+-n[[:space:]]*[[:digit:]]+)|sudo|(LANG|LC_[[:alnum:]]]*)(=|=[^[:space:]]+)&quot;</dt> 
<dd>Regular expression (POSIX Extended flavor) which marks the begin of a command line in command input fields. Such prefixes are ignored while the auto-completion action is performed, typically for commands acting as pass-through wrapper, executing the specified command.</dd>
</dl> <h3>WINDOW MENUS</h3>
<dl> 
<dt><b>WinMenuItems</b>=&quot;rmsnxfhualytiecw&quot;</dt> 
<dd>Items supported in menu window (rmsnxfhualytieckw)</dd> 
<dt><b>RolloverButtonsSupported</b>=0</dt> 
<dd>Does it support the 'O' title bar button images (for mouse rollover).</dd> 
<dt><b>ShowMenuButtonIcon</b>=1 # 0/1</dt> 
<dd>Show application icon over menu button</dd>
</dl> <h3>THEME SETTINGS</h3>
<p>The following sections show settings that can be set in theme files. They can also be set in the <i>preferences</i> file, but themes will override the values set there. To override the theme values, the settings should be set in <i>prefoverrides</i> file: see <b>icewm-prefoverrides</b>(5). Default values are shown following the equal sign.</p>
<p><i>THEME DESCRIPTION</i></p>
<dl> 
<dt><b>ThemeAuthor</b>=&quot;&quot;</dt> 
<dd>Theme author, e-mail address, credits.</dd> 
<dt><b>ThemeDescription</b>=&quot;&quot;</dt> 
<dd>Description of the theme, credits.</dd> 
<dt><b>Look</b>=&quot;nice&quot;</dt> 
<dd>Choose a theme look from one of: &quot;win95&quot;, &quot;motif&quot;, &quot;warp3&quot;, &quot;warp4&quot;, &quot;nice&quot;, &quot;metal2&quot;, &quot;gtk2&quot;, and some others.</dd> 
<dt><b>Gradients</b>=&quot;&quot;</dt> 
<dd>List of gradient pixmaps in the current theme.</dd>
</dl>
<p><i>THEME BORDERS, ICONS, MARGINS AND BUTTONS</i></p>
<dl> 
<dt><b>BorderSizeX</b>=6 [0-128]</dt> 
<dd>Horizontal window border.</dd> 
<dt><b>BorderSizeY</b>=6 [0-128]</dt> 
<dd>Vertical window border.</dd> 
<dt><b>DlgBorderSizeX</b>=2 [0-128]</dt> 
<dd>Horizontal dialog window border.</dd> 
<dt><b>DlgBorderSizeY</b>=2 [0-128]</dt> 
<dd>Vertical dialog window border.</dd> 
<dt><b>CornerSizeX</b>=24 [0-64]</dt> 
<dd>Resize corner width.</dd> 
<dt><b>CornerSizeY</b>=24 [0-64]</dt> 
<dd>Resize corner height.</dd> 
<dt><b>TitleBarHeight</b>=20 [0-128]</dt> 
<dd>Title bar height.</dd> 
<dt><b>TitleBarJustify</b>=0 [0-100]</dt> 
<dd>Justification of the window title.</dd> 
<dt><b>TitleBarHorzOffset</b>=0 [-128-128]</dt> 
<dd>Horizontal offset for the window title text.</dd> 
<dt><b>TitleBarVertOffset</b>=0 [-128-128]</dt> 
<dd>Vertical offset for the window title text.</dd> 
<dt><b>MenuButtonIconVertOffset</b>=0 [-128-128]</dt> 
<dd>Vertical offset for the menu button icon.</dd> 
<dt><b>ScrollBarX</b>=16 [0-64]</dt> 
<dd>Scrollbar width.</dd> 
<dt><b>ScrollBarY</b>=16 [0-64]</dt> 
<dd>Scrollbar (button) height.</dd> 
<dt><b>MenuIconSize</b>=16 [8-128]</dt> 
<dd>Menu icon size.</dd> 
<dt><b>SmallIconSize</b>=16 [8-128]</dt> 
<dd>Dimension of the small icons.</dd> 
<dt><b>LargeIconSize</b>=32 [8-128]</dt> 
<dd>Dimension of the large icons.</dd> 
<dt><b>HugeIconSize</b>=48 [8-128]</dt> 
<dd>Dimension of the large icons.</dd> 
<dt><b>QuickSwitchHorzMargin</b>=3 [0-64]</dt> 
<dd>Horizontal margin of the quickswitch window.</dd> 
<dt><b>QuickSwitchVertMargin</b>=3 [0-64]</dt> 
<dd>Vertical margin of the quickswitch window.</dd> 
<dt><b>QuickSwitchIconMargin</b>=4 [0-64]</dt> 
<dd>Vertical margin in the quickswitch window.</dd> 
<dt><b>QuickSwitchIconBorder</b>=2 [0-64]</dt> 
<dd>Distance between the active icon and it's border.</dd> 
<dt><b>QuickSwitchSeparatorSize</b>=6 [0-64]</dt> 
<dd>Height of the separator between (all reachable) icons and text, 0 to avoid it.</dd> 
<dt><b>TitleButtonsLeft</b>=&quot;s&quot;</dt> 
<dd>Titlebar buttons from left to right (x=close, m=max, i=min, h=hide, r=rollup, s=sysmenu, d=depth).</dd> 
<dt><b>TitleButtonsRight</b>=&quot;xmir&quot;</dt> 
<dd>Titlebar buttons from right to left (x=close, m=max, i=min, h=hide, r=rollup, s=sysmenu, d=depth).</dd> 
<dt><b>TitleButtonsSupported</b>=&quot;xmis&quot;</dt> 
<dd>Titlebar buttons supported by theme (x,m,i,r,h,s,d).</dd> 
<dt><b>TitleBarCentered</b>=0 # 0/1</dt> 
<dd>Draw window title centered (obsoleted by TitleBarJustify).</dd> 
<dt><b>TitleBarJoinLeft</b>=0 # 0/1</dt> 
<dd>Join title*S and title*T.</dd> 
<dt><b>TitleBarJoinRight</b>=0 # 0/1</dt> 
<dd>Join title*T and title*B.</dd> 
<dt><b>TaskBarClockLeds</b>=0 # 0/1</dt> 
<dd>Task bar clock/battery monitor uses nice pixmap LCD display (but then it doesn't display correctly in many languages anymore, e.g., for Japanese and Korean it works only when a real font is used and not the LCD pixmaps.)</dd> 
<dt><b>TaskBarGraphHeight</b>=20 [16-1000]</dt> 
<dd>Height of taskbar monitoring applets.</dd> 
<dt><b>TaskbuttonIconOffset</b>=0 # [0-16]</dt> 
<dd>Width of taskbutton side icons.</dd> 
<dt><b>TrayIconMaxWidth</b>=32 # [16-128]</dt> 
<dd>Maximum scaled width of tray icons.</dd> 
<dt><b>TrayIconMaxHeight</b>=24 # [16-128]</dt> 
<dd>Maximum scaled height of tray icons.</dd> 
<dt><b>TrayDrawBevel</b>=0 # 0/1</dt> 
<dd>Surround the tray with plastic border.</dd>
</dl>
<p><i>THEME FONTS</i></p>
<dl> 
<dt><b>TitleFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>TitleFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the title bar font.</dd> 
<dt><b>MenuFontName</b>=&quot;-*-sans-bold-r-*-*-*-100-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>MenuFontNameXft</b>=&quot;sans-serif:size=10:bold&quot;</dt> 
<dd>Name of the menu font.</dd> 
<dt><b>StatusFontName</b>=&quot;-*-monospace-bold-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>StatusFontNameXft</b>=&quot;monospace:size=12:bold&quot;</dt> 
<dd>Name of the status display font.</dd> 
<dt><b>QuickSwitchFontName</b>=&quot;-*-monospace-bold-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>QuickSwitchFontNameXft</b>=&quot;monospace:size=12:bold&quot;</dt> 
<dd>Name of the font for Alt+Tab switcher window.</dd> 
<dt><b>NormalButtonFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>NormalButtonFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the normal button font.</dd> 
<dt><b>ActiveButtonFontName</b>=&quot;-*-sans-bold-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ActiveButtonFontNameXft</b>=&quot;sans-serif:size=12:bold&quot;</dt> 
<dd>Name of the active button font.</dd> 
<dt><b>NormalTaskBarFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>NormalTaskBarFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the normal task bar item font.</dd> 
<dt><b>ActiveTaskBarFontName</b>=&quot;-*-sans-bold-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ActiveTaskBarFontNameXft</b>=&quot;sans-serif:size=12:bold&quot;</dt> 
<dd>Name of the active task bar item font.</dd> 
<dt><b>ToolButtonFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ToolButtonFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the tool button font (fallback: NormalButtonFontName).</dd> 
<dt><b>NormalWorkspaceFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>NormalWorkspaceFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the normal workspace button font (fallback: NormalButtonFontName).</dd> 
<dt><b>ActiveWorkspaceFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ActiveWorkspaceFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the active workspace button font (fallback: ActiveButtonFontName).</dd> 
<dt><b>MinimizedWindowFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>MinimizedWindowFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the mini-window font.</dd> 
<dt><b>ListBoxFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ListBoxFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the window list font.</dd> 
<dt><b>ToolTipFontName</b>=&quot;-*-sans-medium-r-*-*-*-120-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ToolTipFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the tool tip font.</dd> 
<dt><b>ClockFontName</b>=&quot;-*-monospace-medium-r-*-*-*-140-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ClockFontNameXft</b>=&quot;monospace:size=12&quot;</dt> 
<dd>Name of the task bar clock font.</dd> 
<dt><b>TempFontName</b>=&quot;-*-monospace-medium-r-*-*-*-140-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>TempFontNameXft</b>=&quot;monospace:size=12&quot;</dt> 
<dd>Name of the task bar temperature font.</dd> 
<dt><b>ApmFontName</b>=&quot;-*-monospace-medium-r-*-*-*-140-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>ApmFontNameXft</b>=&quot;monospace:size=12&quot;</dt> 
<dd>Name of the task bar battery font.</dd> 
<dt><b>InputFontName</b>=&quot;-*-monospace-medium-r-*-*-*-140-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>InputFontNameXft</b>=&quot;monospace:size=12&quot;</dt> 
<dd>Name of the input field font.</dd> 
<dt><b>LabelFontName</b>=&quot;-*-sans-medium-r-*-*-*-140-*-*-*-*-*-*&quot;</dt> 
 
<dt><b>LabelFontNameXft</b>=&quot;sans-serif:size=12&quot;</dt> 
<dd>Name of the label font.</dd>
</dl>
<p><i>THEME COLORS</i></p>
<dl> 
<dt><b>ColorDialog</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of dialog windows.</dd> 
<dt><b>ColorNormalBorder</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Border of inactive windows.</dd> 
<dt><b>ColorActiveBorder</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Border of active windows.</dd> 
<dt><b>ColorNormalButton</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of regular buttons.</dd> 
<dt><b>ColorNormalButtonText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of regular buttons.</dd> 
<dt><b>ColorActiveButton</b> = &quot;rgb:E0/E0/E0&quot;</dt> 
<dd>Background of pressed buttons.</dd> 
<dt><b>ColorActiveButtonText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of pressed buttons.</dd> 
<dt><b>ColorNormalTitleButton</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of titlebar buttons.</dd> 
<dt><b>ColorNormalTitleButtonText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of titlebar buttons.</dd> 
<dt><b>ColorToolButton</b> = &quot;&quot;</dt> 
<dd>Background of toolbar buttons, ColorNormalButton is used if empty.</dd> 
<dt><b>ColorToolButtonText</b> = &quot;&quot;</dt> 
<dd>Text color of toolbar buttons, ColorNormalButtonText is used if empty.</dd> 
<dt><b>ColorNormalWorkspaceButton</b> = &quot;&quot;</dt> 
<dd>Background of workspace buttons, ColorNormalButton is used if empty.</dd> 
<dt><b>ColorNormalWorkspaceButtonText</b> = &quot;&quot;</dt> 
<dd>Text color of workspace buttons, ColorNormalButtonText is used if empty.</dd> 
<dt><b>ColorActiveWorkspaceButton</b> = &quot;&quot;</dt> 
<dd>Background of the active workspace button, ColorActiveButton is used if empty.</dd> 
<dt><b>ColorActiveWorkspaceButtonText</b> = &quot;&quot;</dt> 
<dd>Text color of the active workspace button, ColorActiveButtonText is used if empty.</dd> 
<dt><b>ColorNormalTitleBar</b> = &quot;rgb:80/80/80&quot;</dt> 
<dd>Background of the titlebar of regular windows.</dd> 
<dt><b>ColorNormalTitleBarText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of the titlebar of regular windows.</dd> 
<dt><b>ColorNormalTitleBarShadow</b> = &quot;&quot;</dt> 
<dd>Text shadow of the titlebar of regular windows.</dd> 
<dt><b>ColorActiveTitleBar</b> = &quot;rgb:00/00/A0&quot;</dt> 
<dd>Background of the titlebar of active windows.</dd> 
<dt><b>ColorActiveTitleBarText</b> = &quot;rgb:FF/FF/FF&quot;</dt> 
<dd>Text color of the titlebar of active windows.</dd> 
<dt><b>ColorActiveTitleBarShadow</b> = &quot;&quot;</dt> 
<dd>Text shadow of the titlebar of active windows.</dd> 
<dt><b>ColorNormalMinimizedWindow</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background for mini icons of regular windows.</dd> 
<dt><b>ColorNormalMinimizedWindowText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color for mini icons of regular windows.</dd> 
<dt><b>ColorActiveMinimizedWindow</b> = &quot;rgb:E0/E0/E0&quot;</dt> 
<dd>Background for mini icons of active windows.</dd> 
<dt><b>ColorActiveMinimizedWindowText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color for mini icons of active windows.</dd> 
<dt><b>ColorNormalMenu</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of pop-up menus.</dd> 
<dt><b>ColorNormalMenuItemText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of regular menu items.</dd> 
<dt><b>ColorActiveMenuItem</b> = &quot;rgb:A0/A0/A0&quot;</dt> 
<dd>Background of selected menu item, leave empty to force transparency.</dd> 
<dt><b>ColorActiveMenuItemText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of selected menu items.</dd> 
<dt><b>ColorDisabledMenuItemText</b> = &quot;rgb:80/80/80&quot;</dt> 
<dd>Text color of disabled menu items.</dd> 
<dt><b>ColorDisabledMenuItemShadow</b> = &quot;&quot;</dt> 
<dd>Shadow of regular menu items.</dd> 
<dt><b>ColorMoveSizeStatus</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of move/resize status window.</dd> 
<dt><b>ColorMoveSizeStatusText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of move/resize status window.</dd> 
<dt><b>ColorQuickSwitch</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of the quick switch window.</dd> 
<dt><b>ColorQuickSwitchText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color in the quick switch window.</dd> 
<dt><b>ColorQuickSwitchActive</b> = &quot;&quot;</dt> 
<dd>Rectangle around the active icon in the quick switch window.</dd> 
<dt><b>ColorQuickSwitchBorder</b> = &quot;&quot;</dt> 
<dd>The color for the quick switch border. When empty, a one pixel wide elevation border will be drawn, based on the quick switch background.</dd> 
<dt><b>ColorDefaultTaskBar</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of the taskbar.</dd> 
<dt><b>ColorNormalTaskBarApp</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background for task buttons of regular windows.</dd> 
<dt><b>ColorNormalTaskBarAppText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color for task buttons of regular windows.</dd> 
<dt><b>ColorActiveTaskBarApp</b> = &quot;rgb:E0/E0/E0&quot;</dt> 
<dd>Background for task buttons of the active window.</dd> 
<dt><b>ColorActiveTaskBarAppText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color for task buttons of the active window.</dd> 
<dt><b>ColorMinimizedTaskBarApp</b> = &quot;rgb:A0/A0/A0&quot;</dt> 
<dd>Background for task buttons of minimized windows.</dd> 
<dt><b>ColorMinimizedTaskBarAppText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color for task buttons of minimized windows.</dd> 
<dt><b>ColorInvisibleTaskBarApp</b> = &quot;rgb:80/80/80&quot;</dt> 
<dd>Background for task buttons of windows on other workspaces.</dd> 
<dt><b>ColorInvisibleTaskBarAppText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color for task buttons of windows on other workspaces.</dd> 
<dt><b>ColorScrollBar</b> = &quot;rgb:A0/A0/A0&quot;</dt> 
<dd>Scrollbar background (sliding area).</dd> 
<dt><b>ColorScrollBarSlider</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of the slider button in scrollbars.</dd> 
<dt><b>ColorScrollBarButton</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of the arrow buttons in scrollbars.</dd> 
<dt><b>ColorScrollBarArrow</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of the arrow buttons in scrollbars (obsolete).</dd> 
<dt><b>ColorScrollBarButtonArrow</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Color of active arrows on scrollbar buttons.</dd> 
<dt><b>ColorScrollBarInactiveArrow</b> = &quot;rgb:80/80/80&quot;</dt> 
<dd>Color of inactive arrows on scrollbar buttons.</dd> 
<dt><b>ColorListBox</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of listboxes.</dd> 
<dt><b>ColorListBoxText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color in listboxes.</dd> 
<dt><b>ColorListBoxSelection</b> = &quot;rgb:80/80/80&quot;</dt> 
<dd>Background of selected listbox items.</dd> 
<dt><b>ColorListBoxSelectionText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of selected listbox items.</dd> 
<dt><b>ColorToolTip</b> = &quot;rgb:E0/E0/00&quot;</dt> 
<dd>Background of tooltips.</dd> 
<dt><b>ColorToolTipText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of tooltips.</dd> 
<dt><b>ColorLabel</b> = &quot;rgb:C0/C0/C0&quot;</dt> 
<dd>Background of labels, leave empty to force transparency.</dd> 
<dt><b>ColorLabelText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of labels.</dd> 
<dt><b>ColorInput</b> = &quot;rgb:FF/FF/FF&quot;</dt> 
<dd>Background of text entry fields (e.g., the addressbar).</dd> 
<dt><b>ColorInputText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Text color of text entry fields (e.g., the addressbar).</dd> 
<dt><b>ColorInputSelection</b> = &quot;rgb:80/80/80&quot;</dt> 
<dd>Background of selected text in an entry field.</dd> 
<dt><b>ColorInputSelectionText</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Selected text in an entry field.</dd> 
<dt><b>ColorClock</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Background of non-LCD clock, leave empty to force transparency.</dd> 
<dt><b>ColorClockText</b> = &quot;rgb:00/FF/00&quot;</dt> 
<dd>Text color of non-LCD clock.</dd> 
<dt><b>ColorKeyboardLayoutText</b> = &quot;&quot;</dt> 
<dd>Color of keyboard layout indicator.</dd> 
<dt><b>ColorApm</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Background of battery monitor, leave empty to force transparency.</dd> 
<dt><b>ColorApmText</b> = &quot;rgb:00/FF/00&quot;</dt> 
<dd>Text color of battery monitor.</dd> 
<dt><b>ColorApmBattery</b> = &quot;rgb:FF/FF/00&quot;</dt> 
<dd>Color of battery monitor when discharging.</dd> 
<dt><b>ColorApmLine</b> = &quot;rgb:00/FF/00&quot;</dt> 
<dd>Color of battery monitor when charging.</dd> 
<dt><b>ColorApmGraphBg</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Background color for graph mode.</dd> 
<dt><b>ColorCPUStatusUser</b> = &quot;rgb:00/FF/00&quot;</dt> 
<dd>User load on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusSystem</b> = &quot;rgb:FF/00/00&quot;</dt> 
<dd>System load on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusInterrupts</b> = &quot;rgb:FF/FF/00&quot;</dt> 
<dd>Interrupts on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusIoWait</b> = &quot;rgb:60/00/60&quot;</dt> 
<dd>IO Wait on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusSoftIrq</b> = &quot;rgb:00/FF/FF&quot;</dt> 
<dd>Soft Interrupts on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusNice</b> = &quot;rgb:00/00/FF&quot;</dt> 
<dd>Nice load on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusIdle</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Idle (non) load on the CPU monitor, leave empty to force transparency.</dd> 
<dt><b>ColorCPUStatusSteal</b> = &quot;rgb:FF/8A/91&quot;</dt> 
<dd>Involuntary Wait on the CPU monitor.</dd> 
<dt><b>ColorCPUStatusTemp</b> = &quot;rgb:60/60/C0&quot;</dt> 
<dd>Temperature of the CPU.</dd> 
<dt><b>ColorMEMStatusUser</b> = &quot;rgb:40/40/80&quot;</dt> 
<dd>User program usage in the memory monitor.</dd> 
<dt><b>ColorMEMStatusBuffers</b> = &quot;rgb:60/60/C0&quot;</dt> 
<dd>OS buffers usage in the memory monitor.</dd> 
<dt><b>ColorMEMStatusCached</b> = &quot;rgb:80/80/FF&quot;</dt> 
<dd>OS cached usage in the memory monitor.</dd> 
<dt><b>ColorMEMStatusFree</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Free memory in the memory monitor.</dd> 
<dt><b>ColorNetSend</b> = &quot;rgb:FF/FF/00&quot;</dt> 
<dd>Outgoing load on the network monitor.</dd> 
<dt><b>ColorNetReceive</b> = &quot;rgb:FF/00/FF&quot;</dt> 
<dd>Incoming load on the network monitor.</dd> 
<dt><b>ColorNetIdle</b> = &quot;rgb:00/00/00&quot;</dt> 
<dd>Idle (non) load on the network monitor, leave empty to force transparency.</dd>
</dl>
<p><i>DESKTOP BACKGROUND</i></p>
<p>The following themeable preferences are read by <b><a href="/docs/linux/man/1-icewmbg/">icewmbg</a></b>(1):</p>
<dl> 
<dt><b>DesktopBackgroundCenter</b>=0 0/1</dt> 
<dd>Display desktop background centered and not tiled.</dd> 
<dt><b>DesktopBackgroundScaled</b>=0 0/1</dt> 
<dd>Resize desktop background to full screen.</dd> 
<dt><b>DesktopBackgroundColor</b>=&quot;&quot;</dt> 
<dd>A comma-separated list of zero or more desktop background colors.</dd> 
<dt><b>DesktopBackgroundImage</b>=&quot;&quot;</dt> 
<dd>A comma-separated list of zero or more desktop background images. Each image may be a path with a <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) pattern, or start with a tilde or environment variable.</dd> 
<dt><b>ShuffleBackgroundImages</b>=0 0/1</dt> 
<dd>Choose a random selection from the list of background images.</dd> 
<dt><b>SupportSemitransparency</b>=1 0/1</dt> 
<dd>Support for semitransparent terminals like Eterm or gnome-terminal.</dd> 
<dt><b>DesktopTransparencyColor</b>=&quot;&quot;</dt> 
<dd>Color(s) to announce for semitransparent windows.</dd> 
<dt><b>DesktopTransparencyImage</b>=&quot;&quot;</dt> 
<dd>Image(s) to announce for semitransparent windows. This is a list similar to <b>DesktopBackgroundImage</b>.</dd> 
<dt><b>DesktopBackgroundMultihead</b>=0 0/1</dt> 
<dd>Paint the background image over all multihead monitors combined.</dd> 
<dt><b>CycleBackgroundsPeriod</b>=0</dt> 
<dd>Seconds between cycling over all background images, default zero is off.</dd>
</dl> <h3>EXAMPLES</h3>
<pre>    Alpha=1
    Splash=&quot;IceWM.jpg&quot;
    LimitSize=0
    LimitPosition=0
    LimitByDockLayer=1
    QuickSwitchToAllWorkspaces=1
    QuickSwitchHugeIcon=1
    QuickSwitchFillSelection=1
    TaskBarMailboxStatusBeepOnNewMail=1
    TaskBarMailboxStatusCountMessages=1
    TaskBarShowMEMStatus=0
    TaskBarShowCollapseButton=1
    TaskBarWorkspacesLimit=&quot;8&quot;
    ShowProgramsMenu=1
    ShowAddressBar=0
    ToolTipDelay=200
    ToolTipTime=5000
    AutoHideDelay=900
    AutoShowDelay=100
    EdgeResistance=3
    KeySysWinMenu=&quot;&quot;
    KeySysWinListMenu=&quot;Shift+Ctrl+Esc&quot;
</pre>
<p>The above example shows how to tell <b>icewm</b> to not bind a specific key: <i>KeySysWinMenu</i> in this case.</p> <h3>FILES</h3>
<p>Locations for the <i>preferences</i> file are as follows:</p>

<pre> $ICEWM_PRIVCFG/preferences
 $XDG_CONFIG_HOME/icewm/preferences
 $HOME/.icewm/preferences
 /etc/X11/icewm/preferences
 /usr/share/icewm/preferences
</pre>
<p>The locations are searched in the order listed; the first file found is read and the remainder ignored.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b>icewm-prefoverride</b>(5).</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
