---
title: "mwmrc(4)"
name: "mwmrc"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mwmrc/"
description: "mwmrc – the Motif Window Manager Resource Description File"
---

<p><b>mwmrc</b> – the Motif Window Manager Resource Description File</p> <h2>DESCRIPTION</h2>
<p>The <b>mwmrc</b> file is a supplementary resource file that controls much of the behavior of the Motif window manager <b>mwm</b>. It contains descriptions of resources that cannot easily be written using standard X Window System, Version 11 resource syntax. The resource description file contains entries that are referred to by X resources in defaults files (for example, <b>/etc/X11/app-defaults/Mwm</b>) or in the <b>RESOURCE_MANAGER</b> property on the root window. For example, the resource description file enables you to specify different types of window menus; however, an X resource is used to specify which of these window menus <b>mwm</b> should use for a particular window.</p> <h3>Location</h3>
<p>The window manager searches for one of the following resource description files, where <i>$LANG</i> is the value of the language environment on a per-user basis:</p>

<pre>$HOME/$LANG/.mwmrc
$HOME/.mwmrc
/etc/X11/mwm/$LANG/system.mwmrc
/etc/X11/mwm/system.mwmrc</pre>
<p>The first file found is the first used. If no file is found, a set of built-in specifications is used. A particular resource description file can be selected using the <i>configFile</i> resource. The following shows how a different resource description file can be specified from the command line:</p>

<pre>/usr/bin/mwm -xrm &quot;mwm*configFile: mymwmrc&quot;</pre> <h3>Resource Types</h3>
<p>The following types of resources can be described in the mwm resource description file:</p>
<dl> 
<dt><b>Buttons</b></dt> 
<dd>Window manager functions can be bound (associated) with button events.</dd> 
<dt><b>Keys</b></dt> 
<dd>Window manager functions can be bound (associated) with key press events.</dd> 
<dt><b>Menus</b></dt> 
<dd>Menu panes can be used for the window menu and other menus posted with key bindings and button bindings.</dd>
</dl> <h2>MWM RESOURCE DESCRIPTION FILE SYNTAX</h2>
<p>The <b>mwm</b> resource description file is a standard text file that contains items of information separated by blanks, tabs, and new lines characters. Blank lines are ignored. Items or characters can be quoted to avoid special interpretation (for example, the comment character can be quoted to prevent it from being interpreted as the comment character). A quoted item can be contained in double quotes (<b>&quot; &quot;</b>). Single characters can be quoted by preceding them by the back-slash character (<b>\</b>). If a line ends with a back-slash, the next line is considered a continuation of that line. All text from an unquoted <b>#</b> to the end of the line is regarded as a comment and is not interpreted as part of a resource description. If <b>!</b> is the first character in a line, the line is regarded as a comment.</p> <h3>Window Manager Functions</h3>
<p>Window manager functions can be accessed with button and key bindings, and with window manager menus. Functions are indicated as part of the specifications for button and key binding sets, and menu panes. The function specification has the following syntax:</p>

<pre><b>function</b> = <b>function_name</b> [<b>function_args</b>]
<b>function_name</b> = <b>window manager function</b>
<b>function_args</b> = {<b>quoted_item</b> | <b>unquoted_item</b>}</pre>
<p>The following functions are supported. If a function is specified that isn't one of the supported functions then it is interpreted by <b>mwm</b> as <b>f.nop</b>.</p>
<dl> 
<dt><b>f.beep</b></dt> 
<dd>This function causes a beep.</dd> 
<dt><b>f.circle_down</b> [ <i>icon</i> | <i>window</i>]</dt> 
<dd>This function causes the window or icon that is on the top of the window stack to be put on the bottom of the window stack (so that it is no longer obscuring any other window or icon). This function affects only those windows and icons that are obscuring other windows and icons, or that are obscured by other windows and icons. Secondary windows (that is, transient windows) are restacked with their associated primary window. Secondary windows always stay on top of the associated primary window and there can be no other primary windows between the secondary windows and their primary window. If an <i>icon</i> function argument is specified, then the function applies only to icons. If a <i>window</i> function argument is specified then the function applies only to windows.</dd> 
<dt><b>f.circle_up</b> [ <i>icon</i> | <i>window</i>]</dt> 
<dd>This function raises the window or icon on the bottom of the window stack (so that it is not obscured by any other windows). This function affects only those windows and icons that are obscuring other windows and icons, or that are obscured by other windows and icons. Secondary windows (that is, transient windows) are restacked with their associated primary window. If an <i>icon</i> function argument is specified then the function applies only to icons. If an <i>window</i> function argument is specified then the function applies only to windows.</dd> 
<dt><b>f.exec</b> <b>command</b> (or <i>!</i> <b>command</b>)</dt> 
<dd>This function causes <i>command</i> to be executed (using the value of the <i>$MWMSHELL</i> or <i>$SHELL</i> environment variable if set; otherwise, <b>/bin/sh</b> ). The <i>!</i> notation can be used in place of the <b>f.exec</b> function name.</dd> 
<dt><b>f.focus_color</b></dt> 
<dd>This function sets the colormap focus to a client window. If this function is done in a root context, then the default colormap (setup by the X Window System for the screen where <b>mwm</b> is running) is installed and there is no specific client window colormap focus. This function is treated as <b>f.nop</b> if <i>colormapFocusPolicy</i> is not explicit.</dd> 
<dt><b>f.focus_key</b></dt> 
<dd>This function sets the keyboard input focus to a client window or icon. This function is treated as <b>f.nop</b> if <i>keyboardFocusPolicy</i> is not explicit or the function is executed in a root context.</dd> 
<dt><b>f.kill</b></dt> 
<dd>This function is used to close application windows. The actual processing that occurs depends on the protocols that the application observes. The application lists the protocols it observes in the <b>WM_PROTOCOLS</b> property on its top level window. If the application observes the <b>WM_DELETE_WINDOW</b> protocol, it is sent a message that requests the window be deleted. If the application observes both <b>WM_DELETE_WINDOW</b> and <b>WM_SAVE_YOURSELF</b>, it is sent one message requesting the window be deleted and another message advising it to save its state. If the application observes only the <b>WM_SAVE_YOURSELF</b>protocol <i>,</i> it is sent a message advising it to save its state. After a delay (specified by the resource <i>quitTimeout</i>), the application's connection to the X server is terminated. If the application observes neither of these protocols, its connection to the X server is terminated.</dd> 
<dt><b>f.lower</b> [<i>-</i> <b>client</b> | <i>within</i> | <i>freeFamily</i>]</dt> 
<dd>This function lowers a primary window to the bottom of the global window stack (where it obscures no other window) and lowers the secondary window (transient window or dialog box) within the client family. The arguments to this function are mutually exclusive. The <i>client</i> argument indicates the name or class of a client to lower. The name or class of a client appears in the <b>WM_CLASS</b> property on the client's top-level window. If the <i>client</i> argument is not specified, the context that the function was invoked in indicates the window or icon to lower. Specifying <i>within</i> lowers the secondary window within the family (staying above the parent) but does not lower the client family in the global window stack. Specifying <i>freeFamily</i> lowers the window to the bottom of the global windows stack from its local family stack.</dd> 
<dt><b>f.maximize</b></dt> 
<dd>This function causes a client window to be displayed with its maximum size. Refer to the <i>maximumClientSize</i>, <i>maximumMaximumSize</i>, and <i>limitResize</i> resources in <b><a href="/docs/linux/man/1-mwm/">mwm</a></b>(1).</dd> 
<dt><b>f.menu</b> <i>menu_name</i></dt> 
<dd>This function associates a cascading (pull-right) menu with a menu pane entry or a menu with a button or key binding. The <i>menu_name</i> function argument identifies the menu to be used.</dd> 
<dt><b>f.minimize</b></dt> 
<dd>This function causes a client window to be minimized (iconified). When a window is minimized with no icon box in use, and if the <i>lowerOnIconify</i> resource has the value True (the default), the icon is placed on the bottom of the window stack (such that it obscures no other window). If an icon box is used, then the client's icon changes to its iconified form inside the icon box. Secondary windows (that is, transient windows) are minimized with their associated primary window. There is only one icon for a primary window and all its secondary windows.</dd> 
<dt><b>f.move</b></dt> 
<dd>This function initiates an interactive move of a client window.</dd> 
<dt><b>f.next_cmap</b></dt> 
<dd>This function installs the next colormap in the list of colormaps for the window with the colormap focus.</dd> 
<dt><b>f.next_key</b> [ <i>icon</i> | <i>window</i> | <i>transient</i>]</dt> 
<dd>This function sets the keyboard input focus to the next window/icon in the set of windows/icons managed by the window manager (the ordering of this set is based on the stacking of windows on the screen). This function is treated as <b>f.nop</b> if <b>keyboardFocusPolicy</b> is not explicit. The keyboard input focus is only moved to windows that do not have an associated secondary window that is application modal. If the <i>transient</i> argument is specified, then transient (secondary) windows are traversed (otherwise, if only <i>window</i> is specified, traversal is done only to the last focused window in a transient group). If an <i>icon</i> function argument is specified, then the function applies only to icons. If a <i>window</i> function argument is specified, then the function applies only to windows.</dd> 
<dt><b>f.nop</b></dt> 
<dd>This function does nothing.</dd> 
<dt><b>f.normalize</b></dt> 
<dd>This function causes a client window to be displayed with its normal size. Secondary windows (that is, transient windows) are placed in their normal state along with their associated primary window.</dd> 
<dt><b>f.normalize_and_raise</b></dt> 
<dd>This function causes a client window to be displayed with its normal size and raised to the top of the window stack. Secondary windows (that is, transient windows) are placed in their normal state along with their associated primary window.</dd> 
<dt><b>f.pack_icons</b></dt> 
<dd>This function is used to relayout icons (based on the layout policy being used) on the root window or in the icon box. In general this causes icons to be &quot;packed&quot; into the icon grid.</dd> 
<dt><b>f.pass_keys</b></dt> 
<dd>This function is used to enable/disable (toggle) processing of key bindings for window manager functions. When it disables key binding processing all keys are passed on to the window with the keyboard input focus and no window manager functions are invoked. If the <b>f.pass_keys</b> function is invoked with a key binding to disable key binding processing the same key binding can be used to enable key binding processing.</dd> 
<dt><b>f.post_wmenu</b></dt> 
<dd>This function is used to post the window menu. If a key is used to post the window menu and a window menu button is present, the window menu is automatically placed with its top-left corner at the bottom-left corner of the window menu button for the client window. If no window menu button is present, the window menu is placed at the top-left corner of the client window.</dd> 
<dt><b>f.prev_cmap</b></dt> 
<dd>This function installs the previous colormap in the list of colormaps for the window with the colormap focus.</dd> 
<dt><b>f.prev_key</b> [ <i>icon</i> | <i>window</i> | <i>transient</i>]</dt> 
<dd>This function sets the keyboard input focus to the previous window/icon in the set of windows/icons managed by the window manager (the ordering of this set is based on the stacking of windows on the screen). This function is treated as <b>f.nop</b> if <i>keyboardFocusPolicy</i> is not explicit. The keyboard input focus is only moved to windows that do not have an associated secondary window that is application modal. If the <i>transient</i> argument is specified, then transient (secondary) windows are traversed (otherwise, if only <i>window</i> is specified, traversal is done only to the last focused window in a transient group). If an <i>icon</i> function argument is specified then the function applies only to icons. If an <i>window</i> function argument is specified then the function applies only to windows.</dd> 
<dt><b>f.quit_mwm</b></dt> 
<dd>This function terminates mwm (but NOT the X window system).</dd> 
<dt><b>f.raise</b> [<i>-</i><i>client</i> | <i>within</i> | <i>freeFamily</i>]</dt> 
<dd>This function raises a primary window to the top of the global window stack (where it is obscured by no other window) and raises the secondary window (transient window or dialog box) within the client family. The arguments to this function are mutually exclusive. The <i>client</i> argument indicates the name or class of a client to lower. If the <i>client</i> is not specified, the context that the function was invoked in indicates the window or icon to lower. Specifying <i>within</i> raises the secondary window within the family but does not raise the client family in the global window stack. Specifying <i>freeFamily</i> raises the window to the top of its local family stack and raises the family to the top of the global window stack.</dd> 
<dt><b>f.raise_lower</b> [ <i>within</i> | <i>freeFamily</i>]</dt> 
<dd>This function raises a primary window to the top of the global window stack if it is partially obscured by another window; otherwise, it lowers the window to the bottom of the window stack. The arguments to this function are mutually exclusive. Specifying <i>within</i> raises a secondary window within the family (staying above the parent window), if it is partially obscured by another window in the application's family; otherwise, it lowers the window to the bottom of the family stack. It has no effect on the global window stacking order. Specifying <i>freeFamily</i> raises the window to the top of its local family stack, if obscured by another window, and raises the family to the top of the global window stack; otherwise, it lowers the window to the bottom of its local family stack and lowers the family to the bottom of the global window stack.</dd> 
<dt><b>f.refresh</b></dt> 
<dd>This function causes all windows to be redrawn.</dd> 
<dt><b>f.refresh_win</b></dt> 
<dd>This function causes a client window to be redrawn.</dd> 
<dt><b>f.resize</b></dt> 
<dd>This function initiates an interactive resize of a client window.</dd> 
<dt><b>f.restore</b></dt> 
<dd>This function restores the previous state of an icon's associated window. If a maximized window is iconified, then <b>f.restore</b> restores it to its maximized state. If a normal window is iconified, then <b>f.restore</b> restores it to its normalized state.</dd> 
<dt><b>f.restore_and_raise</b></dt> 
<dd>This function restores the previous state of an icon's associated window and raises the window to the top of the window stack. If a maximized window is iconified, then <b>f.restore_and_raise</b> restores it to its maximized state and raises it to the top of the window stack. If a normal window is iconified, then <b>f.restore_and_raise</b> restores it to its normalized state and raises it to the top of the window stack.</dd> 
<dt><b>f.restart</b></dt> 
<dd>This function causes mwm to be restarted (effectively terminated and re-executed). Restart is necessary for <b>mwm</b> to incorporate changes in both the <b>mwmrc</b> file and X resources.</dd> 
<dt><b>f.screen</b> [ <i>next</i> | <i>prev</i> | <i>back</i> | <i>screen_number</i>]</dt> 
<dd>This function causes the pointer to be warp to a specific screen number or to the <i>next</i>, <i>previous</i>, or last visited (<i>back</i>) screen. The arguments to this function are mutually exclusive. The <i>screen_number</i> argument indicates the screen number that the pointer is to be warped. Screens are numbered starting from screen 0. Specifying <i>next</i> cause the pointer to warp to the next managed screen (skipping over any unmanaged screens). Specifying <i>prev</i> cause the pointer to warp to the previous managed screen (skipping over any unmanaged screens). Specifying <i>back</i> cause the pointer to warp to the last visited screen.</dd> 
<dt><b>f.send_msg</b> <i>message_number</i></dt> 
<dd>This function sends an <b>XClientMessageEvent</b> of type <b>_MOTIF_WM_MESSAGES</b> with <i>message_type</i> set to <i>message_number</i>. The client message is sent only if <i>message_number</i> is included in the client's <b>_MOTIF_WM_MESSAGES</b> property. A menu item label is grayed out if the menu item is used to do <b>f.send_msg</b> of a message that is not included in the client's <b>_MOTIF_WM_MESSAGES</b> property.</dd> 
<dt><b>f.separator</b></dt> 
<dd>This function causes a menu separator to be put in the menu pane at the specified location (the label is ignored).</dd> 
<dt><b>f.set_behavior</b></dt> 
<dd>This function causes the window manager to restart with the default behavior (if a custom behavior is configured) or a custom behavior (if a default behavior is configured). By default this is bound to <i>Shift Ctrl Alt &lt;Key&gt;!</i>.</dd> 
<dt><b>f.title</b></dt> 
<dd>This function inserts a title in the menu pane at the specified location.</dd> 
<dt><b>f.version</b></dt> 
<dd>This function causes the window manager to display its release version in a dialog box.</dd>
</dl> <h3>Function Constraints</h3>
<p>Each function may be constrained as to which resource types can specify the function (for example, menu pane) and also what context the function can be used in (for example, the function is done to the selected client window). Function contexts are:</p>
<dl> 
<dt><i>root</i></dt> 
<dd>No client window or icon has been selected as an object for the function.</dd> 
<dt><i>window</i></dt> 
<dd>A client window has been selected as an object for the function. This includes the window's title bar and frame. Some functions are applied only when the window is in its normalized state (for example, <b>f.maximize</b>) or its maximized state (for example, <b>f.normalize</b>).</dd> 
<dt><i>icon</i></dt> 
<dd>An icon has been selected as an object for the function.</dd>
</dl>
<p>If a function is specified in a type of resource where it is not supported or is invoked in a context that does not apply then the function is treated as <b>f.nop</b>. The following table indicates the resource types and function contexts in which window manager functions apply.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Function</td> <td>Contexts</td> <td>Resources</td> </tr> <tr> <td><b>f.beep</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.circle_down</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.circle_up</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.exec</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.focus_color</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.focus_key</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.kill</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.lower</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.maximize</b></td> <td>icon,window(normal)</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.menu</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.minimize</b></td> <td>window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.move</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.next_cmap</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.next_key</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.nop</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.normalize</b></td> <td>icon,window(maximized)</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.normalize_and_raise</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.pack_icons</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.pass_keys</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.post_wmenu</b></td> <td>root,icon,window</td> <td>button,key</td> </tr> <tr> <td><b>f.prev_cmap</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.prev_key</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.quit_mwm</b></td> <td>root</td> <td>button,key,menu (root only)</td> </tr> <tr> <td><b>f.raise</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.raise_lower</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.refresh</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.refresh_win</b></td> <td>window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.resize</b></td> <td>window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.restart</b></td> <td>root</td> <td>button,key,menu (root only)</td> </tr> <tr> <td><b>f.restore</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.restore_and_raise</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.screen</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.send_msg</b></td> <td>icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.separator</b></td> <td>root,icon,window</td> <td>menu</td> </tr> <tr> <td><b>f.set_behavior</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr> <tr> <td><b>f.title</b></td> <td>root,icon,window</td> <td>menu</td> </tr> <tr> <td><b>f.version</b></td> <td>root,icon,window</td> <td>button,key,menu</td> </tr>
</table> <h2>WINDOW MANAGER EVENT SPECIFICATION</h2>
<p>Events are indicated as part of the specifications for button and key binding sets, and menu panes. Button events have the following syntax:</p>

<pre><b>button</b> =~[<b>modifier_list</b> ]<i>&lt;</i><b>button_event_name</b> <i>&gt;</i>
<b>modifier_list</b> =~<b>modifier_name</b> { <b>modifier_name</b>}</pre>
<p>The following table indicates the values that can be used for <b>modifier_name</b>. Note that [Alt] and [Meta] can be used interchangeably on some hardware.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Modifier</td> <td>Description</td> </tr> <tr> <td>Ctrl</td> <td>Control Key</td> </tr> <tr> <td>Shift</td> <td>Shift Key</td> </tr> <tr> <td>Alt</td> <td>Alt Key</td> </tr> <tr> <td>Meta</td> <td>Meta Key</td> </tr> <tr> <td>Mod1</td> <td>Modifier1</td> </tr> <tr> <td>Mod2</td> <td>Modifier2</td> </tr> <tr> <td>Mod3</td> <td>Modifier3</td> </tr> <tr> <td>Mod4</td> <td>Modifier4</td> </tr> <tr> <td>Mod5</td> <td>Modifier5</td> </tr>
</table>
<p>Locking modifiers are ignored when processing button and key bindings. The following table lists keys that are interpreted as locking modifiers. The X server may map some of these symbols to the Mod1 - Mod5 modifier keys. These keys may or may not be available on your hardware: Key Symbol Caps Lock Shift Lock Kana Lock Num Lock Scroll Lock The following table indicates the values that can be used for <b>button_event_name</b>.</p>

<table> <tr style="border-bottom-style: solid;"> <td>Button</td> <td>Description</td> </tr> <tr> <td>Btn1Down</td> <td>Button 1 Press</td> </tr> <tr> <td>Btn1Up</td> <td>Button 1 Release</td> </tr> <tr> <td>Btn1Click</td> <td>Button 1 Press and Release</td> </tr> <tr> <td>Btn1Click2</td> <td>Button 1 Double Click</td> </tr> <tr> <td>Btn2Down</td> <td>Button 2 Press</td> </tr> <tr> <td>Btn2Up</td> <td>Button 2 Release</td> </tr> <tr> <td>Btn2Click</td> <td>Button 2 Press and Release</td> </tr> <tr> <td>Btn2Click2</td> <td>Button 2 Double Click</td> </tr> <tr> <td>Btn3Down</td> <td>Button 3 Press</td> </tr> <tr> <td>Btn3Up</td> <td>Button 3 Release</td> </tr> <tr> <td>Btn3Click</td> <td>Button 3 Press and Release</td> </tr> <tr> <td>Btn3Click2</td> <td>Button 3 Double Click</td> </tr> <tr> <td>Btn4Down</td> <td>Button 4 Press</td> </tr> <tr> <td>Btn4Up</td> <td>Button 4 Release</td> </tr> <tr> <td>Btn4Click</td> <td>Button 4 Press and Release</td> </tr> <tr> <td>Btn4Click2</td> <td>Button 4 Double Click</td> </tr> <tr> <td>Btn5Down</td> <td>Button 5 Press</td> </tr> <tr> <td>Btn5Up</td> <td>Button 5 Release</td> </tr> <tr> <td>Btn5Click</td> <td>Button 5 Press and Release</td> </tr> <tr> <td>Btn5Click2</td> <td>Button 5 Double Click</td> </tr>
</table>
<p>Key events that are used by the window manager for menu mnemonics and for binding to window manager functions are single key presses; key releases are ignored. Key events have the following syntax:</p>

<pre><b>key</b> =~[<b>modifier_list</b>] <b>&lt;Key&gt;</b><b>key_name</b>
<b>modifier_list</b> =~<b>modifier_name</b> { <b>modifier_name</b>}</pre>
<p>All modifiers specified are interpreted as being exclusive (this means that only the specified modifiers can be present when the key event occurs). Modifiers for keys are the same as those that apply to buttons. The <b>key_name</b> is an X11 keysym name. Keysym names can be found in the <b>keysymdef.h</b> file (remove the <b>XK_</b> prefix).</p> <h2>BUTTON BINDINGS</h2>
<p>The <b>buttonBindings</b> resource value is the name of a set of button bindings that are used to configure window manager behavior. A window manager function can be done when a button press occurs with the pointer over a framed client window, an icon or the root window. The context for indicating where the button press applies is also the context for invoking the window manager function when the button press is done (significant for functions that are context sensitive). The button binding syntax is</p>

<pre><i>Buttons</i> <b>bindings_set_name</b>
<i>{</i>
    <b>button</b>    <b>context</b>    <b>function</b>
    <b>button</b>    <b>context</b>    <b>function</b>
    ...
    <b>button</b>    <b>context</b>    <b>function</b>
<i>}</i></pre>
<p>The syntax for the <b>context</b> specification is: <b>context</b> = <b>object</b>[<i>|</i> <b>context</b>] <b>object</b> = <i>root</i> | <i>icon</i> | <i>window</i> | <i>title</i> | <i>frame</i> | <i>border</i> | <i>app</i> The context specification indicates where the pointer must be for the button binding to be effective. For example, a context of <i>window</i> indicates that the pointer must be over a client window or window management frame for the button binding to be effective. The <i>frame</i> context is for the window management frame around a client window (including the border and titlebar), the <i>border</i> context is for the border part of the window management frame (not including the titlebar), the <i>title</i> context is for the title area of the window management frame, and the <i>app</i> context is for the application window (not including the window management frame). If an <b>f.nop</b> function is specified for a button binding, the button binding is not done.</p> <h2>KEY BINDINGS</h2>
<p>The <b>keyBindings</b> resource value is the name of a set of key bindings that are used to configure window manager behavior. A window manager function can be done when a particular key is pressed. The context in which the key binding applies is indicated in the key binding specification. The valid contexts are the same as those that apply to button bindings. The key binding syntax is:</p>

<pre><i>Keys</i> <b>bindings_set_name</b>
<i>{</i>
    <b>key</b>    <b>context</b>    <b>function</b>
    <b>key</b>    <b>context</b>    <b>function</b>
    ...
    <b>key</b>    <b>context</b>    <b>function</b>
<i>}</i></pre>
<p>If an <b>f.nop</b> function is specified for a key binding, the key binding is not done. If an <b>f.post_wmenu</b> or <b>f.menu</b> function is bound to a key, <b>mwm</b> automatically uses the same key for removing the menu from the screen after it has been popped up. The <b>context</b> specification syntax is the same as for button bindings with one addition. The context <i>ifkey</i> may be specified for binding keys that may not be available on all displays. If the key is not available and if <i>ifkey</i> is in the context, then reporting of the error message to the error log is suppressed. This feature is useful for networked, heterogeneous environments. For key bindings, the <i>frame</i>, <i>title</i>, <i>border</i>, and <i>app</i> contexts are equivalent to the <i>window</i> context. The context for a key event is the window or icon that has the keyboard input focus (<i>root</i> if no window or icon has the keyboard input focus).</p> <h2>MENU PANES</h2>
<p>Menus can be popped up using the <b>f.post_wmenu</b> and <b>f.menu</b> window manager functions. The context for window manager functions that are done from a menu is <i>root</i>, <i>icon</i> or <i>window</i> depending on how the menu was popped up. In the case of the <i>window</i> menu or menus popped up with a key binding, the location of the keyboard input focus indicates the context. For menus popped up using a button binding, the context of the button binding is the context of the menu. The menu pane specification syntax is:</p>

<pre><i>Menu</i> <b>menu_name</b>
<i>{</i>
    <b>label</b>  [<b>mnemonic</b>]  [<b>accelerator</b> ]   <b>function</b>
    <b>label</b>  [<b>mnemonic</b>]  [<b>accelerator</b> ]   <b>function</b>
    ...
    <b>label</b>  [<b>mnemonic</b>]  [<b>accelerator</b> ]   <b>function</b>
<i>}</i></pre>
<p>Each line in the <i>Menu</i> specification identifies the label for a menu item and the function to be done if the menu item is selected. Optionally a menu button mnemonic and a menu button keyboard accelerator may be specified. Mnemonics are functional only when the menu is posted and keyboard traversal applies. The <b>label</b> may be a string or a bitmap file. The label specification has the following syntax:</p>

<pre><b>label</b> = <b>text</b> | <b>bitmap_file</b>
<b>bitmap_file</b> = <i>@</i><b>file_name</b>
<b>text</b> = <b>quoted_item</b> | <b>unquoted_item</b></pre>
<p>The string encoding for labels must be compatible with the menu font that is used. Labels are greyed out for menu items that do the <b>f.nop</b> function or an invalid function or a function that doesn't apply in the current context. A <b>mnemonic</b> specification has the following syntax:</p>

<pre><b>mnemonic</b> = <i>_</i> <b>character</b></pre>
<p>The first matching <b>character</b> in the label is underlined. If there is no matching <b>character</b> in the label, no mnemonic is registered with the window manager for that label. Although the <b>character</b> must exactly match a character in the label, the mnemonic does not execute if any modifier (such as Shift) is pressed with the character key. The <b>accelerator</b> specification is a key event specification with the same syntax as is used for key bindings to window manager functions.</p> <h2>INCLUDING FILES</h2>
<p>You may include other files into your mwmrc file by using the <i>include</i> construct. For example,</p>

<pre>INCLUDE
{
    /usr/local/shared/mwm.menus
    /home/kmt/personal/my.bindings
}</pre>
<p>causes the files named to be read in and interpreted in order as an additional part of the mwmrc file. <i>Include</i> is a top-level construct. It cannot be nested inside another construct.</p> <h2>WARNINGS</h2>
<p>Errors that occur during the processing of the resource description file are recorded in: <b>$HOME/.mwm/errorlog</b>. Be sure to check this file if the appearance or behavior of <b>mwm</b> is not what you expect.</p> <h2>FILES</h2>
<pre><b>$HOME/$LANG/.mwmrc</b>
<b>$HOME/.mwmrc</b>
<b>/etc/X11/mwm/$LANG/system.mwmrc</b>
<b>/etc/X11/mwm/system.mwmrc</b></pre> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/1-mwm/">mwm</a></b>(1), <b>X</b>(1).</p>
