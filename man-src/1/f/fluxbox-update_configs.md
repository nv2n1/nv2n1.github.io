---
title: "fluxbox-update_configs(1)"
name: "fluxbox-update_configs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fluxbox-update_configs/"
description: "fluxbox – A lightweight window manager for the X Windowing System"
---

<p>fluxbox – A lightweight window manager for the X Windowing System</p> <h2>SYNOPSIS</h2>
<p>fluxbox [-rc rcfile] [-no-slit] [-no-toolbar] [-log logfile] [-display display] [-screen all|scr,scr...] [-verbose] [-sync]</p><p>fluxbox [-v | -version] | [-h | -help] | [-i | -info] | [-list-commands]</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> is a window manager. As such it provides configurable window decorations, a root menu to launch applications and a toolbar that shows the current workspace name, a set of application names and the current time. There is also a workspace menu to add or remove workspaces.</p>
<p>Fluxbox can iconify (or minimize) windows to the toolbar One click and they reappear. A double-click on the titlebar of the window will <i>shade</i> it; i.e. the window will disappear, and only the titlebar will remain visible.</p>
<p>There are also two areas commonly used by small applets: the ‘slit’ can be used to dock small applications; e.g. most of the “bbtools” and “Window Maker dockapps” can use the slit, and the ‘systray’ which lives in the toolbar supports standard system tray icons provided by some applications.</p>
<p>Fluxbox uses its own graphics class to render its images on the fly. By using style files, you can determine in great detail how your desktop looks. fluxbox styles are compatible with those of Blackbox 0.65 or earlier versions, so users migrating can still use their current favourite themes.</p>
<p>Most of the default keyboard and mouse button actions mentioned in this manual can be changed and configured in the ‘keys’ file. This powerful configuration file can also be used to automate almost any action you may want to perform, from launching applications to moving windows around the screen. See <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> for details.</p>
<p>Fluxbox can also remember certain attributes of individual application windows and restore these settings the next time the window opens. See the <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b> for details.</p>
<p>Fluxbox supports the majority of the Extended Window Manager Hints (EWMH) specification, as well as numerous other Window Hinting standards. This allows all compliant window managers to provide a common interface to standard features used by applications and desktop utilities.</p> <h2>OPTIONS</h2>
<p><b>-display</b> <i>display</i></p>
<p>Start fluxbox on the specified display. Programs started by fluxbox will share the DISPLAY environment variable also.</p>
<p><b>-h</b>, <b>-help</b></p>
<p>Display command line options.</p>
<p><b>-i</b>, <b>-info</b></p>
<p>Display useful information concerning the defaults and compiled-in options.</p>
<p><b>-log</b> <i>logfile</i></p>
<p>Starting fluxbox with this option will designate a file in which you want to log events to.</p>
<p><b>-no-slit</b></p>
<p>Do not use the container for DockApps (aka the Slit)</p>
<p><b>-no-toolbar</b></p>
<p>Do not use the toolbar</p>
<p><b>-rc</b> <i>rcfile</i></p>
<p>Use a different config file other than the default <b>~/.fluxbox/init</b>.</p>
<p><b>-v</b>, <b>-version</b></p>
<p>The version of fluxbox installed.</p>
<p><b>-screen</b> all|<i>scr</i>,<i>scr</i>...</p>
<p>Run on specified screens only or all (by default).</p>
<p><b>-verbose</b></p>
<p>Print more information in process.</p>
<p><b>-sync</b></p>
<p>Synchronize with the X server for debugging.</p>
<p><b>-list-commands</b></p>
<p>Lists all available internal commands.</p> <h2>STARTING FLUXBOX</h2>
<p><b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> comes with a program called <b><a href="/docs/linux/man/1-startfluxbox/">startfluxbox</a>(1)</b> usually located wherever you installed fluxbox. This script provides you with many options and variables that can be set when starting fluxbox. To actually call fluxbox and begin using it, you should place “exec startfluxbox” in your <b>~/.xinitrc</b> as the last executed command. This is assuming that the location of <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> and <b><a href="/docs/linux/man/1-startfluxbox/">startfluxbox</a>(1)</b> are in your shell’s $PATH. Also note that you may need to create the <b>~/.xinitrc</b> file or your setup may use <b>~/.xsession</b> instead, depending on your X setup. Some X login managers like <b>gdm(1)</b> or <b>kdm(1)</b> may simply provide a “Fluxbox” session for you without having to alter any settings.</p>
<p>By using fluxbox -i you’ll see the defaults used by <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b>. These are what fluxbox looks for upon startup. In the list of “Defaults:” you’ll see a menu file location, this is where you can provide a system-wide menu file for your users.</p>
<p>On exit or restart, fluxbox will save user defaults in the file <b>~/.fluxbox/init</b>. Resources in this file can also be edited by hand, see the <b>RESOURCES</b> section for more details. <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> also has many tools to edit these; look through the main menu once fluxbox has started to find different ways of managing your session.</p> <h2>USING FLUXBOX</h2>
<p>When using fluxbox for the first time, users who are more accustomed to full desktop environments such as KDE or Gnome may be a little surprised by the minimal screen content. fluxbox is designed to be fast and powerful, so it may take a bit of getting used to — however, the rewards are worthwhile.</p>
<p>In this section, we’ll give a quick summary of the common things. However, we recommend that you consult the referenced sections of this manual to further develop your understanding of what you can do with fluxbox.</p> <h3>Root Window (Main)</h3>
<p>Looking at the fluxbox desktop immediately after startup you’ll generally see only one thing: the toolbar. If you right-click (mouse button 3) somewhere on the desktop, you can access the Root Menu. A middle-click (mouse button 2) on the desktop shows you the Workspace Menu.</p> <h3>Root Menu and Workspace Menu</h3>
<p>From the RootMenu you can launch applications and configure fluxbox. The WorkspaceMenu shows all windows and on which workspaces they are. See section <b>MENUS</b> on how to customize these menus.</p> <h3>Toolbar</h3>
<p>The toolbar contains any combination of the following tools, by default in this order:</p>

<p>•<b>Workspace Name</b>: Name of the current visible workspace</p>

<p>•<b>Workspace Arrows</b>: Previous/Next Workspace</p>

<p>•<b>Iconbar</b>: List of windows managed by fluxbox</p>

<p>•<b>Window Arrows</b>: Previous/Next Application Window</p>

<p>•<b>System Tray</b>: Area for applets</p>

<p>•<b>Clock</b>: Date and Time</p>
<p>The contents and behavior of the toolbar can be configured, see the <b>TOOLBAR</b> section for details.</p> <h3>Slit</h3>
<p>Initially you won’t be able to see the slit. It is there, but it isn’t being used yet, which confuses some people initially. Think of it as a dock where you can place smaller programs. If you’ve looked at any screenshots on the official fluxbox web site, you will have noticed some small programs on the edge of some of the screens. These were more than likely docked programs in the slit. To learn more about the slit, we have an entire <b>SLIT</b> section below that goes into detail about the options you have.</p> <h3>Layers</h3>
<p>fluxbox manages the following layers (from highest to lowest):</p>

<p>•Above Dock</p>

<p>•Dock</p>

<p>•Top</p>

<p>•Normal</p>

<p>•Bottom</p>

<p>•Desktop</p>
<p>Windows on a higher layer will always appear above those on a lower one. These layers can be used on application windows, the slit or the toolbar. You can assign applications to a certain layer by specifying it in the ‘apps’ file or through the WindowMenu. We discuss the ‘apps’ file in <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b>. We discuss the WindowMenu in the <b>MENUS</b> section. We discuss layers in more detail in the <b>LAYERS</b> section.</p> <h3>Focus Model</h3>
<p>The window that has the focus is the one that receives key and mouse events. The focus model is selectable via the Configuration menu located in the root menu. We’ll discuss the different types of focus below in the <b>FOCUS MODEL</b> section.</p> <h3>Windows</h3>
<p>A left-click (mouse button 1) on any part of the window’s border will raise it. Dragging then moves the window to another part of the desktop. A right click and drag on the border resizes the window. Dragging the resize grips at the left and right bottom corners also will resize the window. Middle clicking on a border or titlebar will immediately lower the window. Right clicking on the titlebar opens the Window menu. The commands unique to this menu are discussed in detail in the <b>Window Menu</b> section.</p> <h3>Tabs</h3>
<p>fluxbox allows windows to be ‘grouped’ by middle clicking and holding on a window’s tab and dragging it onto another window. This ‘tabbing’ allows you to put multiple applications in one location on the desktop and do several operations (for example, moving or resizing) to all windows in the group. By default, tabs are located just above the window, but they may be embedded in the titlebar or moved to other locations on the outside of the window. Configuration is discussed in TAB OPTIONS section.</p>
<p>You can also set up automatic grouping using the ‘apps’ file. See <b>GROUP SECTIONS</b> in <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b> for details.</p> <h3>Key Bindings</h3>
<p>There are a number of key bindings set up by default, which can be configured and extended to just about anything you can imagine with the keyboard. See <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> for details on how to do this.</p>
<p>The default bindings set up by fluxbox are as follows:</p>
<p>Mouse clicks on the empty desktop:</p>

<p>•<b>Left-click</b> (Button 1): hides all fluxbox menus</p>

<p>•<b>Middle-click</b> (Button 2): shows the Workspace Menu</p>

<p>•<b>Right-click</b> (Button 3): shows the Root Menu</p>

<p>•<b>Scroll wheel</b> (Buttons 4 and 5): jump to the previous/next workspace</p>
<p>Mouse gestures on a window:</p>

<p>•<b>ALT+Drag Left-click</b> anywhere on a window moves the window.</p>

<p>•<b>ALT+Drag Right-click</b> anywhere on a window resizes the window.</p>

<p>•<b>ALT+Middle-click</b> anywhere on a window lowers the current window.</p>
<p>Mouse gestures on a window’s titlebar:</p>

<p>•<b>CTRL+Drag Left-click</b> on a window’s titlebar lets you drag to attach the window to another’s tab group</p>

<p>•<b>Double Left-click</b> on a window’s titlebar shades the window</p>

<p>•<b>Middle-click</b> on a window’s titlebar lowers the window</p>

<p>•<b>Right-click</b> on a window’s titlebar pops up the <b>Window Menu</b></p>
<p>Mouse gestures on the toolbar:</p>

<p>•<b>Scroll wheel</b> on the toolbar cycles through windows</p>
<p>Keyboard bindings:</p>

<p>•<b>ALT+Tab</b> / <b>ALT+Shift+Tab</b>: Cycle through windows</p>

<p>•<b>WIN+Tab</b> / <b>WIN+Shift+Tab</b>: Cycle through tabs</p>

<p>•<b>WIN+1</b> - <b>WIN+9</b>: Select the 1st → 9th tab in the current window</p>

<p>•<b>ALT+F1</b>: Run <b><a href="/docs/linux/man/1-xterm/">xterm</a>(1)</b> to open a new terminal</p>

<p>•<b>ALT+F2</b>: Run <b><a href="/docs/linux/man/1-fbrun/">fbrun</a>(1)</b> for a small “run program” dialog</p>

<p>•<b>ALT+F4</b>: Close the current window</p>

<p>•<b>ALT+F5</b>: Kill the current window (like <b><a href="/docs/linux/man/1-xkill/">xkill</a>(1)</b>)</p>

<p>•<b>ALT+F9</b>: Minimize (iconify) the current window</p>

<p>•<b>ALT+F10</b>: Maximize the current window</p>

<p>•<b>ALT+F11</b>: Full-screen the current window</p>

<p>•<b>ALT+Space</b>: Open the <b>Window Menu</b></p>

<p>•<b>CTRL+ALT+Del</b>: Exit fluxbox (log out)</p>

<p>•<b>CTRL+ALT+Left</b> / <b>CTRL+ALT+Right</b>: Go to the previous/next workspace</p>

<p>•<b>WIN+Left</b> / <b>WIN+Right</b>: Send the current window to the previous/next workspace, but remain on this workspace</p>

<p>•<b>CTRL+WIN+Left</b> / <b>CTRL+WIN+Right</b>: Take the current window to the previous/next workspace, and switch to that workspace</p>

<p>•<b>CTRL+F1</b> - <b>CTRL+F12</b>: Switch to the 1st → 12th workspace</p>

<p>•<b>WIN+F1</b> - <b>WIN+F12</b>: Send the current window to a specific workspace</p>

<p>•<b>CTRL+WIN+F1</b> - <b>CTRL+WIN+F12</b>: Take the current window to a specific workspace</p> <h2>MENUS</h2>
<p>fluxbox provides a popup menu facility that is used by a few different types of native menus.</p>
<p>When a menu is open, you can click on items with the mouse to activate them. Some special menu items react slightly differently depending on the mouse button you use, but normally you will want to use a left-click (button 1).</p>
<p>You can also use the the keyboard arrow key to navigate, or even type the first few letters of the item’s label to select it, and “enter” to activate the item.</p>
<p>Normally activating a menu item should close the menu. You can also right-click the title are of a menu or press “esc” to close it without activating an item.</p> <h3>Root Menu</h3>
<p>The root menu is where you can launch commonly-used applications and change different aspects of fluxbox by simply clicking on a menu item. By default it is opened by a right-click on the empty area of the desktop.</p>
<p>The contents of this menu can be configured, see <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b> for details.</p>
<p>The default menu, which is created by the “fluxbox-generate_menu” command, contains menus for installed applications, as well as a special “Fluxbox menu” item with the items detailed below:</p>
<p><b>Configure</b></p>
<p>The next level under this menu is where you can set certain resources and really begin to customize the look and feel of your desktop. See the <b>Configure Menu</b> section below for more details.</p>
<p><b>System Styles</b></p>
<p>This is where the standard styles are listed. You can select one of these by clicking on it, and it will be applied immediately. System styles are located in <b>/usr/local/share/fluxbox/styles/</b> upon a default install. Remember that you can confirm this with fluxbox -i.</p><p><b>User Styles</b></p>
<p>This is where your custom styles are listed. It will list any styles from <b>~/.fluxbox/styles/</b>, which may be styles you grab from the Internet, or your own custom styles, provided you follow the standards described in <b><a href="/docs/linux/man/5-fluxbox-style/">fluxbox-style</a>(5)</b>.</p>
<p><b>Workspace List</b></p>
<p>This is the same as the <b>Workspace Menu</b> detailed below.</p>
<p><b>Tools</b></p>
<p>Listed here are different tools that you can use. You can rename your workspace, run programs from a command line or regenerate your menu.</p>
<p><b>Window Managers</b></p>
<p>Allows you to switch your window manager. (Only listed if you have other window managers/desktop environments installed.)</p>
<p><b>Lock Screen</b></p>
<p>Locks the screen, if a suitable locking program has been detected.</p>
<p><b>Fluxbox Command</b></p>
<p>A little Commandline will popup where you can enter a fluxbox command. These commands are the same as those detailed in <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b>.</p>
<p><b>Reload config</b></p>
<p>Use this to reload the fluxbox configuration files. You must do this after editing the ‘keys’ file, ‘init’ file, or the current style.</p>
<p><b>Restart</b></p>
<p>Restart the whole darn thing. This starts a completely new fluxbox process, rereads files and redraws all graphical elements. Running applications will remain open, however, and restored to the same workspaces they were previously in once fluxbox returns.</p>
<p><b>Exit</b></p>
<p>Exits fluxbox, which in turn either shuts down the X Window server or returns you to the graphical login screen.</p> <h3>Configuration Menu</h3>
<p>This menu offers the opportunity to set up fluxbox. It contains many options which can be altered manually in the ‘init’ file, but this is an easier and faster way to change the most common settings.</p>
<p>All changes take effect immediately.</p>
<p><b>Focus Model</b></p>
<p>Lets you configure the window focus model. For details, see <b>FOCUS MODEL</b>, below.</p>
<p><b>Maximize Options</b></p>
<p>Lets you configure what happens when you maximize a window. The four options are:</p><p><b>Full Maximization</b>:</p>
<p>Normally, a maximized window will not overlap the toolbar, slit, or any docked windows (like panels). Enabling this option allows maximized windows to be as large as the actual screen resolution.</p>
<p><b>Ignore Resize Increment</b>:</p>
<p>Normally, terminal windows specify a “resize increment” which mean fluxbox will only resize the window to an even multiple of the character size. Enabling this option will ignore this specification when maximizing.</p>
<p><b>Disable Moving</b> / <b>Disable Resizing</b>:</p>
<p>Normally, maximized windows can still be moved and resized. Enabling these options prevents these behaviour.</p> <p><b>Tab Options</b></p>
<p>Lets you configure the properties of tabs. Detailed in <b>TAB OPTIONS</b>, below.</p>
<p><b>Slit</b></p>
<p>This menu can also be found by right-clicking the slit (if visible). Find more information about this menu’s options in the <b>Slit Menu</b> section, below.</p>
<p><b>Toolbar</b></p>
<p>This menu can also be found by right-clicking any non-icon part of the toolbar. Find more information about this menu’s options in the <b>Toolbar Menu</b> section, below.</p>
<p><b>Transparency</b></p>
<p>This sets the default transparency for a focused windows, unfocused window and the menu. Use the left mouse button to decrease and the right mouse button to increase the value. 0 is invisible, 255 is not transparent at all.</p><p>The transparency of individual application windows can be overridden in the ‘apps’ file (<b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b>).</p>
<p>The <b>Force Pseudo Transparency</b> option will force fluxbox to ignore the xcomposite extension and use pseudo-transparency instead of true transparency. Note: When pseudo-transparency is on, the transparency values here only affect titlebars, not window contents.</p> <p><b>Opaque Window Moving</b></p>
<p>If enabled, you will see the window content while dragging it. Otherwise only an outline of the window will be shown.</p>
<p><b>Workspace Warping</b></p>
<p>If enabled, you can drag windows from one workspace to another. The previous workspace is to the left, the next workspace is to the right.</p> <h3>Window Menu</h3>
<p>The Window menu is displayed when you right click on the titlebar of a window.</p>
<p>To customize this menu, see the <b>WINDOW MENU</b> section of <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b>.</p>
<p>By default, this menu contains:</p>
<p><b>Shade</b></p>
<p>Shade the window (display the titlebar only).</p>
<p><b>Stick</b></p>
<p>(Un)Stick window. A ‘stuck’ window will always be displayed on all workspaces.</p>
<p><b>Send To...</b></p>
<p>Send window to another workspace. When you select the workspace with a middle click, fluxbox will send you along with the application to the selected workspace.</p>
<p><b>Maximize</b></p>
<p>(Un)Maximize window. Depending on your toolbar and slit configuration, maximize may cover them. You can use the different mouse buttons for different aspects of maximize function.</p>
<p>•Button 1 (Un)Maximize as normal.</p>

<p>•Button 2 (Un)Maximize window vertically.</p>

<p>•Button 3 (Un)Maximize window horizontally.</p> <p><b>Iconify</b></p>
<p>Iconify (or minimize) a window. The ‘icon’ can be found in the Icons submenu of the workspace menu as well as in the toolbar (if a Toolbar mode showing Icons is selected).</p>
<p><b>Raise</b></p>
<p>Raise the window above all others in the same layer.</p>
<p><b>Lower</b></p>
<p>Lower the window below all others in the same layer.</p>
<p><b>Layer...</b></p>
<p>Change the layer of this window. See <b>LAYERS</b> for more details.</p>
<p><b>Transparency</b></p>
<p>Change this window’s transparency, overriding the defaults from the <b>Configuration Menu</b>.</p>
<p><b>Remember...</b></p>
<p>Specify which window settings should be stored in the ‘apps’ file and resumed the next time this window is opened.</p><p>Specifically the setting you may store are:</p>
<p><b>Workpace:</b></p>
<p>Open this in the same workspace as where the window currently resides.</p>
<p><b>Jump to workspace:</b></p>
<p>When <b>Workspace</b> is selected, fluxbox will jump to the appropriate workspace when this window is opened there. If not selected, the window will open in the background.</p>
<p><b>Head</b>:</p>
<p>For xinerama users only, start this window on the current head (or screen).</p>
<p><b>Dimensions</b>:</p>
<p>Record the current window height and width.</p>
<p><b>Position</b>:</p>
<p>Record the current X and Y coordinates of the window.</p>
<p><b>Sticky</b>:</p>
<p>Record whether the window is on all desktops, or not.</p>
<p><b>Decorations</b>:</p>
<p>Record the current set of decorations (title bar, grips, tabs, etc) on the window.</p>
<p><b>Shaded</b>:</p>
<p>Record whether the window is shaded (or rolled-up) or not.</p>
<p><b>Minimized</b>:</p>
<p>Record whether the window is iconified (or minimized) or not.</p>
<p><b>Maximized</b>:</p>
<p>Record whether the window is maximized or not.</p>
<p><b>Fullscreen</b>:</p>
<p>Record whether the window is in fullscreen mode or not.</p>
<p><b>Transparency</b>:</p>
<p>Record the current <b>Transparency</b> settings.</p>
<p><b>Layer</b>:</p>
<p>Record the current layer.</p>
<p><b>Save on close</b>:</p>
<p>If selected, any of the above items which are also selected will be updated with the window’s current values as it is closed.</p>
<p>These are is covered in more detail in <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b>.</p> <p><b>Close</b></p>
<p>Close the application softly.</p>
<p><b>Kill</b></p>
<p>Kill the window’s parent process, like <b><a href="/docs/linux/man/1-xkill/">xkill</a>(1)</b>.</p> <h3>Workspace Menu</h3>
<p>The workspace menu can be found, by default, by middle-clicking on the background. This menu contains entries to explore the currently defined workspaces, windows, and add/remove/rename workspaces.</p>
<p><b>Icons</b></p>
<p>This menu shows any iconified (or, minimized) windows. Clicking on a window in this menu will raise it on the current workspace.</p>
<p><i>Workspaces</i></p>
<p>The next section provides one submenu per workspace. Middle-clicking on a workspace name will take you to that workspace. The submenu contains a list of all open windows on that workspace. Clicking on a window name will take you to that window and raise it, changing the active workspace if necessary.</p>
<p><b>New Workspace</b></p>
<p>This entry adds a new workspace to the end of the list of current workspaces.</p>
<p><b>Edit current workspace name</b></p>
<p>Pops up a dialog to enter a new name for the current workspace.</p>
<p><b>Remove Last</b></p>
<p>Remove the last workspace in the list. Any windows currently open there will be sent to the next-to-last workspace.</p> <h2>TOOLBAR</h2>
<p>The toolbar is a small area to display information like a clock, workspace name, a system tray or a taskbar (iconbar) that can contain the running programs. The color, look, font etc. is defined in the <b>STYLE</b>.</p>
<p>The tools in the toolbar can be enabled/disabled in the ‘init’ file with the <b>session.screen0.toolbar.tools</b> resource. See the <b>RESOURCES</b> section for details on how to alter this value.</p>
<p>The possible tools are:</p>
<p><b>Clock</b></p>
<p>This will show an area to display a clock and the date according to the format specification listed in &quot;man strtftime&quot;</p>
<p><b>Iconbar</b></p>
<p>This is the area that contains all windows (all running applications, all minimized windows or maybe no window, all depending on the Toolbar Settings).</p>
<p><b>Systemtray</b></p>
<p>The Systemtray can hold applications that are made to use it.</p>
<p><b>WorkspaceName</b></p>
<p>This displays the name of the current workspace. Also, one is able to switch to the workspace left of the current one with a left click and to the workspace right of the current one with a right click.</p>
<p><b>PrevWorkspace</b></p>
<p>This displays an arrow that allows one to switch to the workspace left of the current one.</p>
<p><b>NextWorkspace</b></p>
<p>This displays an arrow that allows one to switch to the workspace right of the current one.</p>
<p><b>PrevWindow</b></p>
<p>This displays an arrow that switches focus to the previous visible window on the current workspace.</p>
<p><b>NextWindow</b></p>
<p>This displays an arrow that switches focus to the next visible window on the current workspace.</p>
<p>Other aspects of the toolbar can be configured in two ways: through the toolbar menu, which is accessible in the Configuration part of the RootMenu or with a middle click on the edge the toolbar, or by editing the init file (see the <b>RESOURCES</b> section for more information about that).</p> <h3>Toolbar Menu</h3>
<p>This menu can be opened by right-clicking on the toolbar (though not on a window’s name in the iconbar), or from the <b>Configuration Menu</b>.</p>
<p>All changes take effect immediately. Here are the settings:</p>
<p><b>Visible</b></p>
<p>Sets the toolbar either to visible or invisible.</p>
<p><b>Auto hide</b></p>
<p>If this is enabled the toolbar will disappear after a defined time when the mouse pointer leaves the toolbar. It will slide in when the cursor hits the remaining edge of the toolbar. See the <b>session.autoRaiseDelay</b> resource for the delay time.</p>
<p><b>Toolbar width percentage</b></p>
<p>Sets the width of the toolbar in a percentage of your total screen size. Use the left mouse button to decrease and the right mouse-button to increase the value. The value can be from 1-100.</p>
<p><b>Maximize Over</b></p>
<p>Enabling this option will allow windows to maximize over the toolbar. With this switched on they will only expand to the edge of the bar. This option may be overridden by the “Full Maximization” from the <b>Configuration Menu</b>. If that option is enabled, this option will have no effect..</p>
<p><b>Layer...</b></p>
<p>This sets the layer on which the toolbar is set. With this you can set the toolbar to &quot;Always on top&quot;.</p>
<p><b>Placement</b></p>
<p>Sets the toolbar to any edge of the screen, either centered or aligned with a corner.</p>
<p><b>Alpha</b></p>
<p>This sets the alpha value for the toolbar. Use the left mouse button to decrease and the right mouse button to increase the value. 0 is invisible, 255 is not transparent at all.</p>
<p><b>Iconbar Mode</b></p>
<p>Specifies various modes of the iconbar’s operation.</p><p>The first section outlines what types of windows will be shown in the iconbar:</p>
<p><b>None</b>:</p>
<p>Will not show any windows</p>
<p><b>Icons</b>:</p>
<p>Shows windows from all workspaces that are iconified (or, minimized)</p>
<p><b>NoIcons</b>:</p>
<p>Shows windows from all workspaces that are not iconified</p>
<p><b>WorkspaceIcons</b>:</p>
<p>Shows windows from the current workspace that are iconified</p>
<p><b>WorkspaceNoIcons</b>:</p>
<p>Shows windows from the current workspace that are not iconified</p>
<p><b>Workspace</b>:</p>
<p>Shows all windows (iconified or not) from the current workspace</p>
<p><b>All Windows</b>:</p>
<p>Shows all windows (iconified or not) from all workspaces</p>
<p>The next section specifies the alignment of the window names shown in the iconbar. The width is specified via the <b>session.screen0.iconbar.iconWidth</b> resource:</p>
<p><b>Left</b>:</p>
<p>All icons will be left-aligned with the width set in the ‘init’ file</p>
<p><b>Relative</b>:</p>
<p>All icons will be sized evenly to fill the iconbar completely</p>
<p><b>Right</b>:</p>
<p>All icons will be right-aligned with the width set in the ‘init’ file</p>
<p>The last option in this submenu is:</p>
<p><b>Show Pictures</b>:</p>
<p>If enabled the iconbar will show the application’s icon (if provided by the application)</p> <p><b>Clock</b></p>
<p>Lets you switch between the 00:00am - 11:59pm and 00:00 - 23:59 notation</p>
<p><b>Edit Clock Format</b></p>
<p>clicking this entry will pop up a dialog window in which the clock format can be set according to <i>man strftime</i> (or <i>man date</i>).</p> <h2>FOCUS MODEL</h2>
<p>The Focus Model defines how windows gain focus (i.e. become the active window, which receives keyboard and mouse events). The focus model can be changed in the configuration menu (usually located under <i>fluxbox menu</i> in the Root Menu.</p>
<p>There are two main aspects of the focus model: how windows gain focus and how tabs gain focus. Each of these has two options: focus follows mouse and click to focus. Focus follows mouse means that windows will gain focus when the mouse hovers over them. Click to focus means that windows will gain focus when the mouse clicks on them.</p>
<p>Thus, there are four main options when choosing a focus model. You should choose one of the first two and one of the last two. They are:</p>
<p><b>Click To Focus</b></p>
<p>Click to focus windows.</p>
<p><b>Mouse Focus</b></p>
<p>Window focus follows mouse.</p>
<p><b>ClickTabFocus</b></p>
<p>Click to focus tabs.</p>
<p><b>MouseTabFocus</b></p>
<p>Tab focus follows mouse.</p>
<p>There are three more settings in the “Focus Model” menu:</p>
<p><b>Focus New Windows</b></p>
<p>If enabled, a new window will grab X focus as soon as it is opened.</p><p><b>Auto Raise</b></p>
<p>If enabled, focusing on a new window will automatically raise that window above all others within its layer. When disabled, you must explicitly raise a focused window using the window menu, keybinding, or <b>Click Raises</b>.</p>
<p><b>Click Raises</b></p>
<p>If enabled, clicking anywhere on a window will raise it above all others within its layer.</p> <h2>TAB OPTIONS</h2>
<p>This section of fluxbox configuration menu lets you configure many features of tabs. Inside of it there are three main options:</p>
<p><b>Placement</b></p>
<p>You can choose where the external tabs will be positioned relative to the window. For these options to work, <i>Tabs in Titlebar</i> must be off.</p>
<p><b>Tabs in Titlebar</b></p>
<p>When this option is on, tabs are fixed in window titlebar and the width varies according to the amount of windows grouped.</p>
<p><b>Maximize Over</b></p>
<p>When this option is on, maximizing a window will disregard the size and location of external tabs, which means they may be pushed out of the screen entirely.</p>
<p><b>External Tab Width</b></p>
<p>This specifies in pixels the width of external tabs.</p> <h2>STYLES</h2>
<p>fluxbox enables you to use specialized files that contain <b>X(1)</b> resources to specify colors, textures, pixmaps and fonts, and thus the overall look of your window borders, menus and the toolbar.</p>
<p>The default installation of fluxbox provides some of these style files. See <b><a href="/docs/linux/man/5-fluxbox-style/">fluxbox-style</a>(5)</b> to accommodate the growing number of style components.</p> <h3>Style Overlay</h3>
<p>In addition to the style file, the overlay file, whose location is specified by <b>session.screen0.styleOverlay</b> (default: <b>~/.fluxbox/overlay</b>) can be used to set style resources that override all styles. For more information about which parts of fluxbox can be controlled by the overlay file, see <b><a href="/docs/linux/man/5-fluxbox-style/">fluxbox-style</a>(5)</b>.</p> <h2>THE SLIT</h2>
<p>The slit is a special fluxbox window frame that can contain dockable applications, such as “bbtools” or “window maker dockapps”.</p>
<p>When applications are run in the slit they have no window borders of their own; instead they are framed in the slit, and they are always visible in the current workspace.</p>
<p>Most dockable applications use the -w option to run in the slit. For example, you could put in your <b>~/.fluxbox/startup</b>:</p>
 <pre>bbmail -w &amp;
bbpager -w &amp;
wmdrawer &amp;
exec fluxbox</pre> <p>To use the slit you must have it compiled into fluxbox. This is the default setting.</p> <h3>Slit Menu</h3>
<p>This menu can be opened by right-clicking on the slit (though not on an application running within the slit), or from the <b>Configuration Menu</b>.</p>
<p>All changes take effect immediately. Here are the settings:</p>
<p><b>Placement</b></p>
<p>This lets you set the position of the slit.</p>
<p><b>Layer</b></p>
<p>See <b>LAYERS</b> for details on the layer order.</p>
<p><b>Auto hide</b></p>
<p>If this is enabled the slit will disappear after a defined time when the mouse pointer leaves the slit. It will slide in when the cursor hits the remaining edge of the slit. See the <b>session.autoRaiseDelay</b> resource for the delay time.</p>
<p><b>Maximize Over</b></p>
<p>Enabling this option will allow windows to maximizing over the slit. With this switched off they will only expand to the edge of the slit. This option may be overridden by the “Full Maximization” from the <b>Configuration Menu</b>. If that option is enabled, this option will have no effect..</p>
<p><b>Alpha</b></p>
<p>This sets the alpha value for the slit. Use the left mouse button to decrease and the right mouse button to increase the value. 0 is invisible, 255 is not transparent at all.</p>
<p><b>Clients</b></p>
<p>This submenu lets you reorder the the applications running in the slit. You are able to hide apps from the slit by unselecting them in the list showing. This will not kill the app. You can make them re-appear by selecting them in the list. The &quot;Save SlitList&quot; option saves the new order to you slitlist located in <b>~/.fluxbox/slitlist</b>. See the next section for details.</p> <h3>Slitlist File</h3>
<p>fluxbox’s slitlist file is available for those that use dockapps in the slit. This file helps fluxbox keep track of the <b>order</b> of the dockapps when in the slit. The file is generally located at <b>~/.fluxbox/slitlist</b>.</p>
<p>A simple procedure for getting the slit sequences the way you like it is: 1. Run fluxbox with no pre-loaded dockapps 2. Run dockapps individually in the order you want them 3. Add dockapps to your <b><a href="/docs/linux/man/1-startfluxbox/">startfluxbox</a>(1)</b> script</p>
<p>This sequence will be saved by default to <b>~/.fluxbox/slitlist</b> and will be remembered for future instances of fluxbox.</p>
<p>Users are free to manually edit the slitlist file. It is a simple list of window names, as given by <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b>, one per dockapp. Similar to the init file it should not be edited while fluxbox is running. Otherwise changes may get overwritten.</p>
<p>The user also has the option of choosing a different path for the slitlist file, by setting the <b>session.session0.slitlistFile</b> resource.</p> <h2>LAYERS</h2>
<p>Layers affect the way that windows will overlap each other on the screen. Windows on a higher layer will always appear above those on a lower one, whether they are focused or not. Fluxbox uses 13 layers, starting from 1 (highest).</p>
<p>There are two ways to assign a window to a different layer. When the window is open, you may select the layer in the ‘Layer ...’ submenu of the window menu. The menu gives six choices for the layer, which fluxbox manages by name. The names are (from highest to lowest layer):</p>

<p>•2 - Above Dock</p>

<p>•4 - Dock</p>

<p>•6 - Top</p>

<p>•8 - Normal</p>

<p>•10 - Bottom</p>

<p>•12 - Desktop</p>
<p>The other way to set the layer for a window is through the ‘apps’ file. This method is described in <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b>.</p> <h2>RESOURCES</h2>
<p>Usually the <b>~/.fluxbox/init</b> resource file is created and maintained by fluxbox itself. You can use the <b>Configure Menu</b>, mentioned above, to set most of these options. However, we’ll cover all of the resource options that are available to the user. If you edit this file while fluxbox is running, you must “reconfigure” to reload the resource options.</p>
<p>When running fluxbox in a multiple-screen environment the screen0 key can also be screen1, screen2, to customize the behavior of fluxbox on each desktop accordingly. Here are the resources that are currently available:</p>
<p><b>session.screen0.window.{focus|unfocus}.alpha</b>: <i>integer</i></p>
<p>These resources are available to the user to set different levels of transparency for different components of fluxbox. Each one accepts a value between 0-255, 255 being opaque and 0 being completely transparent.</p><p>Default: <b>255</b></p> <p><b>session.screen0.{slit|toolbar}.autoHide</b>: <i>boolean</i></p>
<p>The autoHide resources allow the user to set the behavior of the toolbar and slit. This behavior can be that they disappear when they are not being used actively by the user, or they remain visible at all times.</p><p>Default: <b>False</b></p> <p><b>session.screen0.{slit|toolbar}.layer</b>: <i>layer</i></p>
<p>With these two resources, you can set the layer you want the toolbar and the slit to appear on. Please read the LAYER section for more information.</p><p>Default: <b>Dock</b></p> <p><b>session.screen0.{slit|toolbar}.placement</b>: <i>placement</i></p>
<p>These allow users to place the slit and toolbar where they like.</p><p>Possible options are:</p>
<p><b>BottomLeft BottomCenter BottomRight LeftBottom LeftCenter LeftTop RightBottom RightCenter RightTop TopLeft TopCenter TopRight</b></p>
<p>Slit default: <b>RightBottom</b></p>
<p>Toolbar default: <b>BottomCenter</b></p> <p><b>session.screen0.{slit|toolbar|tabs}.maxOver</b>: <i>boolean</i></p>
<p>Setting these to True will allow application windows to maximize over the complete screen. Setting to False allows the slit, toolbar, and external tabs to hold their territory and will always be visible when an application is maximized.</p><p>Default: <b>False</b></p> <p><b>session.screen0.toolbar.height</b>: <i>integer</i></p>
<p>Set the height of the toolbar. If the value is set to 0, the style file will gain control over the toolbar height. It is possible to set a fixed height by changing this value to something greater than 0.</p><p>Default: <b>0</b></p> <p><b>session.screen0.toolbar.visible</b>: <i>boolean</i></p>
<p>The user can set whether they want to have a toolbar on screen at all. Setting to False removes the toolbar from the screen.</p><p>Default: <b>True</b></p> <p><b>session.screen0.toolbar.widthPercent</b>: <i>integer</i></p>
<p>This resource sets the width percentage of the toolbar on the screen.</p><p>Default: <b>100</b></p> <p><b>session.screen0.toolbar.tools</b>: <i>tools</i></p>
<p>This resource specifies the tools plugged into the toolbar. Read the TOOLBAR section in this manual for a description of each of these. They may be specified in any order, delimited by the <b>,</b> character. They will appear in the order given.</p><p>Possible tools:</p>
<p><b>clock iconbar nextwindow prevwindow nextworkspace prevworkspace systemtray workspacename</b></p>
<p>Default:</p>
<p><b>workspacename, prevworkspace, nextworkspace, iconbar, prevwindow, nextwindow, systemtray, clock</b></p> <p><b>session.screen0.{slit|toolbar}.onhead</b>: <i>integer</i></p>
<p>For those that use xinerama, users can set this value to the number of the head where they would like to see the slit and toolbar, starting from 1. Setting this to 0 will ignore xinerama information.</p><p>Default: <b>0</b> for slit, <b>1</b> for toolbar</p> <p><b>session.screen0.iconbar.mode</b>: <i>pattern</i></p>
<p>This determines which windows will be displayed in the iconbar. Any window pattern is acceptable. See the section <b>CLIENT PATTERNS</b> in either <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> or <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b> for details.</p><p>Default: <b>{static groups} (workspace)</b></p> <p><b>session.screen0.iconbar.usePixmap</b>: <i>boolean</i></p>
<p>This is also set in the Iconbar Mode menu. When set to True, this will show the native icon of applications.</p><p>Default: <b>True</b></p> <p><b>session.screen0.iconbar.iconTextPadding</b>: <i>integer</i></p>
<p>This specifies the space between the window title and the edge of the button.</p><p>Default: <b>10</b></p> <p><b>session.screen0.iconbar.alignment</b>: <i>position</i></p>
<p>This value should be changed in the Iconbar Mode menu.</p><p>Available options:</p> 
<p>•<b>Left</b>: Fixed width, aligned left</p>

<p>•<b>Relative</b>: Width varies to fill the iconbar</p>

<p>•<b>Right</b>: Fixed width, aligned right</p> <p>Default: <b>Relative</b></p> <p><b>session.screen0.iconbar.iconWidth</b>: <i>integer</i></p>
<p>Used to specify the iconbar button width for Left/Right alignment.</p><p>Default: <b>128</b></p> <p><b>session.screen0.strftimeFormat</b>: <i>date</i></p>
<p>This adjusts the way the current time is displayed in the toolbar. The <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> format is used.</p><p>Default: <b>%k:%M</b></p> <p><b>session.screen0.tabs.intitlebar</b>: <i>boolean</i></p>
<p>This specifies whether tabs should be embedded in the titlebar or placed outside the window.</p><p>Default: <b>True</b></p> <p><b>session.screen0.tab.placement</b>: <i>placement</i></p>
<p>This specifies where external tabs will appear on the window. It has the same possible values as <b>sesion.screen0.{slit|toolbar}.placement</b>.</p><p>Default: <b>TopLeft</b></p> <p><b>session.screen0.tab.width</b>: <i>integer</i></p>
<p>This specifies the width of external tabs in pixels.</p><p>Default: <b>64</b></p> <p><b>session.screen0.focusModel</b>: <b>ClickToFocus|MouseFocus|StrictMouseFocus</b></p>
<p>This controls how windows gain focus via the mouse. With ‘ClickToFocus’, the user must click on the window. With ‘MouseFocus’, windows gain focus whenever the mouse moves over them, but only when the mouse is moving. With ‘StrictMouseFocus’, windows gain focus whenever the mouse enters any exposed area, even if this is due to layer changes, window movement, changing desktops, closing windows, etc.</p><p>Default: <b>ClickToFocus</b></p> <p><b>session.screen0.autoRaise</b>: <i>boolean</i></p>
<p>When True, this setting automatically raises any window that gains focus.</p><p>Default: <b>True</b></p> <p><b>session.autoRaiseDelay</b>: <i>integer</i></p>
<p>Adjusts the delay (in milli-sec) before focused windows will raise when using the Autoraise option.</p><p>Default: <b>250</b></p> <p><b>session.screen0.clickRaises</b>: <i>boolean</i></p>
<p>This setting allows a user to click anywhere on a window to bring it on top of other windows. Otherwise, only the titlebar will work.</p><p>Default: <b>True</b></p> <p><b>session.screen0.workspacewarping</b>: <i>boolean</i></p>
<p>This setting enables a user to change workspaces by dragging a window across the edge of the screen.</p><p>Default: <b>True</b></p> <p><b>session.screen0.showwindowposition</b>: <i>boolean</i></p>
<p>Setting this resource to True shows the user, in a little window, the exact position of the application window while the user is dragging it. Allows a precise placement of windows on a screen.</p><p>Default: <b>False</b></p> <p><b>session.screen0.defaultDeco</b>: <i>string</i></p>
<p>This specifies the default window decorations, according to the same options available to the <b>[Deco]</b> option in the ‘apps’ file, described in <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b>.</p><p>Default: <b>NORMAL</b></p> <p><b>session.screen0.menuDelay</b>: <i>integer</i></p>
<p>This sets the delay in milliseconds for submenus to open when you hover over them or to close when you hover over another item.</p><p>Default: <b>200</b></p> <p><b>session.screen0.focusNewWindows</b>: <i>boolean</i></p>
<p>This sets whether or not new windows will become focused automatically.</p><p>Default: <b>True</b></p> <p><b>session.screen0.workspaceNames</b>: <i>names</i></p>
<p>Here is where the user can name their workspaces, in a comma-delimited list. However it is recommended to use the tool available in the Workspace Menu to set these.</p><p>Default: <b>Workspace 1, Workspace 2, Workspace 3, Workspace 4</b></p> <p><b>session.screen0.edgeSnapThreshold</b>: <i>integer</i></p>
<p>When moving a window across your screen, fluxbox is able to have it ‘snap’ to the edges of the screen and other windows for easy placement. This variable tells fluxbox the distance (in pixels) at which the window will jump to the edge.</p><p>Default: <b>10</b></p> <p><b>session.screen0.windowPlacement</b>: <i>strategy</i></p>
<p>This resource specifies where to place new windows when not otherwise specified (by the program or the ‘apps’ file, for example).</p><p>Available strategies:</p> 
<p>•RowSmartPlacement: tries to place windows in rows without overlapping</p>

<p>•ColSmartPlacement: tries to place windows in columns without overlapping</p>

<p>•CascadePlacement: places windows below the titlebar of the previous one</p>

<p>•UnderMousePlacement: places new windows underneath the mouse</p> <p>Default: <b>RowSmartPlacement</b></p> <p><b>session.screen0.rowPlacementDirection</b>: <b>LeftToRight</b>|<b>RightToLeft</b></p>
<p>These settings control the direction in which windows are tiled using the RowSmartPlacement and ColSmartPlacement strategies described above.</p><p>Default: <b>LeftToRight</b></p> <p><b>session.screen0.colPlacementDirection</b>: <b>TopToBottom</b>|<b>BottomToTop</b></p>
<p>These settings control the direction in which windows are tiled using the RowSmartPlacement and ColSmartPlacement strategies described above.</p><p>Default: <b>TopToBottom</b></p> <p><b>session.screen0.fullMaximization</b>: <i>boolean</i></p>
<p>If this setting is enabled, windows will maximize over the toolbar, slit, and any other window that creates a strut, no matter what their individual settings are.</p><p>Default: <b>False</b></p> <p><b>session.screen0.opaqueMove</b>: <i>boolean</i></p>
<p>When moving a window, setting this to True will draw the window contents as it moves (this is nasty on slow systems). If False, it will only draw an outline of the window border.</p><p>Default: <b>True</b></p> <p><b>session.screen0.workspaces</b>: <i>integer</i></p>
<p>Set this to the number of workspaces the users wants.</p><p>Default: <b>4</b></p> <p><b>session.cacheLife</b>: <i>minutes</i></p>
<p>This tells fluxbox how long unused pixmaps may stay in the X server’s memory.</p><p>Default: <b>5</b></p> <p><b>session.cacheMax</b>: <i>KbSize</i></p>
<p>This tells fluxbox how much memory it may use to store cached pixmaps on the X server. If your machine runs short of memory, you may lower this value.</p><p>Default: <b>200</b></p> <p><b>session.colorsPerChannel</b>: <i>integer</i></p>
<p>This tells fluxbox how many colors to take from the X server on pseudo-color displays. A channel would be red, green, or blue. fluxbox will allocate this variable ^ 3 and make them always available. Value must be between 2-6. When you run fluxbox on an 8bpp display, you must set this resource to 4.</p><p>Default: <b>4</b></p> <p><b>session.doubleClickInterval</b>: <i>integer</i></p>
<p>Adjust the delay in milliseconds between mouse clicks for fluxbox to consider a double click.</p><p>Default: <b>250</b></p> <p><b>session.forcePseudoTransparency</b>: <i>boolean</i></p>
<p>If you have Xorg’s composite extension enabled, this setting will force the menu, windows, toolbar, and slit to use pseudo-transparency instead of true transparency.</p><p>Default: <b>False</b></p> <p><b>session.ignoreBorder</b>: <i>boolean</i></p>
<p>This configures the ability to move windows by dragging the border.</p><p>Default: <b>False</b></p> <p><b>session.tabPadding</b>: <i>integer</i></p>
<p>This specifies the spacing between tabs.</p><p>Default: <b>0</b></p> <p><b>session.tabsAttachArea</b>: <b>Window|Titlebar</b></p>
<p>With this set to ‘Window’, windows may be grouped by dragging one tab with the middle mouse button and dropping it anywhere on another window. With ‘Titlebar’, the user must drop the tab on the target window’s titlebar.</p><p>Default: <b>Window</b></p> <p><b>session.titlebar.{left|right}</b>: <i>buttons</i></p>
<p>The buttons or icons to place in the titlebar of decorated windows. You may specify any number, space-delimited.</p><p>The available options are:</p>
<p><b>Close Maximize MenuIcon Minimize Shade Stick LHalf RHalf</b></p>
<p>Default left: <b>Stick</b></p>
<p>Default right: <b>Shade Minimize Maximize Close</b></p>
<p><i>LHalf</i> and <i>RHalf</i> are buttons to quickly place a window into the left and right half of the current monitor.</p> <p>All of the <i>location</i> resources following require a pathname to their specific files. This is where you can specify different files. Most of the defaults will be located in the user’s <b>~/.fluxbox</b> directory.</p>
<p><b>session.appsFile</b>: <i>location</i></p>
<p>Location of persistent application settings, or the ‘apps’ file. See the <b>Remember...</b> item in the <b>Window Menu</b> section above or <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b> for details.</p>
<p><b>session.groupFile</b>: <i>location</i></p>
<p>Deprecated, auto-grouping is now done in the ‘apps’ file, see <b><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</b> for details.</p>
<p><b>session.keyFile</b>: <i>location</i></p>
<p>Location of the keyboard mapping settings, or the ‘keys’ file. See <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> for details.</p>
<p><b>session.menuFile</b>: <i>location</i></p>
<p>Location of the Root Menu file. See <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b> for details.</p>
<p><b>session.slitlistFile</b>: <i>location</i></p>
<p>Location of the file used to remember slit client ordering. See <b>SLIT</b> above for details.</p>
<p><b>session.styleFile</b>: <i>location</i></p>
<p>Location of the currently selected style. See <b><a href="/docs/linux/man/5-fluxbox-style/">fluxbox-style</a>(5)</b> for details.</p>
<p><b>session.styleOverlay</b>: <i>location</i></p>
<p>Location of the style overlay file. See <b><a href="/docs/linux/man/5-fluxbox-style/">fluxbox-style</a>(5)</b> for details.</p>
<p><b>session.screen0.windowMenu</b>: <i>location</i></p>
<p>This optionally specifies the location of a user-defined window menu. If left blank, it will use <b>~/.fluxbox/windowmenu</b>.</p><p>Default: <b>blank</b></p> <p><b>session.menuSearch</b>: <b>nowhere</b>|<b>itemstart</b>|<b>somewhere</b></p>
<p>This setting controls the way the menu search feature works.</p>
<p>Available options:</p> 
<p>•nowhere: disables the menu search</p>

<p>•itemstart: typed text matches at the start of a menu items</p>

<p>•somewhere: typed text matches somewhere in a menu item</p> <p>+ Default: <b>itemstart</b></p> <h2>ENVIRONMENT</h2>
<p><b>HOME</b></p>
<p>fluxbox uses <b>$HOME</b> to find the .fluxbox/init file and to resolve style file and -directory names.</p>
<p><b>DISPLAY</b></p>
<p>When no other display was given on the command line, fluxbox will start on the display specified by this variable.</p>
<p>fluxbox can also take advantage of other environment variables if they are set before fluxbox is started. For example, if $TERM is set, then it will be available whenever fluxbox uses the shell, such as the ‘keys’ file <b>ExecCommand</b> or the root menu’s <b>[exec]</b> tag. See <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> and <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b> for details.</p>
<p>The ‘keys’ file also provides two commands that can alter the current environment of fluxbox: <b>SetEnv</b> and <b>Export</b>. Any changes made by these commands will also affect the environment as seen by fluxbox and all child processes started after that point. See <b><a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5)</b> for details.</p>
<p>For more information about environment variables in general, see your shell’s manual.</p> <h2>SIGNALS</h2>
<p>fluxbox responds to the following signals:</p>

<p>•SIGUSR1 restarts fluxbox.</p>

<p>•SIGUSR2 Forces reloading of configuration.</p> <h2>AUTHORS</h2>
<p>fluxbox is written and maintained by Henrik Kinnunen &lt;fluxgen at fluxbox org&gt;, Simon Bowden &lt;rathnor at fluxbox org&gt;, Mathias Gumz &lt;akira at fluxbox org&gt;, and Mark Tiefenbruck &lt;mark at fluxbox org&gt;, with contributions and patches merged from many individuals around the world.</p>
<p>Blackbox was written and maintained by Brad Hughes &lt;blackbox at alug org&gt; and Jeff Raven &lt;jraven at psu edu&gt;.</p>
<p>This manpage is the combined work of:</p>

<p>•Jim Ramsay &lt;i.am at jimramsay com&gt; (&gt;fluxbox-1.0.0)</p>

<p>•Curt Micol &lt;asenchi at asenchi com&gt; (&gt;fluxbox-0.9.11)</p>

<p>•Tobias Klausmann &lt;klausman at users sourceforge net&gt; (⟨fluxbox-0.9.11)</p>

<p>•Grubert &lt;grubert at users sourceforge net&gt; (fluxbox)</p>

<p>•Matthew Hawkins &lt;matt at mh dropbear id au&gt; (blackbox)</p>

<p>•Wilbert Berendsen &lt;wbsoft at xs4all nl&gt; (blackbox)</p>

<p>•Numerous other languages could be available if someone jumps in.</p> <h2>ONLINE DOCUMENTATION</h2>
<p>The Official fluxbox website: <b>http://www.fluxbox.org</b></p>
<p>The Official fluxbox wiki: <b>http://www.fluxbox-wiki.org</b></p>
<p>Many compatible themes: <b>http://tenr.de</b></p> <h2>BUGS</h2>
<p>If you find any bugs, please visit the #fluxbox irc channel on irc.freenode.net or submit them to the bug tracker at <b>http://sf.net/projects/fluxbox</b> . Or you may subscribe to one of the mailinglists. More information can be found on the official website.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5) <a href="/docs/linux/man/5-fluxbox-keys/">fluxbox-keys</a>(5) <a href="/docs/linux/man/5-fluxbox-style/">fluxbox-style</a>(5) <a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5) <a href="/docs/linux/man/1-fluxbox-remote/">fluxbox-remote</a>(1) <a href="/docs/linux/man/1-fbsetroot/">fbsetroot</a>(1) <a href="/docs/linux/man/1-fbsetbg/">fbsetbg</a>(1) <a href="/docs/linux/man/1-fbrun/">fbrun</a>(1) <a href="/docs/linux/man/1-startfluxbox/">startfluxbox</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Henrik Kinnunen</b> &lt;fluxgen@fluxbox.org&gt;</p>
<p>Author.</p>
