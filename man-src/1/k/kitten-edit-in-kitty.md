---
title: "kitten-edit-in-kitty(1)"
name: "kitten-edit-in-kitty"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-edit-in-kitty/"
description: "kitten-edit-in-kitty – Edit a file in a kitty overlay window"
---

<p>kitten-edit-in-kitty - Edit a file in a kitty overlay window</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten edit-in-kitty [options] [+lnum] file-to-edit</code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Edit the specified file in a kitty overlay window. Works over SSH as well.</p>
<p>For usage instructions see: https://sw.kovidgoyal.net/kitty/shell-integration/#edit-file</p> <h2>Options</h2>
<dl> 
<dt><b>--title, --window-title</b></dt> 
<dd>The title to set for the new window. By default, title is controlled by the child process. The special value current will copy the title from the <b>--source-window.</b></dd> 
<dt><b>--tab-title</b></dt> 
<dd>The title for the new tab if launching in a new tab. By default, the title of the active window in the tab is used as the tab title. The special value current will copy the title from the tab containing the <b>--source-window.</b></dd> 
<dt><b>--type</b><i> [=window]</i></dt> 
<dd>Where to launch the child process: <p>window <br/> A new kitty window in the current tab</p> <p>tab <br/> A new tab in the current OS window. Not available when the launch &lt;launch&gt; command is used in startup sessions.</p> <p>os-window <br/> A new operating system window. Not available when the launch &lt;launch&gt; command is used in startup sessions.</p> <p>overlay <br/> An overlay window covering the current active kitty window</p> <p>overlay-main <br/> An overlay window covering the current active kitty window. Unlike a plain overlay window, this window is considered as a main window which means it is used as the active window for getting the current working directory, the input text for kittens, launch commands, etc. Useful if this overlay is intended to run for a long time as a primary window.</p> <p>background <br/> The process will be run in the background, without a kitty window. Note that if <b>--allow-remote-control is specified the</b> <b>KITTY_LISTEN_ON environment variable will be set to a dedicated socket pair file descriptor that the process can use for remote control.</b></p> <p>clipboard, primary <br/> These two are meant to work with <b>--stdin-source to copy data to the system clipboard or primary selection.</b></p> <p>os-panel <br/> Similar to os-window, except that it creates the new OS Window as a desktop panel. Only works on platforms that support this, such as Wayland compositors that support the layer shell protocol. Use the <b>--os-panel option to configure the panel.</b></p>   <p>Choices: window, background, clipboard, os-panel, os-window, overlay, overlay-main, primary, tab</p> </dd> 
<dt><b>--dont-take-focus, --keep-focus</b><i> [=no]</i></dt> 
<dd>Keep the focus on the currently active window instead of switching to the newly opened window.</dd> 
<dt><b>--cwd</b></dt> 
<dd>The working directory for the newly launched child. Use the special value current to use the working directory of the <b>--source-window. The special value last_reported uses the last working directory reported by the shell (needs shell_integration to work). The special value oldest works like current but uses the working directory of the oldest foreground process associated with the currently active window rather than the newest foreground process. Finally, the special value root refers to the process that was originally started when the window was created.</b> <p>When opening in the same working directory as the current window causes the new window to connect to a remote host, you can use the <b>--hold-after-ssh flag to prevent the new window from closing when the connection is terminated.</b></p> </dd> 
<dt><b>--var</b></dt> 
<dd>User variables to set in the created window. Can be specified multiple times to set different user variables. Syntax: name=value. Using name= will set to empty string.</dd> 
<dt><b>--hold</b><i> [=no]</i></dt> 
<dd>Keep the window open even after the command being executed exits, at a shell prompt. The shell will be run after the launched command exits.</dd> 
<dt><b>--location</b><i> [=default]</i></dt> 
<dd>Where to place the newly created window when it is added to a tab which already has existing windows in it. after and before place the new window before or after the active window. neighbor is a synonym for after. Also applies to creating a new tab, where the value of after will cause the new tab to be placed next to the current tab instead of at the end. The values of vsplit, hsplit and split are only used by the splits layout and control if the new window is placed in a vertical, horizontal or automatic split with the currently active window. The default is to place the window in a layout dependent manner, typically, after the currently active window. See <b>--next-to to use a window other than the currently active window.</b> <p>Choices: default, after, before, first, hsplit, last, neighbor, split, vsplit</p> </dd> 
<dt><b>--next-to</b></dt> 
<dd>A match expression to select the window next to which the new window is created. See search_syntax for the syntax for specifying windows. If not specified defaults to the active window. When used via remote control this option is ignored unless the matched window is in the target tab (default active tab). When using <b>--type of tab, the tab will be created in the OS Window containing the matched window.</b></dd> 
<dt><b>--os-window-class</b></dt> 
<dd>Set the WM_CLASS property on X11 and the application id property on Wayland for the newly created OS window when using <b>--type. Defaults to whatever is used by the parent kitty process, which in turn defaults to kitty.</b></dd> 
<dt><b>--os-window-name</b></dt> 
<dd>Set the WM_NAME property on X11 for the newly created OS Window when using <b>--type. Defaults to</b> <b>--os-window-class.</b></dd> 
<dt><b>--os-window-title</b></dt> 
<dd>Set the title for the newly created OS window. This title will override any titles set by programs running in kitty. The special value current will copy the title from the OS Window containing the <b>--source-window.</b></dd> 
<dt><b>--os-window-state</b><i> [=normal]</i></dt> 
<dd>The initial state for the newly created OS Window. <p>Choices: normal, fullscreen, maximized, minimized</p> </dd> 
<dt><b>--os-window-position</b></dt> 
<dd>The position, for example 10x20, on screen at which to place the newly created OS Window. This may or may not work depending on the policies of the desktop environment/window manager. It never works on Wayland.</dd> 
<dt><b>--logo</b></dt> 
<dd>Path to a PNG image to use as the logo for the newly created window. See <b>window_logo_path. Relative paths are resolved from the kitty configuration directory.</b></dd> 
<dt><b>--logo-position</b></dt> 
<dd>The position for the window logo. Only takes effect if <b>--logo is specified. See</b> <b>window_logo_position.</b></dd> 
<dt><b>--logo-alpha</b><i> [=-1]</i></dt> 
<dd>The amount the window logo should be faded into the background. Only takes effect if <b>--logo is specified. See</b> <b>window_logo_alpha.</b></dd> 
<dt><b>--spacing</b></dt> 
<dd>Set the margin and padding for the newly created window. For example: margin=20 or padding-left=10 or margin-h=30. The shorthand form sets all values, the *-h and *-v variants set horizontal and vertical values. Can be specified multiple times. Note that this is ignored for overlay windows as these use the settings from the base window.</dd> 
<dt><b>--hold-after-ssh</b><i> [=no]</i></dt> 
<dd>When using <b>--cwd=current or similar from a window that is running the ssh kitten, the new window will run a local shell after disconnecting from the remote host, when this option is specified.</b></dd> 
<dt><b>--max-file-size</b><i> [=8]</i></dt> 
<dd>The maximum allowed size (in MB) of files to edit. Since the file data has to be base64 encoded and transmitted over the tty device, overly large files will not perform well.</dd> 
<dt><b>--help, -h</b><i> [=no]</i></dt> 
<dd>Show help for this command</dd>
</dl>
