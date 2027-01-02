---
title: "kitten-@-get-text(1)"
name: "kitten---get-text"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten---get-text/"
description: "kitten-@-get-text – Get text from the specified window"
---

<p>kitten-@-get-text - Get text from the specified window</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten @ get-text </code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Get text from the specified window</p> <h2>Options</h2>
<dl> 
<dt><b>--match, -m</b></dt> 
<dd>The window to match. Match specifications are of the form: field:query. Where field can be one of: id, title, pid, cwd, cmdline, num, env, var, state, neighbor, session and recent. query is the expression to match. Expressions can be either a number or a regular expression, and can be combined using Boolean operators. <p>The special value all matches all windows.</p> <p>For numeric fields: id, pid, num and recent, the expression is interpreted as a number, not a regular expression. Negative values for id match from the highest id number down, in particular, -1 is the most recently created window.</p> <p>The field num refers to the window position in the current tab, starting from zero and counting clockwise (this is the same as the order in which the windows are reported by the kitten @ ls command).</p> <p>The window id of the current window is available as the <b>KITTY_WINDOW_ID environment variable.</b></p> <p>The field recent refers to recently active windows in the currently active tab, with zero being the currently active window, one being the previously active window and so on.</p> <p>The field neighbor refers to a neighbor of the active window in the specified direction, which can be: left, right, top or bottom.</p> <p>The field session matches windows that were created in the specified session. Use the expression ^$ to match windows that were not created in a session and . to match the currently active session and ~ to match either the currently active session or the last active session when no session is active.</p> <p>When using the env field to match on environment variables, you can specify only the environment variable name or a name and value, for example, env:MY_ENV_VAR=2.</p> <p>Similarly, the var field matches on user variables set on the window. You can specify name or name and value as with the env field.</p> <p>The field state matches on the state of the window. Supported states are: active, focused, needs_attention, parent_active, parent_focused, focused_os_window, self, overlay_parent. Active windows are the windows that are active in their parent tab. There is only one focused window and it is the window to which keyboard events are delivered. If no window is focused, the last focused window is matched. The value focused_os_window matches all windows in the currently focused OS window. The value self matches the window in which the remote control command is run. The value overlay_parent matches the window that is under the self window, when the self window is an overlay.</p> <p>Note that you can use the kitten @ ls command to get a list of windows.</p> </dd> 
<dt><b>--extent</b><i> [=screen]</i></dt> 
<dd>What text to get. The default of screen means all text currently on the screen. all means all the screen+scrollback and selection means the currently selected text. first_cmd_output_on_screen means the output of the first command that was run in the window on screen. last_cmd_output means the output of the last command that was run in the window. last_visited_cmd_output means the first command output below the last scrolled position via scroll_to_prompt. last_non_empty_output is the output from the last command run in the window that had some non empty output. The last four require shell_integration to be enabled. alternate means the text in the screen that is not currently visible (if the terminal is in the main screen this is the secondary/alternate screen and vice versa). alternate_scrollback is the same but also includes the scrollback buffer (if any). <p>Choices: screen, all, alternate, alternate_scrollback, first_cmd_output_on_screen, last_cmd_output, last_non_empty_output, last_visited_cmd_output, selection</p> </dd> 
<dt><b>--ansi</b><i> [=no]</i></dt> 
<dd>By default, only plain text is returned. With this flag, the text will include the ANSI formatting escape codes for colors, bold, italic, etc.</dd> 
<dt><b>--add-cursor</b><i> [=no]</i></dt> 
<dd>Add ANSI escape codes specifying the cursor position and style to the end of the text.</dd> 
<dt><b>--add-wrap-markers</b><i> [=no]</i></dt> 
<dd>Add carriage returns at every line wrap location (where long lines are wrapped at screen edges).</dd> 
<dt><b>--clear-selection</b><i> [=no]</i></dt> 
<dd>Clear the selection in the matched window, if any.</dd> 
<dt><b>--self</b><i> [=no]</i></dt> 
<dd>Get text from the window this command is run in, rather than the active window.</dd> 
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
