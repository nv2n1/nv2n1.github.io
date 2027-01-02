---
title: "labwc-actions(5)"
name: "labwc-actions"
section: "5"
letter: "l"
url: "/docs/linux/man/5-labwc-actions/"
description: "labwc – actions"
---

<p>labwc – actions</p> <h2>ACTIONS</h2>
<p>Actions are used in menus and keyboard/mouse bindings.</p>
<p><b>&lt;action name=&quot;Close&quot; /&gt;</b></p>
<p>Close top-most window.</p>
<p><b>&lt;action name=&quot;Kill&quot; /&gt;</b></p>
<p>Kill the process associated with the current window by sending it the SIGTERM signal.</p>
<p><b>&lt;action name=&quot;Execute&quot; command=&quot;value&quot; /&gt;</b></p>
<p>Execute command. Note that in the interest of backward compatibility, labwc supports &lt;execute&gt; as an alternative to &lt;command&gt; even though openbox documentation states that it is deprecated. Note: Tilde (~) is expanded in the command before passing to execvp().</p>
<p><b>&lt;action name=&quot;Exit&quot; /&gt;</b></p>
<p>Exit labwc.</p>
<p><b>&lt;action name=&quot;Focus&quot; /&gt;</b></p>
<p>Give focus to window under cursor.</p>
<p><b>&lt;action name=&quot;Unfocus&quot; /&gt;</b></p>
<p>Remove focus from the window that is currently focused.</p>
<p><b>&lt;action name=&quot;Raise&quot; /&gt;</b></p>
<p>Restack the current window above other open windows.</p>
<p><b>&lt;action name=&quot;Lower&quot; /&gt;</b></p>
<p>Restack the current window below other open windows.</p>
<p><b>&lt;action name=&quot;Iconify&quot; /&gt;</b></p>
<p>Iconify (minimize) focused window.</p>
<p><b>&lt;action name=&quot;Move&quot; /&gt;</b></p>
<p>Begin interactive move of window under cursor.</p>
<p><b>&lt;action name=&quot;MoveToEdge&quot; direction=&quot;value&quot; snapWindows=&quot;value&quot; /&gt;</b></p>
<p>Move window until it hits the next edge.</p><p><b>direction</b> [left|up|right|down] Direction in which to move.</p>
<p><b>snapWindows</b> [yes|no] Move window until it hits an edge of another window or screen edge. If set to &quot;no&quot;, only move to the next screen edge. Default is yes.</p> <p><b>&lt;action name=&quot;Resize&quot; direction=&quot;value&quot; /&gt;</b></p>
<p>Begin interactive resize of window under cursor.</p><p><b>direction</b> [up|down|left|right|up-left|up-right|down-left|down-right] Edge or corner from which to start resizing. If this is not provided, the direction is inferred from the cursor position.</p> <p><b>&lt;action name=&quot;ResizeRelative&quot; left=&quot;&quot; right=&quot;&quot; top=&quot;&quot; bottom=&quot;&quot; /&gt;</b></p>
<p>Resize window relative to its current size. Values of left, right, top or bottom tell how much to resize on that edge of window, positive values grow window, negative shrink window.</p>
<p><b>&lt;action name=&quot;GrowToEdge&quot; direction=&quot;value&quot; /&gt;</b></p>
<p>Resize window to fill the space between its edge and any other window edge.</p><p><b>direction</b> [left|up|right|down] Direction in which to grow.</p> <p><b>&lt;action name=&quot;ShrinkToEdge&quot; direction=&quot;value&quot; /&gt;</b></p>
<p>Reverse of GrowToEdge. Shrinks by a maximum of 50%.</p><p><b>direction</b> [left|up|right|down] Direction in which to shrink.</p> <p><b>&lt;action name=&quot;MoveTo&quot; x=&quot;&quot; y=&quot;&quot; /&gt;</b></p>
<p>Move to position (x, y).</p>
<p><b>&lt;action name=&quot;ResizeTo&quot; width=&quot;&quot; height=&quot;&quot; /&gt;</b></p>
<p>Resize window.</p><p><b>width</b> The width to resize the window to in pixels.</p>
<p><b>height</b> The height to resize the window to in pixels.</p> <p><b>&lt;action name=&quot;MoveToCursor&quot; /&gt;</b></p>
<p>Move to be centered on cursor. Tries to prevent any part of the window from going off-screen. This action is deprecated from v0.7.3. To ensure your config works in future labwc releases, please use:</p><p><b>&lt;action name=&quot;AutoPlace&quot; policy=&quot;cursor&quot;&gt;</b></p> <p><b>&lt;action name=&quot;MoveRelative&quot; x=&quot;&quot; y=&quot;&quot; /&gt;</b></p>
<p>Move window relative to its current position. Positive value of x moves it right, negative left. Positive value of y moves it down, negative up.</p>
<p><b>&lt;action name=&quot;ToggleSnapToEdge&quot; direction=&quot;value&quot; combine=&quot;value&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;SnapToEdge&quot; direction=&quot;value&quot; combine=&quot;value&quot; /&gt;</b></p>
<p>Resize window to fill half or quarter the output in the given direction.</p><p><b>direction</b> [up|down|left|right|up-left|up-right|down-left|down-right|center]</p>
<p>Direction in which to snap the window.</p>
<p><b>combine</b> [yes|no]</p>
<p>Allows to snap a window to an output corner by combining two directions. For example, snapping a window to <b>right</b> and then to <b>up</b> places it in the <b>up-right</b> quarter of the output. Default is no.</p>
<p>ToggleSnapToEdge additionally toggles the active window between tiled to the given direction and its untiled position.</p> <p><b>&lt;action name=&quot;ToggleSnapToRegion&quot; region=&quot;value&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;SnapToRegion&quot; region=&quot;value&quot; /&gt;</b></p>
<p>Resize and move active window according to the given region.</p><p>ToggleSnapToRegion additionally toggles the active window between tiled to the given region and its untiled position.</p>
<p>See labwc-config(5) for further information on how to define regions.</p> <p><b>&lt;action name=&quot;UnSnap&quot; /&gt;</b></p>
<p>Resize and move the active window back to its untiled or unmaximized position if it had been maximized or tiled to a direction or region.</p>
<p><b>&lt;action name=&quot;NextWindow&quot; workspace=&quot;current&quot; output=&quot;all&quot; identifier=&quot;all&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;PreviousWindow&quot; workspace=&quot;current&quot; output=&quot;all&quot; identifier=&quot;all&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;NextWindowImmediate&quot; workspace=&quot;current&quot; output=&quot;all&quot; identifier=&quot;all&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;PreviousWindowImmediate&quot; workspace=&quot;current&quot; output=&quot;all&quot; identifier=&quot;all&quot; /&gt;</b> <br/> Cycle focus to next/previous window, respectively.</p>

<p>Default keybinds for NextWindow and PreviousWindow are Alt-Tab and Shift-Alt-Tab. While cycling through windows, the arrow keys move the selected window forwards/backwards and the escape key halts the cycling.</p><p>NextWindowImmediate and PreviousWindowImmediate skip the Window Switcher and OSD, useful for binding to keys without modifiers.</p>
<p><b>workspace</b> [all|current] This determines whether to cycle through windows on all workspaces or the current workspace. Default is &quot;current&quot;.</p>
<p><b>output</b> [all|focused|cursor] This determines whether to cycle through windows on all outputs, the focused output, or the output under the cursor. Default is &quot;all&quot;.</p>
<p><b>identifier</b> [all|current] This determines whether to cycle through all windows or only windows of the same application as the currently focused window. Default is &quot;all&quot;.</p> <p><b>&lt;action name=&quot;Reconfigure&quot; /&gt;</b></p>
<p>Re-load configuration and theme files.</p>
<p><b>&lt;action name=&quot;ShowMenu&quot; menu=&quot;root-menu&quot; /&gt;</b></p>
<p>Show a menu.</p>
 <pre>&lt;action name=&quot;ShowMenu&quot; menu=&quot;MENU&quot;&gt;
  &lt;atCursor&gt;yes|no&lt;/atCursor&gt;
  &lt;position&gt;
    &lt;x&gt;X&lt;/x&gt;
    &lt;y&gt;Y&lt;/y&gt;
  &lt;/position&gt;
&lt;/action&gt;</pre> 
<p><b>menu</b> The name of the menu to show. The menus &quot;root-menu&quot;, &quot;client-menu&quot;, &quot;client-send-to-menu&quot; and &quot;client-list-combined-menu&quot; are guaranteed to exist, but others may be defined explicitly. See labwc-menu(5) for more information.</p><p><b>atCursor</b> [yes|no] When opening a menu, open the menu at the location of the mouse cursor. When set to no, the menu will appear at the upper-left corner of the window associated with the action or underneath the window button that opened the menu. Default is yes.</p>
<p><b>position</b> Show the menu in the specified position on the monitor that has cursor focus, see below.</p>
<p>The position tag has two sub-tags. &lt;x&gt; and &lt;y&gt; specify a position and take either a pixel value, the string &quot;center&quot; which will center the menu in that dimension, or a relative value specified as a percentage A relative value is interpreted in terms of the monitor the menu will be shown on, and will be relative to the left/top edge of the menu window and monitor for positive values, and to the right/bottom edge for negative values.</p>
<p>The example below demonstrates how the 'root-menu' can be opened from a bottom aligned panel using the command `wtype -M logo -k Space`:</p>  <pre>&lt;keybind key=&quot;W-Space&quot;&gt;
  &lt;action name=&quot;ShowMenu&quot;&gt;
  &lt;menu&gt;root-menu&lt;/menu&gt;
  &lt;position&gt;
    &lt;x&gt;0&lt;/x&gt;
    &lt;y&gt;-0&lt;/y&gt;
  &lt;/position&gt;
  &lt;/action&gt;
&lt;/keybind&gt;</pre> <p><b>&lt;action name=&quot;SetDecorations&quot; decorations=&quot;value&quot; forceSSD=&quot;no&quot; /&gt;</b></p>
<p>Set decorations of focused window.</p><p><b>decorations</b> [full|border|none] <b>full</b> enables the whole server side decorations. With <b>border</b>. only the borders and invisible resize area are enabled. <b>none</b> disables everything.</p>
<p><b>forceSSD</b> [yes|no] If this is no, this action will be ignored for windows that have client side decorations if it would increase the amount of decoration. Default is no.</p> <p><b>&lt;action name=&quot;ToggleDecorations&quot; /&gt;</b></p>
<p>Toggle decorations of focused window.</p><p>This is a 3-state action which can be executed multiple times:</p>
<ul> <li>Only the titlebar will be hidden, borders and resize area are kept</li> <li>Remaining decorations will be disabled</li> <li>Decorations will be shown normally</li>
</ul>
<p>By disabling the theme configuration 'keepBorder' the first step will be removed and the action only toggles between on and off.</p> <p><b>&lt;action name=&quot;ToggleFullscreen&quot; /&gt;</b></p>
<p>Toggle fullscreen state of focused window.</p>
<p><b>&lt;action name=&quot;ToggleMaximize&quot; direction=&quot;value&quot; /&gt;</b></p>
<p>Toggle maximize state of focused window. Supported directions are &quot;both&quot; (default), &quot;horizontal&quot;, and &quot;vertical&quot;.</p>
<p><b>&lt;action name=&quot;Maximize&quot; direction=&quot;value&quot; /&gt;</b></p>
<p>Maximize focused window in the direction(s) specified. Supported directions are &quot;both&quot; (default), &quot;horizontal&quot;, and &quot;vertical&quot;.</p>
<p><b>&lt;action name=&quot;UnMaximize&quot; direction=&quot;value&quot; /&gt;</b></p>
<p>Unmaximize focused window in the direction(s) specified and return it to its pre-maximized dimensions. Supported directions are &quot;both&quot; (default), &quot;horizontal&quot;, and &quot;vertical&quot;.</p>
<p><b>&lt;action name=&quot;ToggleAlwaysOnTop&quot; /&gt;</b></p>
<p>Toggle always-on-top of focused window.</p>
<p><b>&lt;action name=&quot;ToggleAlwaysOnBottom&quot; /&gt;</b></p>
<p>Toggle between layers 'always-on-bottom' and 'normal'. When a window is in the 'always-on-bottom' layer, it is rendered below all other top-level windows. It is anticipated that this action will be useful when defining window-rules for desktop-management tools that do not support the wlr-layer-shell protocol.</p>
<p><b>&lt;action name=&quot;ToggleOmnipresent&quot; /&gt;</b></p>
<p>Toggle omnipresent (visible on all workspaces / sticky) for the focused window.</p>
<p><b>&lt;action name=&quot;ToggleKeybinds&quot; /&gt;</b></p>
<p>Stop handling keybinds/mousebinds other than ToggleKeybinds itself. This can be used to allow A-Tab and similar keybinds/mousebinds to be delivered to Virtual Machines, VNC clients or nested compositors. A second call will restore all original keybinds/mousebinds.</p><p>This action will only affect the window that had keyboard focus when the binding was executed. Thus when switching to another window, all the usual keybinds will function again until switching back to the original window. There can be multiple windows with this mode set.</p> <p><b>&lt;action name=&quot;ToggleTearing&quot; /&gt;</b></p>
<p>Toggles tearing for the focused window between enabled and disabled. This overrides the preference (tearing hint) from the focused window.</p><p>Requires the config option 'allowTearing'. When 'allowTearing' is set to 'fullscreen' or 'fullscreenForced', tearing will still only be enabled if the active window is in fullscreen mode.</p> <p><b>&lt;action name=&quot;FocusOutput&quot; output=&quot;HDMI-A-1&quot; direction=&quot;value&quot; wrap=&quot;no&quot; /&gt;</b></p>
<p>Give focus to topmost window on other output and warp the cursor to the center of the window.</p><p>If <b>output</b> is specified, the focus is given to the specified output and <b>direction</b> is ignored. If <b>output</b> is omitted, <b>direction</b> may be one of &quot;left&quot;, &quot;right&quot;, &quot;up&quot; or &quot;down&quot; to indicate that the focus should be given to the next output in that direction (if one exists).</p>
<p><b>wrap</b> [yes|no] When using the direction attribute, wrap around from right-to-left or top-to-bottom, and vice versa. Default is no.</p>
<p>If the target output does not contain any windows, the cursor will be centered on the output.</p> <p><b>&lt;action name=&quot;MoveToOutput&quot; output=&quot;HDMI-A-1&quot; direction=&quot;value&quot; wrap=&quot;no&quot; /&gt;</b></p>
<p>Moves active window to other output, unless the window state is fullscreen.</p><p>If <b>output</b> is specified, the window will be sent directly to the specified output and <b>direction</b> is ignored. If <b>output</b> is omitted, <b>direction</b> may be one of &quot;left&quot;, &quot;right&quot;, &quot;up&quot; or &quot;down&quot; to indicate that the window should be moved to the next output in that direction (if one exists).</p>
<p><b>wrap</b> [yes|no] When using the direction attribute, wrap around from right-to-left or top-to-bottom, and vice versa. Default is no.</p> <p><b>&lt;action name=&quot;FitToOutput&quot; /&gt;</b></p>
<p>Resizes active window size to width and height of the output when the window size exceeds the output size.</p>
<p><b>&lt;action name=&quot;GoToDesktop&quot; to=&quot;value&quot; wrap=&quot;yes&quot; toggle=&quot;no&quot; /&gt;</b></p>
<p>Switch to workspace.</p><p><b>to</b> The workspace to switch to. Supported values are &quot;current&quot;, &quot;last&quot;, &quot;left&quot;, &quot;right&quot;, &quot;left-occupied&quot;, &quot;right-occupied&quot; or the full name of a workspace or its index (starting at 1) as configured in rc.xml.</p>
<p><b>wrap</b> [yes|no] Wrap around from last desktop to first, and vice versa. Default is yes.</p>
<p><b>toggle</b> [yes|no] Toggle to “last” if already on the workspace that would be the actual destination. Default is no.</p> <p><b>&lt;action name=&quot;SendToDesktop&quot; to=&quot;value&quot; follow=&quot;yes&quot; wrap=&quot;yes&quot; /&gt;</b></p>
<p>Send active window to workspace.</p><p><b>to</b> The workspace to send the window to. Supported values are the same as for GoToDesktop.</p>
<p><b>follow</b> [yes|no] Also switch to the specified workspace. Default is yes.</p>
<p><b>wrap</b> [yes|no] Wrap around from last desktop to first, and vice versa. Default is yes.</p> <p><b>&lt;action name=&quot;VirtualOutputAdd&quot; output_name=&quot;value&quot; /&gt;</b></p>
<p>Add virtual output (headless backend).</p><p>For example, it can be used to overlay virtual output on real output, but with a different resolution (this can be done with `wlr-randr` or `wdisplays`). After that, virtual output can be selected for screen sharing (casting), effectively sharing only the region of the screen.</p>
<p>It must be noted that overlaying virtual output and real output is not endorsed or explicitly supported by wlroots. For example, after configuring virtual output, real output must be reconfigured as well (for the overlay configuration to work correctly). This is the example configuration:</p>  <pre>&lt;keybind key=&quot;W-v&quot;&gt;
  &lt;action name=&quot;VirtualOutputAdd&quot; output_name=&quot;ScreenCasting&quot; /&gt;
  &lt;action name=&quot;Execute&quot; command='sh -c &quot;wlr-randr --output ScreenCasting --pos 0,0 --scale 2 --custom-mode 3840x2110; wlr-randr --output eDP-1 --pos 0,0 --scale 2 --mode 3840x2160&quot;' /&gt;
&lt;/keybind&gt;
&lt;keybind key=&quot;W-c&quot;&gt;
  &lt;action name=&quot;VirtualOutputRemove&quot; /&gt;
&lt;/keybind&gt;</pre> 
<p>Note that the vertical resolution of &quot;ScreenCasting&quot; output is just 50px smaller than &quot;eDP-1&quot; output to cut off bottom panel from screen sharing.</p><p>Virtual output is also useful for extending the desktop to (maybe mobile) remote systems like tablets. E.g. simply adding a virtual output, attaching wayvnc to it and running a VNC client on the remote system.</p>
<p><b>output_name</b> The name of virtual output. Providing virtual output name is beneficial for further automation. Default is &quot;HEADLESS-X&quot;.</p> <p><b>&lt;action name=&quot;VirtualOutputRemove&quot; output_name=&quot;value&quot; /&gt;</b></p>
<p>Remove virtual output (headless backend).</p><p><b>output_name</b> The name of virtual output. If not supplied, will remove the last virtual output added.</p> <p><b>&lt;action name=&quot;AutoPlace&quot; policy=&quot;value&quot; /&gt;</b></p>
<p>Reposition the window according to the desired placement policy.</p><p><b>policy</b> [automatic|cursor|center|cascade] Use the specified policy, which has the same meaning as the corresponding value for <b>&lt;placement&gt;&lt;policy&gt;</b>. Default is automatic.</p> <p><b>&lt;action name=&quot;Shade&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;Unshade&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;ToggleShade&quot; /&gt;</b></p>
<p>Set, unset, or toggle, respectively, the &quot;shaded&quot; state of the active window. When shaded, window contents are hidden, leaving only the titlebar visible. Full-screen windows or those without server-side decorations (including those for which the server-side titlebar has been hidden) are not eligible for shading.</p>
<p><b>&lt;action name=&quot;WarpCursor&quot; to=&quot;output&quot; x=&quot;center&quot; y=&quot;center&quot; /&gt;</b></p>
<p>Warp the cursor to a position relative to the active output or window.</p><p><b>to</b> [output|window] Specifies the target area of the warp. Default is &quot;output&quot;</p>
<p><b>x</b> [center|value] Specifies the horizontal warp position within the target area. &quot;center&quot;: Moves the cursor to the horizontal center of the target area. Positive or negative integers warp the cursor to a position offset by the specified number of pixels from the left or right edge of the target area, respectively. Default is &quot;center&quot;</p>
<p><b>y</b> [center|value] Equivalent for the vertical warp position within the target area. Default is &quot;center&quot;</p> <p><b>&lt;action name=&quot;HideCursor&quot; /&gt;</b></p>
<p>Hide the pointer or stylus cursor. The cursor becomes visible again on following pointer actions, stylus actions or touchpad gestures. Use together with the WarpCursor action to not just hide the cursor but to additionally move it away to prevent e.g. hover effects.</p>
<p><b>&lt;action name=&quot;EnableScrollWheelEmulation&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;DisableScrollWheelEmulation&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;ToggleScrollWheelEmulation&quot;&gt;</b></p>
<p>Enable, disable or toggle scroll wheel emulation on cursor motion, respectively. This can be useful for trackball mouses to use the rotating ball not just for moving the cursor, but also for (mouse wheel) scrolling.</p><p>See also <b>&lt;libinput&gt;&lt;scrollFactor&gt;</b> in labwc-config(5) for fine tuning the scroll speed.</p> <p><b>&lt;action name=&quot;EnableTabletMouseEmulation&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;DisableTabletMouseEmulation&quot; /&gt;</b> <br/> <b>&lt;action name=&quot;ToggleTabletMouseEmulation&quot;&gt;</b></p>
<p>Enable, disable or toggle mouse emulation for drawing tablets, respectively.</p>
<p><b>&lt;action name=&quot;ToggleMagnify&quot;&gt;</b></p>
<p>Toggle the screen magnifier on or off at the last magnification level used.</p>
<p><b>&lt;action name=&quot;ToggleShowDesktop&quot; /&gt;</b></p>
<p>Minimize all windows in the current workspace so that the desktop becomes visible. On calling the action again the hidden windows are unminimized, provided that - since the initial `ShowDesktop` - (a) no windows have been unminimized; (b) workspaces have not been switched; and (c) no new applications have been started.</p>
<p><b>&lt;action name=&quot;ZoomIn&quot;&gt;</b> <br/> <b>&lt;action name=&quot;ZoomOut&quot;&gt;</b></p>
<p>Increase or decrease the magnification level for the screen magnifier. If the magnifier is currently off, ZoomIn will enable it at the lowest magnification, equal to (1 + the magnifier increment set in the theme). If the magnifier is on and at the lowest magnification, ZoomOut will turn it off.</p>
<p><b>&lt;action name=&quot;None&quot; /&gt;</b></p>
<p>If used as the only action for a binding: clear an earlier defined binding.</p>
<p><b>&lt;action name=&quot;DebugToggleKeyStateIndicator&quot; /&gt;</b></p>
<p>Toggle visibility of key-state on-screen display (OSD). Note: This is for debugging purposes only.</p> <h2>CONDITIONAL ACTIONS</h2>
<p>Actions that execute other actions. Used in keyboard/mouse bindings.</p>
<p><b>&lt;action name=&quot;If&quot;&gt;</b></p>
<p>This action will execute one set of actions if the focused window matches the criteria, or another if it does not.</p><p>The arguments are as follows:</p>
 <pre>&lt;action name=&quot;If&quot;&gt;
  &lt;query /&gt;
  &lt;prompt message=&quot;&quot; /&gt;
  &lt;then&gt;&lt;action /&gt;&lt;/then&gt;
  &lt;else&gt;&lt;action /&gt;&lt;/else&gt;
&lt;/action&gt;</pre> <p><b>query</b></p>
<p>Define a query with zero or more conditions. All conditions must be evaluated as true in order for the window to match this query. Multiple queries can be defined.</p><p>Pattern matching is done according to <a href="/docs/linux/man/7-glob/">glob</a>(7) and is case-insensitive.</p>
<p>Conditions are as follows:</p>
<p><b>identifier</b></p>
<p>XDG shell app_id for Wayland clients, WM_CLASS for XWayland clients.</p>
<p><b>title</b></p>
<p>XDG shell title for Wayland clients, WM_NAME for XWayland clients.</p>
<p><b>type</b></p>
<p>Internal heuristics for Wayland clients, NET_WM_WINDOW_TYPE for XWayland clients.</p>
<p><b>shaded</b> [yes|no]</p>
<p>Whether or not the client is rolled up.</p>
<p><b>maximized</b> [both|horizontal|vertical|none]</p>
<p>Whether the client is maximized along both axes, the horizontal axis only, the vertical axis only, or neither axis (none).</p>
<p><b>iconified</b> [yes|no]</p>
<p>Whether or not the client is iconified.</p>
<p><b>focused</b> [yes|no]</p>
<p>Whether or not the client is focused.</p>
<p><b>omnipresent</b> [yes|no]</p>
<p>Whether or not the client is visible on all desktops.</p>
<p><b>desktop</b></p>
<p>The desktop the client is currently on. This can be the number or name of a desktop, or special relative values &quot;current&quot;, &quot;other&quot;, &quot;left&quot;, &quot;right&quot;, &quot;left-occupied&quot;, &quot;right-occupied&quot; or &quot;last&quot;. The &quot;left&quot; , &quot;right&quot;, &quot;left-occupied&quot; and &quot;right-occupied&quot; directions will not wrap.</p>
<p><b>tiled</b> [up|right|down|left|up-left|up-right|down-left|down-right|center|any]</p>
<p>Whether the client is tiled (snapped) along the indicated screen edge.</p>
<p><b>tiled_region</b></p>
<p>Whether the client is tiled (snapped) to the indicated region. The indicated region may be a glob.</p>
<p><b>decoration</b> [full|border|none]</p>
<p>Whether the client has full server-side decorations, borders only, or no server-side decorations.</p>
<p><b>monitor</b> [current|left|right|&lt;monitor_name&gt;]</p>
<p>Whether the client is on a monitor relative to the to the currently focused monitor (current, left, or right) or on a monitor with the supplied &lt;monitor_name&gt;.</p>
<p>This argument is optional.</p> <p><b>prompt</b></p>
<p>Display a yes/no prompt dialog (labnag by default). If 'yes' is selected, the <b>then</b> branch will be taken; and similarly with 'no' and <b>else</b>. This argument is optional. Note that the syntax is different to that of Openbox where a prompt element is not tied to If-actions but would just be a child of the downstream action. The reason for this difference is increased flexibility and functionality gained by optionally using an <b>else</b> branch.</p> <pre>&lt;keybind key=&quot;W-q&quot;&gt;
  &lt;action name=&quot;If&quot;&gt;
    &lt;prompt message=&quot;Quit?&quot; /&gt;
    &lt;then&gt;
      &lt;action name=&quot;Exit&quot; /&gt;
    &lt;/then&gt;
  &lt;/action&gt;
&lt;/keybind&gt;</pre> <p><b>then</b></p>
<p>A list of actions to be executed if the window matches any query. This argument is optional.</p>
<p><b>else</b></p>
<p>A list of actions to be executed if the window does not match any query. This argument is optional.</p> <p><b>&lt;action name=&quot;ForEach&quot;&gt;</b></p>
<p>Identical to &quot;If&quot; action, but applies to all windows, not just the focused one.</p><p>The <b>ForEach</b> action has another optional <b>none</b> branch which gets executed when no window has been matched by the query. This allows for example to implement a run-or-raise functionality.</p> <h2>SEE ALSO</h2>
<p>labwc(1), labwc-config(5), labwc-theme(5), <a href="/docs/linux/man/7-glob/">glob</a>(7)</p>
