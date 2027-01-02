---
title: "kitten-@-close-tab(1)"
name: "kitten---close-tab"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten---close-tab/"
description: "kitten-@-close-tab – Close the specified tabs"
---

<p>kitten-@-close-tab - Close the specified tabs</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten @ close-tab </code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Close an arbitrary set of tabs. The --match option can be used to specify complex sets of tabs to close. For example, to close all non-focused tabs in the currently focused OS window, use::</p>

<p> <br/> kitten @ close-tab --match &quot;not state:focused and state:parent_focused&quot;</p> <h2>Options</h2>
<dl> 
<dt><b>--match, -m</b></dt> 
<dd>The tab to match. Match specifications are of the form: field:query. Where field can be one of: id, index, title, window_id, window_title, pid, cwd, cmdline env, var, state, session and recent. query is the expression to match. Expressions can be either a number or a regular expression, and can be combined using Boolean operators. <p>The special value all matches all tabs.</p> <p>For numeric fields: id, index, window_id, pid and recent, the expression is interpreted as a number, not a regular expression. Negative values for id/window_id match from the highest id number down, in particular, -1 is the most recently created tab/window.</p> <p>When using title or id, first a matching tab is looked for, and if not found a matching window is looked for, and the tab for that window is used.</p> <p>You can also use window_id and window_title to match the tab that contains the window with the specified id or title.</p> <p>The index number is used to match the nth tab in the currently active OS window. The recent number matches recently active tabs in the currently active OS window, with zero being the currently active tab, one the previously active tab and so on.</p> <p>The field session matches tabs that were created in the specified session. Use the expression ^$ to match windows that were not created in a session and . to match the currently active session and ~ to match either the currently active session or the last active session when no session is active.</p> <p>When using the env field to match on environment variables, you can specify only the environment variable name or a name and value, for example, env:MY_ENV_VAR=2. Tabs containing any window with the specified environment variables are matched. Similarly, var matches tabs containing any window with the specified user variable.</p> <p>The field state matches on the state of the tab. Supported states are: active, focused, needs_attention, parent_active, parent_focused and focused_os_window. Active tabs are the tabs that are active in their parent OS window. There is only one focused tab and it is the tab to which keyboard events are delivered. If no tab is focused, the last focused tab is matched. The value focused_os_window matches all tabs in the currently focused OS window.</p> <p>Note that you can use the kitten @ ls command to get a list of tabs.</p> </dd> 
<dt><b>--no-response</b><i> [=no]</i></dt> 
<dd>Don't wait for a response indicating the success of the action. Note that using this option means that you will not be notified of failures.</dd> 
<dt><b>--self</b><i> [=no]</i></dt> 
<dd>Close the tab of the window this command is run in, rather than the active tab.</dd> 
<dt><b>--ignore-no-match</b><i> [=no]</i></dt> 
<dd>Do not return an error if no tabs are matched to be closed.</dd> 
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
