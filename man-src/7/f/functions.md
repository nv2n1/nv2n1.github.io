---
title: "Functions(7)"
name: "functions"
section: "7"
letter: "f"
url: "/docs/linux/man/7-functions/"
description: "Functions – built in AfterStep functions"
---

<p><b>Functions</b> - built in AfterStep functions</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>Background <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Change Background image to specified file</p> <p>Copies image file specified by filename into user's non-configurable directory. Depending on Background configuration in look file, this may not have any effect.</p>   </dd> 
<dt>BackgroundForeign <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Change Background image to specified file</p> <p>Works same as Background but generates minipixmap from the image automagically. Also tries to determine if background should be fullscreen and crops/scales it to the proper size.</p>   </dd> 
<dt>Beep</dt> 
<dd> <p>Make the window manager issue a beep - pretty useful eh? :)</p>   </dd> 
<dt>BookmarkWindow <i>&quot;name&quot; new_bookmark</i> </dt> 
<dd> <p>Places a bookmark on the selected window, to be used later on to get back to that window.</p>   </dd> 
<dt>Category&quot; <i>category-name</i> &quot;</dt> 
<dd> <p>Generate a menu from all the members belonging to specified desktop category. For example Category &quot;Modules&quot;, generate a menu of all AfterStep modules in afterstep/applications/modules.desktop</p>   </dd> 
<dt>CategoryTree</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>ChangeColorscheme <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Change Color Scheme to specified file</p> <p>Copies color scheme configuration file specified by filename into user's non-configurable directory.</p>   </dd> 
<dt>ChangeFeel <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Change Feel to specified file</p> <p>Copies feel configuration file specified by filename into user's non-configurable directory.</p>   </dd> 
<dt>ChangeLook <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Change Look to specified file</p> <p>Copies Look configuration file specified by filename into user's non-configurable directory, to be used by AfterStep.</p>   </dd> 
<dt>ChangeTheme <i>&quot;name&quot; file_name</i> </dt> 
<dd> <p>Sets current theme config file. Such config file may include settings for look, feel, menu, autoexec and any module.</p>   </dd> 
<dt>ChangeThemeFile</dt> 
<dd> <p>Installs a theme from a provided .tar, .tar.gz, or .tar.bz2 AfterStep theme file.</p>   </dd> 
<dt>ChangeWindowDown [ <i>&quot;name&quot; window_name</i> ]</dt> 
<dd> <p>Causes the pointer to move to the previous window in the list of windows for which <i>CirculateSkip</i> has not not been specified.</p> <p>The mouse will jump (going backwards) to the first window whose name (or icon name or class) matches <i>window_name</i> . The <i>&quot;name&quot;</i> entry then becomes required, but serves no purpose if the function is not called from a menu or popup.</p>   </dd> 
<dt>ChangeWindowUp [ <i>&quot;name&quot; window_name</i> ]</dt> 
<dd> <p>Causes the pointer to move to the previous window in the list of windows for which <i>CirculateSkip</i> has not not been specified.</p> <p>The mouse will jump to the first window whose name (or icon name or class) matches <i>window_name</i> . The <i>&quot;name&quot;</i> entry then becomes required, but serves no purpose if the function is not called from a menu or popup.</p>   </dd> 
<dt>Close [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>First sends the WM_DELETE message, if this is not understood, then the <i><a href="/docs/linux/man/3-xkillclient/">XKillClient</a>(3)</i> is sent to the window.</p>   </dd> 
<dt>CursorMove <i>horizontal vertical</i> </dt> 
<dd> <p>Moves the mouse pointer by <i>horizontal</i> views in the x-direction, and <i>vertical</i> views in the y-direction. Either or both entries may be negative. Both <i>horizontal</i> and <i>vertical</i> values are expressed in percent of pages, so 100 would be one full view.</p> <p>The CursorMove function should not be called from pop-up menus.</p>   </dd> 
<dt>Delete [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Sends a WM_DELETE message to a window asking that it remove itself, frequently causing the application to exit.</p>   </dd> 
<dt>Desk <i>arg1</i> [ <i>arg2</i> ]</dt> 
<dd> <p>Changes current desk to another desk as surmised from the arguments supplied. If only <i>arg1</i> is specified and is non-zero, then the current desk will become &quot;desk + arg1&quot; and <i>arg2</i> is ignored. If <i>arg1</i> is zero, then <i>arg2</i> must be specified or no desk change will occur; and <i>arg2</i> will specify the desk to switch to. Desk numbers are determined dynamically and must be between 2147483647 and -2147483648; meaning they can also be negative.</p>   </dd> 
<dt>DesktopEntry</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>Destroy [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Sends the <i><a href="/docs/linux/man/3-xkillclient/">XKillClient</a>(3)</i> to a window. Guaranteed to get rid of the window.</p>   </dd> 
<dt>EndFunction</dt> 
<dd> <p>Terminates a Complex Function definition.</p>   </dd> 
<dt>EndPopup</dt> 
<dd> <p>Terminates a Popup definition.</p>   </dd> 
<dt>Exec <i>&quot;name&quot;</i> <i>command</i> [-options]</dt> 
<dd> <p>Specifies a sub process to initiate. The <i>&quot;name&quot;</i> is required for ease of parsing. The <i>command</i> is the command or application to be invoked along with any desired-options.</p>   </dd> 
<dt>ExecBrowser <i>&quot;name&quot; URL</i> </dt> 
<dd> <p>Open URL in web browser.</p>   </dd> 
<dt>ExecEditor <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Open file in text editor.</p>    </dd> 
<dt>ExecInTerm <i>&quot;name&quot;</i> <i>command</i> [-options]</dt> 
<dd> <p>Specifies a sub process to initiate. It is similar to Exec , though targeted at programs that need a terminal to run. The following terminal emulators are tried in order: aterm, rxvt, eterm, xterm.</p>   </dd> 
<dt>Focus</dt> 
<dd> <p>Moves the view or window as needed to make the selected window visible. Sets the keyboard focus to the selected window. Raises the window if needed to make it visible. Warps the pointer into the selected window in focus-follows-mouse mode. Does not de-iconify. This function is primarily handy when used with a module such as the WinList.</p>   </dd> 
<dt>Folder &quot; <i>folder-name</i> &quot;</dt> 
<dd> <p>Defines a slide-out folder inside the current folder. The following button definitions will be placed inside of the subfolder, until a <i>*Wharf ~Folder</i> line is encountered. See the <i>EXAMPLES</i> section below for an example. Folders may be nested.</p> <p>This is a Wharf specific Function.</p>   </dd> 
<dt>Fullscreen</dt> 
<dd> <p>Toggle window Fullscreen state. Will disregard any AvoidCover windows and will try to make window as big as the screen unless it's hints set certain limitation on size. Window in Fullscreen mode cannot be Maximized.</p>   </dd> 
<dt>Function <i>&quot;function_name&quot;</i> </dt> 
<dd> <p>There are also two situations where this might occur as well; as a function definition stanza, or in calling a previously defined function decleration.</p> <p> <br/> Function <i>&quot;function_name&quot;</i> built-in_file <b>&quot;action&quot;</b> [ <i>argument</i> ] EndFunction</p> <p>Specifies the definition of a complex function <i>&quot;function_name&quot;</i> , which can later be bound to a mouse button or key using <i>&quot;function_name&quot;</i> to recall this declaration. <i>built-in_command</i> specifies which command will be performed, taking its syntax from this list of Built-In Commands/Functions. <i>&quot;action&quot;</i> specifies the action to take followed by any additional <i>arguments</i> needed by the <i>built-in_command</i> . Menus can be specified by using the <i>Popup</i> command, as long as the menu was defined earlier in the configuration file.</p> <p>The trigger <i>actions</i> which are recognized are Immediate (can be shortened to &quot;I&quot;), Motion, Click, DoubleClick and TripleClick. Immediate actions are executed as soon as the function is activated, even if a window has not been selected. If there are actions other than immediate ones, <b>afterstep</b> will wait to see if the user is clicking, double-clicking, triple-clicking or dragging the mouse; then will execute only the built-ins from the function definition whose trigger action matches the action performed by the user. The clicking, double-clicking and triple-clicking concepts do not carry through to using keyboard shortcuts.</p> <p>Two special functions exist: InitFunction and RestartFunction. The InitFunction will be called when <b>afterstep</b> is started for the first time in any X session, and can be used to start modules and begin programs. The RestartFunction will be called when <b>afterstep</b> is restarted. It can be used to re-start modules but probably should not be used to start programs. These two functions are defined in the <i>autoexec</i> file.</p> <p>When calling a previously defined Function or a Function from a key-stroke combination, Function is simply used as a built-in command using the previously defined <i>&quot;action&quot;</i> from the same <i>function_name</i> .</p> <p> <br/> Function <i>built-in_command</i> <i>&quot;action&quot;</i> <i>function_name</i></p> <p>Refer to the <i>feel.name</i> files and below in EXAMPLES for examples.</p>   </dd> 
<dt>GetHelp</dt> 
<dd> <p>Runs afterstepdoc script, that attempts to guess which web browser is available on the system, and then launches it to display HTML documentation for AfterStep.</p>   </dd> 
<dt>GoToBookmark <i>[&quot;name&quot; window_bookmark ]</i> </dt> 
<dd> <p>Focuses window specified by previously placed window_bookmark.</p>   </dd> 
<dt>GotoDeskViewport <i>Desk+Vx+Vy</i> </dt> 
<dd> <p>Changes both current desk and viewport.</p>   </dd> 
<dt>GotoPage <i>x y</i> </dt> 
<dd> <p>Moves the desktop view to page <i>x y</i> . The upper left page is (0,0), the upper right is (N,0), where N is one less than the current number of horizontal pages specified in the <i>DeskTopSize</i> command detailed in the <i><a href="/docs/linux/man/1-pager/">Pager</a>(1)</i> man page. The lower left page is (0,M), and the lower right page is (N,M), where M is the desktop's vertical size as specified in the <i>DeskTopSize</i> command.</p> <p>The GotoPage function should not be used in a pop-up menu.</p>    </dd> 
<dt>Iconify [ <i>&quot;name&quot;</i> ] [ <i>value</i> ]</dt> 
<dd> <p>Iconifies a window if it is not already iconified, or de-iconifies it if it is already iconified. If the optional argument <i>value</i> is positive, then only iconification will be allowed, and de-iconification will be inhibited. If the optional argument is negative, only de-iconification will be allowed.</p>   </dd> 
<dt>InstallBackground <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified file to ~/.afterstep/backgrounds/ directory, so that it will show up in the menu, to be used for Root background.</p>   </dd> 
<dt>InstallColorscheme <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified file to ~/.afterstep/colorschemes/ directory, so that it will show up in the menu, to be used as color scheme.</p>   </dd> 
<dt>InstallFeel <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified file to ~/.afterstep/feels/ directory, so that it will show up in the menu.</p>   </dd> 
<dt>InstallFont <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified TTF file to ~/.afterstep/desktop/fonts/ directory, so that it could be used in look configuration.</p>   </dd> 
<dt>InstallIcon <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified image file to ~/.afterstep/desktop/icons/ directory, so that it could be used in look and database configuration.</p>   </dd> 
<dt>InstallLook <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified look file to ~/.afterstep/looks/ directory, so that it could be selected from the menu.</p>   </dd> 
<dt>InstallThemeFile <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified theme file to ~/.afterstep/themes/ directory, so that it could be selected from the menu.</p>   </dd> 
<dt>InstallTile <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Copies specified image file to ~/.afterstep/desktop/tiles/ directory, so that it could be used in look and database configuration.</p>   </dd> 
<dt>KIPCsendMessageAll</dt> 
<dd> <p>Sends a signal to all KDE applications, refreshing their visual properties.</p>   </dd> 
<dt>KillAllModulesByName</dt> 
<dd> <p>Kills AfterStep modules with a provided matching name.</p>   </dd> 
<dt>KillModuleByName <i>&quot;name&quot; modulename</i> </dt> 
<dd> <p>Kill module with specified name.</p>   </dd> 
<dt>LargeMiniPixmap <i>pixmap</i> </dt> 
<dd> <p>Specifies a given pixmap to display to the left of the menu item which invokes this menu, or in the title of this menu. Used in menu entries instead of MiniPixmap when it is not desired to scale-down a pixmap image. Pixmap images are full-size. Opposite is SmallMiniPixmap.</p> <p>See Also: MiniPixmap, SmallMiniPixmap, MenuMiniPixmaps.</p>    </dd> 
<dt>Lower [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Allows the user to lower a window.</p>   </dd> 
<dt>MaxSwallow &quot; <i>window-name</i> &quot; <i>command</i> </dt> 
<dd> <p>Like <i>Swallow</i> , except the button will be resized to fit the application.</p> <p>This is a Wharf specific Function.</p>   </dd> 
<dt>MaxSwallowModule &quot; <i>window-name</i> &quot; <i>command</i> </dt> 
<dd> <p>Like <i>MaxSwallow</i> , except the <i>command</i> is an AfterStep module.</p> <p>This is a Wharf specific Function.</p>   </dd> 
<dt>Maximize [ <i>&quot;name&quot;</i> ] [ <i>horizontal vertical</i> ]</dt> 
<dd> <p>Causes the window to alternately switch from a full-screen size to its normal size. Specifying the optional arguments of <i>horizontal</i> and <i>vertical</i> , control can be attained as to the percentage of the full screen that the new size of the window becomes. If <i>horizontal</i> &gt; 0, then the horizontal dimension of the window will be set to horizontal*screen_width/100. The vertical resizing is similar. Values larger than 100 can be used with caution. The defaults for <i>horizontal</i> and <i>vertical</i> are 100s (ie, fullscreen).</p>   </dd> 
<dt>MiniPixmap <i>pixmap</i> </dt> 
<dd> <p>Specifies a given pixmap to display to the left of the menu item which invokes this menu, or in the title of this menu. Default pixmap size is 24x24 pixels; this size can be adjusted in Look via MiniPixmapSize.</p> <p>See Also: MinipixmapSize, LargeMiniPixmap, SmallMiniPixmap, MenuMiniPixmaps.</p>   </dd> 
<dt>Module <i>ModuleName</i> [ <i>arguments</i> ]</dt> 
<dd> <p>Specifies that <i>ModuleName</i> should be spawned.</p> <p>Currently, many modules are included with <b>afterstep</b> . <i><a href="/docs/linux/man/1-wharf/">Wharf</a>(1x)</i> and <i><a href="/docs/linux/man/1-pager/">Pager</a>(1x)</i> are two of the more popular ones. Wharf will normally be spawned during initialization instead of in response to a mouse binding or menu action. Modules can be short lived transient programs, or, like Wharf, can be intended to remain for the duration of the X session. Modules will be terminated by <b>afterstep</b> prior to restarts and quits, if possible.</p>   </dd> 
<dt>Move [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Allows the user to move a window or iconified app.</p>   </dd> 
<dt>Nop &quot;&quot;</dt> 
<dd> <p>Inserts a horizontal line (&lt;HR&gt; type html line) in a menu entry list.</p>  </dd> 
<dt>Nop &quot;name&quot;</dt> 
<dd> <p>Inserts a <i>name</i> in the menu, stippled (disabled and grayed-out).</p>   </dd> 
<dt>PasteSelection</dt> 
<dd> <p>This function allows for substitute of X clipboard copy-pasting if application is missing it.</p>   </dd> 
<dt>PinMenu <i>[&quot;name&quot;]</i> </dt> 
<dd> <p>Pins menu on desktop.</p>   </dd> 
<dt>PopUp <i>&quot;popup_name&quot;</i> </dt> 
<dd> <p>There are two situations where this might occur; as a popup menu stanza definition, or in calling a previously defined menu declaration.</p> <p> <br/> <br/> Popup <i>&quot;popup_name&quot;</i> built-in_command <i>&quot;name&quot;</i> [ <i>argument</i> ] <br/> EndPopup</p>  <p>Specifies the definition of a complex menu popup <i>&quot;popup_name&quot;</i> , which can be bound to a mouse button or key using <i>&quot;popup_name&quot;</i> to recall this declaration. <i>built-in_command</i> specifies which command will be performed, utilizing it's syntax from this list of Built-In Commands/Functions. <i>&quot;name&quot;</i> specifies the name which will appear within the menu for the given item, and additionally any <i>arguments</i> needed by the <i>built-in_command</i> . The Popup definition ends with the keyword EndPopup. Sub-menus can be created by calling the Popup built-in within another Popup declaration, as long as that sub-menu was defined earlier in the configuration file.</p> <p>Shortcut keys may be specified in the menu definition by preceding a character with an ampersand. The ampersand will not be displayed, but the character after it will be displayed at the right side of the same entry. and if the user presses the corresponding key, then that item will be activated as if it had been clicked upon. Only alphanumeric characters may be used as shortcut keys. The shift state of the keyboard is ignored when testing shortcut characters. Shortcut keys are not operative unless MENU_HOTKEYS was defined when building AfterStep. If WINDOWLIST_HOTKETS was also defined, then hot keys are automatically added to the WindowList when it is displayed. When calling a previously defined menu or a menu from a key-stroke combination, Popup is simply used as a built-in command with the <i>&quot;name&quot;</i> referring to the previously defined Popup definitions name.</p> <p>Popups can be bound to keys through the use of the key modifier. Popups can be operated without using the mouse by binding to keys, and operating via the up arrow, down arrow, and enter keys. Refer to the <i>feel.name</i> files and below in EXAMPLES for examples.</p>    </dd> 
<dt>PutOnBack</dt> 
<dd> <p>Moves the target window to the bottom of its layer, or down one layer if it is already at the bottom.</p>   </dd> 
<dt>PutOnTop</dt> 
<dd> <p>Moves the target window to the top of its layer, or up one layer if it is already at the top.</p>   </dd> 
<dt>QuickRestart <i>look|feel|look+feel</i> </dt> 
<dd> <p>Causes AfterStep to reload specified config.</p>   </dd> 
<dt>Quit [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Exits <b>afterstep</b> , generally causing X to exit too.</p>    </dd> 
<dt>Raise [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Allows the user to raise a window.</p>   </dd> 
<dt>RaiseLower [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Alternately raises and lowers a window; i.e. if it's raised, the window will lower, and vice versa.</p>   </dd> 
<dt>Refresh [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Causes all windows on the screen to re-draw themselves.</p>    </dd> 
<dt>Resize [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Allows the user to resize a window.</p>   </dd> 
<dt>Restart <i>&quot;name&quot;</i> <i>WindowManagerName</i> </dt> 
<dd> <p>Restarts <i>X(1)</i> with the given <i>WindowManagerName</i> . If <i>WindowManagerName</i> is <b>afterstep</b> , then this forces <b>afterstep</b> to reread all of its configuration files and reinitiate the session. If <i>WindowManagerName</i> is not in the default search path, then the full path name should be given.</p>   </dd> 
<dt>RestartModuleByName</dt> 
<dd> <p>Restarts AfterStep modules with a provided matching name.</p>   </dd> 
<dt>RestartModuleList</dt> 
<dd> <p>Restarts all AfterStep modules.</p>   </dd> 
<dt>SET_FLAGS</dt> 
<dd> <p>Do not use. Reserved for use by AfterStep modules to set communication flags - identifying which messages module wishes to receive.</p>   </dd> 
<dt>SET_MASK</dt> 
<dd> <p>Do not use. Reserved for use by AfterStep modules.</p>   </dd> 
<dt>SET_NAME</dt> 
<dd> <p>Do not use. Reserved for use by AfterStep modules to identify themselves to AfterStep.</p>   </dd> 
<dt>SaveWorkspace <i>&quot;name&quot; file_name</i> </dt> 
<dd> <p>Write list of presently running applications with its position and desktop number into specified file. You can run this file at a later time as a shell script to restore state of the desktop. Note this does not work for many applications that does not provide needed ICCCM properties on its windows.</p>   </dd> 
<dt>Scroll <i>horizontal vertical</i> </dt> 
<dd> <p>Scrolls the desktop's view by <i>horizontal</i> pages in the x-direction, and <i>vertical</i> pages in the y-direction. Either or both entries may be negative. Both <i>horizontal</i> and <i>vertical</i> values are expressed in percent of pages, so 100 would be one full page. Normally, scrolling stops at the edge of the desktop. If the <i>horizontal</i> and <i>vertical</i> values are multiplied by 1000, then scrolling will wrap around at the edge of the desktop.</p> <p>The scroll function should not be called from pop-up menus.</p>   </dd> 
<dt>Send_WindowList</dt> 
<dd> <p>This Function is used by modules to obtain list of open windows.</p>   </dd> 
<dt>Set</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>SetLayer <i>layer</i> </dt> 
<dd> <p>Moves the target window to layer <i>layer</i> .</p>   </dd> 
<dt>Shade [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Emulates the MacOS WindowShade feature. Once activated the window will become a titlebar only.</p>   </dd> 
<dt>SignalReloadGTKRCFile</dt> 
<dd> <p>Forces all GTK apps to reload the gtkrc files.</p>   </dd> 
<dt>Size <i>width</i> <i>height</i> </dt> 
<dd> <p>Sets the size of the associated button, overriding any other size consideration.</p> <p>The <b>Wharf</b> button size depends on several things. The order of precedence is:</p> <p> <br/> 1) Size definition 2) MaxSwallow'd window size 3) <i>WharfPixmap</i> size 4) Use 64x64.</p> <p>This is a Wharf specific Function.</p>   </dd> 
<dt>SmallMiniPixmap <i>pixmap</i> </dt> 
<dd> <p>Specifies a given pixmap to display to the left of the menu item which invokes this menu, or in the title of this menu. Used in menu entries instead of MiniPixmap; scales-down pixmap images to the smallest size. It is sized based-on the Menu font size plus eight pixels; width is calculated to keep proportionality.</p> <p>See Also: MiniPixmap, LargeMiniPixmap, MenuMiniPixmaps.</p>   </dd> 
<dt>Stick [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Makes a window sticky (stays on screen when desks/views are switched) if it is not already sticky, or non-sticky if it is already sticky.</p>   </dd> 
<dt>StopModuleList</dt> 
<dd> <p>Stops all AfterStep modules.</p>    </dd> 
<dt>Swallow &quot; <i>window-name</i> &quot; <i>command</i> </dt> 
<dd> <p>Causes <b>Wharf</b> to run <i>command</i> , capture the first window whose name or resource is <i>window-name</i> , and display it in the associated button. The application window will be shrunk to fit the size of the button.</p> <p>This is a Wharf specific Function.</p>   </dd> 
<dt>SwallowModule &quot; <i>window-name</i> &quot; <i>command</i> </dt> 
<dd> <p>Like <i>Swallow</i> , except the <i>command</i> is an AfterStep module.</p> <p>This is a Wharf specific Function.</p>   </dd> 
<dt>SwallowWindow <i>&quot;pattern&quot; shell_command</i> </dt> 
<dd> <p>will cause already opened window to be swallowed, while just Swallow will run application, if there are no windows matching pattern</p>    </dd> 
<dt>TakeFrameShot <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Grabs screenshot of the client window including frame decorations and save it in specifyed files.</p>   </dd> 
<dt>TakeScreenShot <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Grabs screenshot of the entire screen and save it in specifyed files.</p>   </dd> 
<dt>TakeWindowShot <i>&quot;name&quot; filename</i> </dt> 
<dd> <p>Grabs screenshot of the client window excluding frame decorations and save it in specifyed files.</p>   </dd> 
<dt>Test</dt> 
<dd> <p>Do not use. Internal function.</p>   </dd> 
<dt>Title <i>&quot;name&quot;</i> </dt> 
<dd> <p>Insert a title line of heading <i>name</i> into a popup or menu.</p>   </dd> 
<dt>ToggleLayer <i>layer1</i> <i>layer2</i> </dt> 
<dd> <p>Specifies that if the window is in <i>layer1</i> , it should be placed in <i>layer2</i> . Otherwise, it is placed in <i>layer1</i> . In either case, the window will be placed on top of other windows in the target layer.</p>   </dd> 
<dt>TogglePage [ <i>&quot;name&quot;</i> ]</dt> 
<dd> <p>Temporarily disables <i>EdgeScroll</i> . Edge scrolling can be re-enabled by calling this again.</p>   </dd> 
<dt>Transient</dt> 
<dd> <p>Specifies that this button will not perform any action, will not be pushable, and will not have an associated balloon.</p>     </dd> 
<dt>UNLOCK</dt> 
<dd> <p>Do not use. Internal function.</p>   </dd> 
<dt>Wait <i>app_name</i> </dt> 
<dd> <p>This is intended to be used in <b>afterstep</b> functions only. It causes execution of a function to pause until a new window named <i>app_name</i> appears. <b>afterstep</b> remains fully functional during a wait. This is particularly useful in the InitFunction and RestartFunction, if you are trying to start windows on specific desktops.</p>   </dd> 
<dt>WarpBack [ <i>&quot;name&quot; window_name</i> ]</dt> 
<dd> <p>Same as <i>ChangeWindowDown</i> , but uniconifies any iconified windows as it focuses on them.</p>   </dd> 
<dt>WarpFore [ <i>&quot;name&quot; window_name</i> ]</dt> 
<dd> <p>Same as <i>ChangeWindowUp</i> , but uniconifies any iconified windows as it focuses on them.</p>   </dd> 
<dt>WindowList [ <i>arg1 arg2</i> ]</dt> 
<dd> <p>Specifies the internal popup menu in which the titles of each open application are displayed, should be popped up. Selecting an item from the list will cause the current desk to switch to the application's desk, and will raise it if it's behind other windows. If the application is currently iconified, then it will be de-iconified normally.</p> <p>Generally, if <i>arg1</i> is an even number, then the windows will be listed using the window name (the name that shows up in the title-bar); if <i>arg1</i> is an odd number, then the window's icon name is used.</p> <p>Specifically, if <i>arg1</i> is 0, 1 or 2, then all windows on all desks will be shown. If <i>arg1</i> is 2 or 3, then only windows on the current desk will be shown. If <i>arg1</i> is 4 or 5, then only windows on the desk number specified with <i>arg2</i> , will be shown. Windows which have WindowListSkip specified in their style will not be listed in the window list.</p>   </dd> 
<dt>WindowsDesk <i>new_desk</i> [10000]</dt> 
<dd> <p>Moves the selected window to the desktop specified as <i>new_desk</i> . If second argument is set to 10000 then first is treated as relative desktop number.</p>     </dd>
</dl>
