---
title: "fluxbox-keys(5)"
name: "fluxbox-keys"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fluxbox-keys/"
description: "fluxbox-keys – keyboard shortcuts configuration for fluxbox(1)"
---

<p>fluxbox-keys – keyboard shortcuts configuration for <a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>~/.fluxbox/keys</code></pre><h2>SYNTAX</h2>
<p>Variable parameters are shown in emphasis: <i>argument</i></p>
<p>Optional parameters are shown in square brackets: [<i>argument</i>]</p>
<p>All other characters shown are required verbatim. Whitespace is required where shown, but it is fine to add more whitespace.</p> <h2>DESCRIPTION</h2>
<p>The keys file defines the keyboard shortcuts for <i><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</i>.</p>
<p>You can customize fluxbox’s key handling through the ~/.fluxbox/keys file. The file consists of lines of the basic format:</p>
<p><b>[</b><b></b><i>modifiers</i><b>] </b><b></b><i>key</i><b> :'command' [</b><b></b><i>arguments</i><b> </b><b></b><i>...</i><b>]</b></p>
<p>The space between the <i>key</i> and the <b>:</b> before the <i>command</i> is mandatory.</p>
<p>All modifiers and commands are case-insensitive. Some command arguments (especially those that will be passed to the shell) are case-sensitive. Some key names are case-sensitive.</p>
<p>Lines beginning with a <i>#</i> or <i>!</i> are considered comments and are unread by fluxbox.</p>
<p>You will need to “reload” fluxbox after editing the keys file so it picks up your change.</p> <h2>MODIFIERS</h2>
<p>You can get a list of possible modifiers by calling ‘xmodmap -pm’. This also shows you to which keys the modifiers are mapped, but the following modifiers are most commonly used:</p>
<p><b>Shift Control Mod1 Mod4</b></p>
<p>where <b>Mod1</b> is the Alt key on the PC keyboard and <b>Mod4</b> is usually a key branded with a familiar company logo.</p>
<p>There are also some special modifiers that refer to mouse button events</p> <p><b>OnDesktop</b></p>
<p>The mouse cursor is over the desktop (root window), and not any window.</p>
<p><b>OnToolbar</b></p>
<p>The mouse cursor is over the toolbar (which is normally at the bottom of the screen).</p>
<p><b>OnWindow</b></p>
<p>The mouse cursor is over a window.</p>
<p><b>OnTitlebar</b></p>
<p>The mouse cursor is over a window’s titlebar.</p>
<p><b>OnTab</b></p>
<p>The mouse cursor is over a tab.</p>
<p><b>Double</b></p>
<p>Limits this action to double-clicks only.</p> <h3>Combining Modifiers</h3>
<p>To combine two or more modifiers, just list them (space-delimited) in any order.</p> <h2>KEYS</h2>
<p>You may specify a key by its key name (for example, <b>a</b> or <b>space</b>) or by its numeric keycode (for example, <b>38</b> or <b>0xf3</b>).</p>
<p>If you don’t know the name of a key, you can run <b><a href="/docs/linux/man/1-xev/">xev</a>(1)</b> in a terminal, push the key, and see the name in the output. If you have some &quot;special&quot; keys that do not produce a key name in the output of <b><a href="/docs/linux/man/1-xev/">xev</a>(1)</b>, you can just use the keycode (NOT the keysym!) in your keys file.</p>
<p>Commands can also be bound to mouse events (<i>N</i> denotes the number of the button, eg. <i>1</i> is the primary button, <i>4</i>/<i>5</i> are the wheel buttons):</p>
<p><b>MouseN</b></p>
<p>The mouse button <i>N</i> is pressed down and held.</p>
<p><b>ClickN</b></p>
<p>The mouse button <i>N</i> is clicked (pressed and released with no movement in between)</p>
<p><b>MoveN</b></p>
<p>The mouse button <i>N</i> is currently held, the bound action is triggered as often as the mouse moves.</p>
<p>There are some special &quot;keys&quot; that let you bind events to non-keyboard events:</p>
<p><b>ChangeWorkspace</b></p>
<p>Fires when the workspace changes. This can be used to change backgrounds or do anything else you like when you switch to a new workspace. See the <b>EXAMPLES</b> below for one idea.</p>

<p><br/>
<b>Warning</b></p><p>Use caution with this event! For example, do NOT bind this to any action that changes your current workspace. If you break your fluxbox with this feature, you get to keep the pieces.</p>
 <h2>CHAINING</h2>
<p>Key bindings can be chained in a fashion similar to Emacs key bindings using the syntax:</p>
<p><i>modifiers-1</i> <i>key-1</i> <i>modifiers-2</i> <i>key-2</i> :'command' [<i>arguments ...</i>]*</p>
<p>To abort a chained command part-way through typing it, press the &lt;ESC&gt; key.</p>
<p><b>To Bind CTRL+C CTRL+X (Which means, press CTRL+C then CTRL+X) to quit fluxbox</b>.</p>
 <pre>Control c Control x :Quit</pre>  <h2>KEYMODES</h2>
<p>A specific set of key mappings can be activated and de-activated on-the-fly using what are called keymodes. The syntax to define a mapping in a keymode is:</p>
<p><b></b><i>keymode</i><b>: </b><b></b><i>modifiers</i><b> </b><b></b><i>key</i><b> :'command' [</b><b></b><i>arguments</i><b> </b><b></b><i>...</i><b>]</b></p>
<p>Where <i>keymode</i> is any alpha-numeric string name.</p>
<p>When this keymode is activated (see the <b>KeyMode</b> command below), all bindings prefaced by that keymode name become active (and all other keybindings will be deactivated) until the keymode changes again.</p> <h2>COMMANDS</h2>
<p>Some commands have multiple names which are shown below as</p>
<p>CMD1 | CMD2</p>
<p>Related commands have been grouped below as</p>
<p>CMD1 / CMD2</p>
<p>The commands are broken up into sections as follows</p> 
<p>•Mouse Commands</p>

<p>•Window Commands</p>

<p>•Workspace Commands</p>

<p>•Menu Commands</p>

<p>•Window Manager Commands</p>

<p>•Special Commands</p> <h3>Mouse Commands</h3>
<p>These commands may only be bound to mouse buttons (plus modifiers), not keystrokes. In all cases, the action finishes when the mouse button is released.</p>
<p><b>StartMoving</b></p>
<p>Start dragging to move the window.</p>
<p><b>StartResizing</b> [<i>corner</i>]</p>
<p>Start dragging to resize the window as if you had grabbed the window at the specified <i>corner</i>.</p><p>By default <i>corner</i> is <b>BottomRight</b>, but may be overridden with one of:</p>
<p><b>NearestCorner NearestEdge NearestCornerOrEdge Center TopLeft Top TopRight Left Right BottomLeft Bottom BottomRight</b></p>
<p>If <b>NearestCornerOrEdge</b> is specified the size of the corner can also be specified to be the larger of one or two following numbers: [<i>pixel-size</i> [<i>percent-size</i>]] or <i>percent-size</i>%, where <i>percent-size</i> is the percentage of half the window width or height. If no size is given, it defaults to 50 pixels and 30%.</p> <p><b>StartTabbing</b></p>
<p>Start dragging to add this window to another’s tabgroup.</p>
<p><b>ActivateTab</b></p>
<p>Activates the tab underneath the mouse.</p> <h3>Window Commands</h3>
<p>These commands ordinarily affect only the currently focused window. The <b>OnWindow</b> modifier and <b>ForEach</b> command may affect the window that is used.</p>
<p><b>Minimize</b> | <b>MinimizeWindow</b> | <b>Iconify</b></p>
<p>Minimize the current window, equivalent to the window button.</p>
<p><b>Maximize</b> | <b>MaximizeWindow</b></p>
<p>Maximize the current window, equivalent to the window button.</p>
<p><b>MaximizeHorizontal</b> / <b>MaximizeVertical</b></p>
<p>Maximize the current window in one direction only, leaving the other dimension unchanged.</p>
<p><b>Fullscreen</b></p>
<p>Resize the window’s content to fit the whole screen, without any window decoration.</p>
<p><b>Raise</b> / <b>Lower</b></p>
<p>Reorder this window to the top or bottom of the window stack, within its current layer. See <i><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</i> for a discussion of layers.</p>
<p><b>RaiseLayer</b> / <b>LowerLayer</b> [<i>offset</i>]</p>
<p>Raise the window up to the layer above, or lower it to the layer below. See <i><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</i> for a discussion of layers.</p>
<p><b>SetLayer</b> <i>layer</i></p>
<p>Move the window to the specified layer. <i>layer</i> should be one of <b>AboveDock</b>, <b>Dock</b>, <b>Top</b>, <b>Normal</b>, <b>Bottom</b>, <b>Desktop</b>. See <i><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</i> for a discussion of layers.</p>
<p><b>Close</b></p>
<p>Close the current window, equivalent to the window button.</p>
<p><b>Kill</b> | <b>KillWindow</b></p>
<p>Close a window that’s not responding to <b>Close</b>, like using <b><a href="/docs/linux/man/1-xkill/">xkill</a>(1)</b>.</p>
<p><b>Shade</b> | <b>ShadeWindow</b></p>
<p>Toggle the <b>shaded</b> state of the current window, equivalent to the window button. A <b>shaded</b> window appears as only the title bar.</p>
<p><b>ShadeOn</b> / <b>ShadeOff</b></p>
<p>Set the <b>shaded</b> state of the window to On / Off.</p>
<p><b>Stick</b> | <b>StickWindow</b></p>
<p>Toggle the <b>sticky</b> state of the current window, equivalent to the window button. A <b>sticky</b> window is visible on all workspaces.</p>
<p><b>SetDecor</b> <i>decor</i></p>
<p>Sets which window decorations will be shown. <i>decor</i> has the same format as the ‘[Deco]’ parameter in the apps file. See <i><a href="/docs/linux/man/5-fluxbox-apps/">fluxbox-apps</a>(5)</i> for more info.</p>
<p><b>ToggleDecor</b></p>
<p>Toggles the presence of the window decorations (title bar, window buttons, and resize bar).</p>
<p><b>NextTab</b> / <b>PrevTab</b></p>
<p>Cycle to the next / previous tab in the current tab group.</p>
<p><b>Tab</b> <i>number</i></p>
<p>Cycle to the given tab in the current tab group, where <b>1</b> is the first tab. A negative <i>number</i> counts from the end of the tab group (<b>-1</b> is the last tab, <b>-2</b> is the next-to-last, etc.).</p>
<p><b>MoveTabRight</b> / <b>MoveTabLeft</b></p>
<p>Reorder the tabs in the current tab group, swapping the current tab with the one to the right / left.</p>
<p><b>DetachClient</b></p>
<p>Remove the current tab from the tab group, placing it in its own window.</p>
<p><b>ResizeTo</b> <i>width[%]</i> <i>height[%]</i></p>
<p>Resizes the window to the given width and height. If the value is given in percent, then the window size will be based on the current screen’s size.</p>
<p><b>Resize</b> <i>delta-width[%]</i> <i>delta-height[%]</i></p>
<p>Resizes the window relative to the current width and height. If the value is given in percent, then the window size will be based on the current window’s size.</p>
<p><b>ResizeHorizontal</b> <i>delta-width[%]</i> / <b>ResizeVertical</b> <i>delta-height[%]</i></p>
<p>Resizes the window in one dimension only. If the value is given in percent, then the window size will be based on the current window’s size.</p>
<p><b>MoveTo</b> <i>x[%]</i> <i>y[%]</i> [<i>anchor</i>]</p>
<p>Moves the window to the given coordinates, given in pixels or relatively to the current screen size if % is specified after the value.</p><p>If either <i>x</i> or <i>y</i> is set to <b>\</b>*, that coordinate will be ignored, and the movement will only take place in one dimension.</p>
<p>The default <i>anchor</i> is the upper left corner, but this may be overridden with one of:</p>
<p><b>TopLeft Left BottomLeft Top Center Bottom TopRight Right BottomRight</b></p> <p><b>Move</b> <i>delta-x</i> <i>delta-y</i></p>
<p>Moves the window relative to its current position. Positive numbers refer to right and down, and negative to left and up, respectively.</p>
<p><b>MoveRight</b> <i>d</i> / <b>MoveLeft</b> <i>d</i> / <b>MoveUp</b> <i>d</i> / <b>MoveDown</b> <i>d</i></p>
<p>Moves the window relative to its current position by the number of pixels specified in <i>d</i>. If the number is negative, it moves in the opposite direction.</p>
<p><b>TakeToWorkspace</b> <i>workspace</i> / <b>SendToWorkspace</b> <i>workspace</i></p>
<p>Sends you along with the current window to the selected workspace. SendToWorkspace just sends the window. The first workspace is number <b>1</b>, not 0.</p>
<p><b>TakeToNextWorkspace</b> [<i>offset</i>] / <b>TakeToPrevWorkspace</b> [<i>offset</i>]</p>
<p>Sends you along with the current window to the next or previous workspace. If you set <i>offset</i> to a value greater than the default of <b>1</b>, it will move you that number of workspaces ahead or behind. If you go beyond the end of the currently defined workspaces, it will wrap around to the other end automatically.</p>
<p><b>SendToNextWorkspace</b> [<i>offset</i>] / <b>SendToPrevWorkspace</b> [<i>offset</i>]</p>
<p>Identical to the &quot;TakeTo...&quot; commands, but again this sends only the window, and does not move you away from your current workspace.</p>
<p><b>SetAlpha</b> [<i>alpha</i> [<i>unfocused-alpha</i>]]</p>
<p>Sets the alpha value of a window.</p><p>Putting a <b>+</b> or <b>-</b> in front of the value adds or subtracts from the current value. A plain integer sets the value explicitly.</p>
<p>no arguments</p>
<p>Resets both focused and unfocused settings to default opacity.</p>
<p>one argument</p>
<p>Changes both focused and unfocused alpha settings.</p>
<p>two arguments</p>
<p>First value becomes the focused alpha, second becomes the unfocused alpha value.</p> <p><b>SetHead</b> <i>number</i></p>
<p>Moves the window to the given display head. Only available when fluxbox has been compiled with Xinerama support.</p>
<p><b>SendToNextHead</b> [<i>offset</i>] / <b>SendToPrevHead</b> [<i>offset</i>]</p>
<p>Sends the current window to the next/previous display head. If you specify an <i>offset</i> greater than <b>1</b>, it will move the window that many heads. If this takes the window beyond the total number of heads, it will wrap around to the beginning.</p>
<p><b>SetXProp</b> <i>PROP=value</i></p>
<p>Sets the xproperty <i>PROP</i> of the current window to <i>value</i>. Delete the content of <i>PROP</i> by using <i>PROP=</i>.</p> <h3>Workspace Commands</h3>
<p>These commands affect the entire workspace (or &quot;desktop&quot; as it is sometimes called).</p>
<p><b>AddWorkspace</b> / <b>RemoveLastWorkspace</b></p>
<p>Adds or removes a workspace from the end of the list of workspaces.</p>
<p><b>NextWorkspace</b> [<i>n</i>] / <b>PrevWorkspace</b> [<i>n</i>] / <b>RightWorkspace</b> [<i>n</i>] / <b>LeftWorkspace</b> [<i>n</i>]</p>
<p>Switch to the Next / Previous workspace. All versions accept an offset value <i>n</i>, which defaults to <b>1</b> and refers to the number of workspaces to move at one time. {Next,Prev}Workspace wrap around when going past the last workspace, whereas {Right,Left}Workspace do not.</p>
<p><b>Workspace</b> <i>number</i></p>
<p>Jumps to the given workspace <i>number</i>. The first workspace is <b>1</b>.</p>
<p><b>NextWindow</b> [{<i>options</i>}] [<i>pattern</i>] / <b>PrevWindow</b> [{<i>options</i>}] [<i>pattern</i>]</p>
<p>Focuses the next / previous window in the focus list.</p><p><i>options</i> is one or more of the following, space delimited:</p> <p><b>static</b></p>
<p>Instead of moving in order of most-recent focus, move in order of when the window was opened (or, the order shown in the iconbar).</p>
<p><b>groups</b></p>
<p>Only include the current tab in windows with multiple tabs.</p>
<p>If <i>pattern</i> arguments are supplied, only windows that match all the patterns are considered - all others are skipped. See the section <b>CLIENT PATTERNS</b> below for more information.</p>
<p>This pair of commands has a special side-effect when the keybinding used has a modifier - It will temporarily raise the cycled window to the front so you can see it, but if you continue holding down the modifier and press the key again (For example, keep holding &quot;Alt&quot; while you tap the &quot;Tab&quot; key a few times), fluxbox will lower the window again when you move on to the next one. This allows you to preview the windows in order, but does not change the order in doing so.</p> <p><b>NextGroup</b> [{<i>options</i>}] [<i>pattern</i>] / <b>PrevGroup</b> [{<i>options</i>}] [<i>pattern</i>]</p>
<p>Equivalent to NextWindow / PrevWindow above, but with the <b>groups</b> option forced on.</p>
<p><b>GotoWindow</b> <i>number</i> [{<i>options</i>}] [<i>pattern</i>]</p>
<p>Focuses and activates the window at position <i>number</i> in the focus list. The <i>options</i> and <i>pattern</i> arguments have the same meaning as <b>NextWindow</b> above.</p>
<p><b>Activate</b> [<i>pattern</i>] | <b>Focus</b> [<i>pattern</i>]</p>
<p>With <i>pattern</i>, this is an alias for <b>GoToWindow</b> 1 <i>pattern</i>. Without, this behaves like a window command, so that OnWindow events can change the focused window.</p>
<p><b>Attach</b> <i>pattern</i></p>
<p>Combines all windows that match the <i>pattern</i> into a single tab group. See <b>CLIENT PATTERNS</b> for more about the <i>pattern</i> arguments.</p>
<p><b>FocusLeft</b> / <b>FocusRight</b> / <b>FocusUp</b> / <b>FocusDown</b></p>
<p>Focus to the next window which is located in the direction specified.</p>
<p><b>ArrangeWindows</b> <i>pattern</i> / <b>ArrangeWindowsVertical</b> <i>pattern</i> / <b>ArrangeWindowsHorizontal</b> <i>pattern</i></p>
<p>Tries to arrange all windows on the current workspace so that they overlap the least amount possible. <b>ArrangeWindowsVertical</b> prefers vertical splits (windows side by side), whereas <b>ArrangeWindowsHorizontal</b> prefers horizontal splits (windows on top of eachother). See <b>CLIENT PATTERNS</b> for more about the <i>pattern</i> arguments.</p>
<p><b>ArrangeWindowsStackLeft</b> <i>pattern</i> / <b>ArrangeWindowsStackRight</b> <i>pattern</i></p>
<p>Similar to <b>ArrangeWindows</b>, these commands arrange windows on the current workspace. The currently focussed window is used as the <i>main</i> window, and will fill half the screen, while the other windows are tiled on the other half of the screen as if they were tiled with ArrangeWindows. <b>ArrangeWindowsStackLeft</b> puts the main window on the RIGHT hand side of the screen, and the tiled windows are on the LEFT hand side of the screen. <b>ArrangeWindowsStackRight</b> puts the main window on the LEFT hand side of the screen, and the tiled windows are on the RIGHT hand side of the screen.</p>
<p><b>ArrangeWindowsStackTop</b> <i>pattern</i> / <b>ArrangeWindowsStackBottom</b> <i>pattern</i></p>
<p>Behaves just like <b>ArrangeWindowsStackLeft</b> and <b>ArrangeWindowsStackRight</b>. <b>ArrangeWindowsStackBottom</b> places the main window on the TOP half of the screen, and the tiled windows on the bottom half of the screen. <b>ArrangeWindowsStackTop</b> places the main window on the BOTTOM half of the screen and the tiled windows on the top half of the screen.</p>
<p><b>ShowDesktop</b></p>
<p>Minimizes all windows on the current workspace. If they are already all minimized, then it restores them.</p>
<p><b>Deiconify</b> <i>mode</i> <i>destination</i></p>
<p>Deiconifies windows (or, restores from a minimized state).</p><p>Where <i>mode</i> may be one of:</p> <p><b>All</b></p>
<p>All icons across all workspaces.</p>
<p><b>AllWorkspace</b></p>
<p>All icons on the current workspace.</p>
<p><b>Last</b></p>
<p>The last icon across all workspaces.</p>
<p><b>LastWorkspace</b> (default)</p>
<p>The last icon on the current workspace.</p> <p>And <i>destination</i> may be one of:</p> <p><b>Current</b> (default)</p>
<p>Deiconify to the current workspace.</p>
<p><b>OriginQuiet</b></p>
<p>Deiconify to the window’s original workspace, but does so in the background, without moving you there.</p> <p><b>SetWorkspaceName</b> <i>name</i> / <b>SetWorkspaceNameDialog</b></p>
<p>Sets the name of the current workspace.</p>
<p><b>CloseAllWindows</b></p>
<p>Closes all windows on all desktops.</p> <h3>Menu Commands</h3>
<p>These commands open or close fluxbox popup menus. For more information on what these menus contain or how to configure them, see <i><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</i>.</p>
<p><b>RootMenu</b></p>
<p>Opens the root menu. See <b>ROOT MENU</b> in <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b> for details.</p>
<p><b>WorkspaceMenu</b></p>
<p>Opens a menu showing all workspaces and windows. See <b>Workspace Menu</b> in <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> for details.</p>
<p><b>WindowMenu</b></p>
<p>Opens a menu containing actions for the current window. See <b>WINDOW MENU</b> in <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b> for details.</p><p><b>ClientMenu</b> [<i>pattern</i>]</p>
<p>Opens a menu that contains all windows. If you specify a <i>pattern</i>, only matching windows will be in the menu. Selecting a window will jump to that workspace and raise the window. See <b>CLIENT PATTERNS</b> below for more details on the <i>pattern</i> argument.</p>
<p><b>CustomMenu</b> <i>path</i></p>
<p>Opens a custom menu file. This <i>path</i> must be a valid menu file in the same format as detailed by the <b>ROOT MENU</b> section of <b><a href="/docs/linux/man/5-fluxbox-menu/">fluxbox-menu</a>(5)</b>.</p>
<p><b>HideMenus</b></p>
<p>Hide all fluxbox popup menus.</p> <h3>Window Manager Commands</h3>
<p>These commands affect the Window Manager, or more than one window.</p>
<p><b>Restart</b> [<i>path</i>]</p>
<p>Restarts fluxbox. This does not close any running applications. If the optional <i>path</i> is a path to an executable window manager, that manager is started in place of fluxbox.</p>
<p><b>Quit</b> | <b>Exit</b></p>
<p>Exits fluxbox. This will normally cause X to stop as well and terminate all existing applications, returning you to the login manager or console.</p>
<p><b>Reconfig</b> | <b>Reconfigure</b></p>
<p>Reloads all fluxbox configuration files including the keys file, apps file, and init file, if they have changed.</p>
<p><b>SetStyle</b> <i>path</i></p>
<p>Sets the current style to that given in <i>path</i>, which must be the full path to a fluxbox style.</p>
<p><b>ReloadStyle</b></p>
<p>Reloads only the current style. Useful after editing a style which is currently in use.</p>
<p><b>ExecCommand</b> <i>args ...</i> | <b>Exec</b> <i>args ...</i> | <b>Execute</b> <i>args ...</i></p>
<p>Probably the most-used binding of all. Passes all the arguments to your <b>$SHELL</b> (or /bin/sh if $SHELL is not set). You can use this to launch applications, run shell scripts, etc. Since all arguments are passed verbatim to the shell, you can use environment variables, pipes, or anything else the shell can do. Note that processes only see environment variables that were set before fluxbox started (such as in <b>~/.fluxbox/startup</b>), or any that are set via the <b>Export</b> or <b>SetEnv</b> commands, below. See <b><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</b> for more details on the <b>ENVIRONMENT</b> and <b>\~/.fluxbox/startup</b> file.</p>
<p><b>CommandDialog</b></p>
<p>Pops up a dialog box that lets you type in any of these commands manually.</p>
<p><b>SetEnv</b> <i>name</i> <i>value</i> | <b>Export</b> <i>name</i>=<i>value</i></p>
<p>Sets an environment variable in Fluxbox. It will be passed to any applications spawned by any future ExecCommand commands.</p>
<p><b>SetResourceValue</b> <i>resourcename</i> <i>resourcevalue</i> | <b>SetResourceValueDialog</b></p>
<p>Sets a fluxbox resource value, which are normally stored in the init file. See <i><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1)</i> for more details on available resources and allowed values.</p> <h3>Special Commands</h3>
<p>These commands have special meanings or behaviors.</p>
<p><b>MacroCmd</b> {<i>command1</i>} {<i>command2</i>} {<i>command3</i>} <i>...</i></p>
<p>Allows you to execute more than one command with one keybinding. The commands will be executed in series. The <b>{</b><b>}</b> brackets are literally required, as in the following example:</p> <pre>MacroCmd {MoveTo 0 0} {ResizeTo 1280 800}</pre> <p><b>Delay</b> {<i>command</i>} [<i>microseconds</i>]</p>
<p>Delays running <i>command</i> for the given amount of time. If the same key binding is activated again, the timer will be restarted.</p>
<p><b>ToggleCmd</b> {<i>command1</i>} {<i>command2</i>} <i>...</i></p>
<p>Alternates between the commands. On the first press of the bound key, runs <i>command1</i>. On the next press, runs <i>command2</i>.</p>
<p><b>BindKey</b> <i>keybinding</i></p>
<p>Adds the given <i>keybinding</i> (which must be a valid key binding as defined in the DESCRIPTION section above) to your keys file.</p>
<p><b>KeyMode</b> <i>keymode</i> [<i>return-keybinding</i>]</p>
<p>Activates the named <i>keymode</i> (or, all key binding lines prefaced with the same <i>keymode</i>:) and deactivates all others until the <i>return-keybinding</i> (by default <b>Escape</b>) is pressed. The default keymode is named <i>default</i>.</p>
<p><b>ForEach</b> {<i>command</i>} [{<i>condition</i>}] | <b>Map</b> {<i>command</i>} [{<i>condition</i>}]</p>
<p>Runs the given <i>command</i> (normally one from the <b>Window Commands</b> section above) on each window. If you specify a <i>condition</i> (See <b>Conditions</b>, below) the action will be limited to matching windows.</p>
<p><b>If</b> {<i>condition</i>} {<i>then-command</i>} [{<i>else-command</i>}] | <b>Cond</b> {<i>condition</i>} {<i>then-command</i>} [{<i>else-command</i>}]</p>
<p>If the <i>condition</i> command returns <b>true</b>, then run the <i>then-command</i>, otherwise run the optional <i>else-command</i>. See <b>Conditions</b> below for more information on the <i>condition</i> argument.</p> <h3>Conditions</h3>
<p>These special commands are used to match windows conditionally. They are commonly used by the <b>If</b> and <b>ForEach</b> command.</p>
<p><b>Matches</b> <i>pattern</i></p>
<p>Returns <b>true</b> if the current window matches the given <i>pattern</i>. See <b>CLIENT PATTERNS</b> below for details on the <i>pattern</i> syntax.</p><p>If your key binding uses the <b>OnWindow</b> modifier, it matches against the window you clicked, not the currently focused window.</p>
<p>To check other windows besides the currently focused one, see the <b>Every</b> and <b>Some</b> conditions below.</p> <p><b>Some</b> <i>condition</i></p>
<p>Returns <b>true</b> if any window on any workspace (not just the currently focused one) matches the <i>condition</i>.</p>
<p><b>Every</b> <i>condition</i></p>
<p>Returns <b>true</b> if every window on every workspace (not just the current one) matches the <i>condition</i>.</p>
<p><b>Not</b> <i>condition</i></p>
<p>Returns <b>true</b> if <i>condition</i> returns <b>false</b>, and vice-versa.</p>
<p><b>And</b> {<i>condition1</i>} {<i>condition2</i>} [{<i>condition3</i>} ...]</p>
<p>Returns <b>true</b> if and only if all given conditions return <b>true</b>.</p>
<p><b>Or</b> {<i>condition1</i>} {<i>condition2</i>} [{<i>condition3</i>} ...]</p>
<p>Returns <b>true</b> if any of the listed conditions return <b>true</b>.</p>
<p><b>Xor</b> {<i>condition1</i>} {<i>condition2</i>} [{<i>condition3</i>} ...]</p>
<p>Returns the boolean <b>xor</b> of the truth values for all conditions listed.</p> <h2>CLIENT PATTERNS</h2>
<p>Many of the more advanced commands take a <i>pattern</i> argument, which allows you to direct the action at a specific window or set of windows which match the properties specified in the <i>pattern</i>.</p>
<p>A <i>pattern</i> looks like this</p>
<p><b>(</b>[<i>propertyname</i>[!]=]<i>regexp</i><b>)</b> ...</p>
<p>Match definitions are enclosed in parentheses <b>(</b>...<b>)</b>, and if no <i>propertyname</i> is given then <b>Name</b> is assumed. The <i>regexp</i> can contain any regular expression, or the special value <b>[current]</b>, which matches the corresponding value of the currently focused window. See <i><a href="/docs/linux/man/7-regex/">regex</a>(7)</i> for more information on acceptable regular expressions.</p>
<p><i>propertyname</i> is not case sensitive, whereas the <i>regexp</i> is.</p>
<p>If you specify multiple <b>(</b><b></b><i>pattern</i>) arguments, this implies an AND condition - All specified patterns must match.</p>
<p>You can use <b>=</b> to test for equality or <b>!=</b> to test for inequality.</p>
<p>The following values are accepted for <i>propertyname</i></p> <p><b>Name</b></p>
<p>A string, corresponding to the CLASSNAME property (The first field of WM_CLASS from the output of the <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b> utility).</p>
<p><b>Class</b></p>
<p>A string, corresponding to the CLASSCLASS property (The second field of WM_CLASS from the output of the <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b> utility).</p>
<p><b>Title</b></p>
<p>A string, corresponding to the window title (WM_NAME from <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b>).</p>
<p><b>Role</b></p>
<p>A string, corresponding to the ROLE property (WM_WINDOW_ROLE from <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b>).</p>
<p><b>Transient</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is transient (typically, a popup dialog) or not.</p>
<p><b>Maximized</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is maximized or not.</p>
<p><b>MaximizedHorizontal</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is maximized horizontally or not.</p>
<p><b>MaximizedVertical</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is maximized vertically or not.</p>
<p><b>Minimized</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is minimized (iconified) or not.</p>
<p><b>Fullscreen</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is fullscreen or not.</p>
<p><b>Shaded</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is shaded or not.</p>
<p><b>Stuck</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window is sticky (on all workspaces) or not.</p>
<p><b>FocusHidden</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window has asked to be left off the focus list (or, the alt-tab list), or not.</p>
<p><b>IconHidden</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window has asked to be left off the icon list (or, the taskbar), or not.</p>
<p><b>Urgent</b></p>
<p>Either <b>yes</b> or <b>no</b>, depending on whether the window has the urgent hint set.</p>
<p><b>Workspace</b></p>
<p>A number corresponding to the workspace number to which the window is attached. The first workspace here is <b>0</b>. You may also use <b>[current]</b> to match the currently visible workspace.</p>
<p><b>WorkspaceName</b></p>
<p>A string corresponding to the name of the workspace to which the window is attached.</p>
<p><b>Head</b></p>
<p>The number of the display head to which the window is attached. You may match this against the special value <b>[mouse]</b> which refers to the head where the mouse pointer currently resides.</p>
<p><b>Layer</b></p>
<p>The string name of the window’s layer, which is one of <b>AboveDock</b>, <b>Dock</b>, <b>Top</b>, <b>Normal</b>, <b>Bottom</b>, <b>Desktop</b></p>
<p><b>Screen</b></p>
<p>The number of the currently used <i>screen</i>. If the setup of the running xserver involves independent screens (<i>not Xinerama</i>), the $DISPLAY environment contains something like <i>:0.1</i> or <i>:1.0</i>. The part after the dot (<i>.</i>) is the number of the screen.</p>
<p><b>@XPROP</b></p>
<p>A string, corresponding to any xproperty (Use either the <b><a href="/docs/linux/man/1-xprop/">xprop</a>(1)</b> utility or the <i>SetXProp</i> command to set a xproperty to a window)</p> <p><b>Matches any windows with the CLASSNAME of &quot;xterm&quot;</b>.</p>
 <pre>(xterm)</pre> <p><b>Matches any windows with the same CLASSNAME as the currently focused window</b>.</p>
 <pre>(Name=[current])</pre> <p><b>Matches any windows on the same head as the mouse but on a different layer than the currently focused window</b>.</p>
 <pre>(Head=[mouse]) (Layer!=[current])</pre> <p><b>Matches any windows having a xproperty named FOO with &quot;bar&quot; in it</b>.</p>
 <pre>(@FOO=.*bar.*)</pre>  <h2>FILES</h2>
<p><b>~/.fluxbox/keys</b></p>
<p>This is the default location for the keybinding definitions.</p>
<p><b>/usr/X11R6/include/X11/keysymdef.h</b></p>
<p>X key names are in this file.</p>
<p><b>/usr/X11R6/lib/X11/XKeysymDB</b></p>
<p>X key names are also in this file.</p> <h2>RESOURCES</h2>
<p><b>session.keyFile:</b> <i>location</i></p>
<p>This may be set to override the location of the keybinding definitions.</p> <h2>ENVIRONMENT</h2>
<p>Remember that <b>ExecCommand</b> command can take advantage of other environment variables if they are set before fluxbox is started, or via the <b>Export</b> or <b>SetEnv</b> commands. For example, if <b>$TERM</b> is set, it could be use like this:</p>
 <pre>Mod1 x :ExecCommand $TERM</pre> <p>For more information about environment variables, see your shell’s manual.</p> <h2>EXAMPLES</h2>
<p>Here are some interesting and/or useful examples you can do with your keys file.</p>
 <pre># Mod4+drag moves a window
OnWindow Mod4 Mouse1 :StartMoving
# If any xterm windows are open, cycle through them. If none are open, open
# one:
Mod4 t :If {Some Matches (xterm)} {NextWindow (xterm)} {Exec xterm}
# Set a different wallpaper on every workspace:
ChangeWorkspace :Exec fbsetbg ~/.fluxbox/bg$(xprop -root _NET_CURRENT_DESKTOP | awk '{print $3}').png
# Focusses the next window with it's xproperty 'PROP' set to 'foo'
Mod4 p Mod4 Tab :NextWindow (@PROP=foo)</pre> <h2>AUTHORS</h2>
<p>•Jim Ramsay &lt;i.am at jimramsay com&gt; (&gt;fluxbox-1.0.0)</p>

<p>•Curt Micol &lt;asenchi at asenchi com&gt; (&gt;fluxbox-0.9.11)</p>

<p>•Tobias Klausmann &lt;klausman at users sourceforge net&gt; (⟨fluxbox-0.9.11)</p>

<p>•Grubert &lt;grubert at users sourceforge net&gt; (fluxbox)</p>

<p>•Matthew Hawkins &lt;matt at mh dropbear id au&gt; (blackbox)</p>

<p>•Wilbert Berendsen &lt;wbsoft at xs4all nl&gt; (blackbox)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) <a href="/docs/linux/man/1-xprop/">xprop</a>(1) <a href="/docs/linux/man/1-xev/">xev</a>(1) <a href="/docs/linux/man/1-xkill/">xkill</a>(1) <a href="/docs/linux/man/7-regex/">regex</a>(7)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>
