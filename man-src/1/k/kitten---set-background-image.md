---
title: "kitten-@-set-background-image(1)"
name: "kitten---set-background-image"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten---set-background-image/"
description: "kitten-@-set-background-image – Set the background image"
---

<p>kitten-@-set-background-image - Set the background image</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten @ set-background-image PATH_TO_IMAGE_OR_INDEX</code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Set the background image for the specified OS windows. You must specify the path to an image that will be used as the background. If you specify the special value none then any existing image will be removed. Supported image formats are: PNG, JPEG, WEBP, GIF, BMP, TIFF</p>
<p>You can also specify an index to change the background image to one of the pre-configured set of background images. The index is either a number, or a number preceeded by the plus or minus sign which acts as an increment. If the index falls outside the range of configured images, the first configured image is used. For example: set-background -- -1 or set-background 3</p> <h2>Options</h2>
<dl> 
<dt><b>--all, -a</b><i> [=no]</i></dt> 
<dd>By default, background image is only changed for the currently active OS window. This option will cause the image to be changed in all windows.</dd> 
<dt><b>--configured, -c</b><i> [=no]</i></dt> 
<dd>Change the configured background image which is used for new OS windows. Note that an index with this option is not supported. Specifying none will erase *all* configured background images.</dd> 
<dt><b>--layout</b><i> [=configured]</i></dt> 
<dd>How the image should be displayed. A value of configured will use the configured value. <p>Choices: configured, centered, clamped, cscaled, mirror-tiled, scaled, tiled</p> </dd> 
<dt><b>--no-response</b><i> [=no]</i></dt> 
<dd>Don't wait for a response from kitty. This means that even if setting the background image failed, the command will exit with a success code.</dd> 
<dt><b>--match, -m</b></dt> 
<dd>The window to match. Match specifications are of the form: field:query. Where field can be one of: id, title, pid, cwd, cmdline, num, env, var, state, neighbor, session and recent. query is the expression to match. Expressions can be either a number or a regular expression, and can be combined using Boolean operators. <p>The special value all matches all windows.</p> <p>For numeric fields: id, pid, num and recent, the expression is interpreted as a number, not a regular expression. Negative values for id match from the highest id number down, in particular, -1 is the most recently created window.</p> <p>The field num refers to the window position in the current tab, starting from zero and counting clockwise (this is the same as the order in which the windows are reported by the kitten @ ls command).</p> <p>The window id of the current window is available as the <b>KITTY_WINDOW_ID environment variable.</b></p> <p>The field recent refers to recently active windows in the currently active tab, with zero being the currently active window, one being the previously active window and so on.</p> <p>The field neighbor refers to a neighbor of the active window in the specified direction, which can be: left, right, top or bottom.</p> <p>The field session matches windows that were created in the specified session. Use the expression ^$ to match windows that were not created in a session and . to match the currently active session and ~ to match either the currently active session or the last active session when no session is active.</p> <p>When using the env field to match on environment variables, you can specify only the environment variable name or a name and value, for example, env:MY_ENV_VAR=2.</p> <p>Similarly, the var field matches on user variables set on the window. You can specify name or name and value as with the env field.</p> <p>The field state matches on the state of the window. Supported states are: active, focused, needs_attention, parent_active, parent_focused, focused_os_window, self, overlay_parent. Active windows are the windows that are active in their parent tab. There is only one focused window and it is the window to which keyboard events are delivered. If no window is focused, the last focused window is matched. The value focused_os_window matches all windows in the currently focused OS window. The value self matches the window in which the remote control command is run. The value overlay_parent matches the window that is under the self window, when the self window is an overlay.</p> <p>Note that you can use the kitten @ ls command to get a list of windows.</p> </dd> 
<dt><b>--help, -h</b><i> [=no]</i></dt> 
<dd>Show help for this command</dd>
</dl> <h2>Global options</h2>
<dl> 
<dt><b>--to</b></dt> 
<dd>An address for the kitty instance to control. Corresponds to the address given to the kitty instance via the <b>--listen-on option or the</b> <b>listen_on setting in</b> <i>kitty.conf. If not specified, the environment variable</i> <b>KITTY_LISTEN_ON is checked. If that is also not found, messages are sent to the controlling terminal for this process, i.e. they will only work if this process is run within a kitty window.</b></dd> 
<dt><b>--password</b></dt> 
<dd>A password to use when contacting kitty. This will cause kitty to ask the user for permission to perform the specified action, unless the password has been accepted before or is pre-configured in <i>kitty.conf. To use a blank password specify</i> <b>--use-password as always.</b></dd> 
<dt><b>--password-file</b><i> [=rc-pass]</i></dt> 
<dd>A file from which to read the password. Trailing whitespace is ignored. Relative paths are resolved from the kitty configuration directory. Use - to read from STDIN. Use fd:num to read from the file descriptor num. Used if no <b>--password is supplied. Defaults to checking for the</b> <i>rc-pass file in the kitty configuration directory.</i></dd> 
<dt><b>--password-env</b><i> [=KITTY_RC_PASSWORD]</i></dt> 
<dd>The name of an environment variable to read the password from. Used if no <b>--password-file is supplied. Defaults to checking the environment variable</b> <b>KITTY_RC_PASSWORD.</b></dd> 
<dt><b>--use-password</b><i> [=if-available]</i></dt> 
<dd>If no password is available, kitty will usually just send the remote control command without a password. This option can be used to force it to always or never use the supplied password. If set to always and no password is provided, the blank password is used. <p>Choices: if-available, always, never</p> </dd>
</dl>
