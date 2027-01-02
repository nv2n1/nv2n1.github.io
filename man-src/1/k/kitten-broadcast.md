---
title: "kitten-broadcast(1)"
name: "kitten-broadcast"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-broadcast/"
description: "kitten-broadcast – Broadcast typed text to kitty windows"
---

<p>kitten-broadcast - Broadcast typed text to kitty windows</p> <h2>Overview</h2>
<p><i>Type text in all kitty windows simultaneously</i></p>
<p>The <b>broadcast</b> kitten can be used to type text simultaneously in all kitty windows (or a subset as desired).</p>
<p>To use it, simply create a mapping in <b>kitty.conf</b> such as:</p> 
<pre>map f1 launch --allow-remote-control kitty +kitten broadcast
</pre>
<p>Then press the <b>F1</b> key and whatever you type in the newly created window will be sent to all kitty windows.</p>
<p>You can use the options described below to control which windows are selected.</p>
<p>For example, only broadcast to other windows in the current tab:</p> 
<pre>map f1 launch --allow-remote-control kitty +kitten broadcast --match-tab state:focused
</pre>
<h2>Source code for broadcast</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/broadcast&gt;.</p> <h2>Command line interface</h2> 
<pre>kitty +kitten broadcast [options] [initial text to send ...]
</pre>
<p>Broadcast typed text to kitty windows. By default text is sent to all windows, unless one of the matching options is specified</p> <h3>Options</h3> <dl> 
<dt><b>--hide-input-toggle &lt;HIDE_INPUT_TOGGLE&gt;</b></dt> 
<dd>Key to press that will toggle hiding of the input in the broadcast window itself. Useful while typing a password, prevents the password from being visible on the screen. Default: <b>Ctrl+Alt+Esc</b></dd>
</dl><dl> 
<dt><b>--end-session &lt;END_SESSION&gt;</b></dt> 
<dd>Key to press to end the broadcast session. Default: <b>Ctrl+Esc</b></dd>
</dl><dl> 
<dt><b>--match &lt;MATCH&gt;, -m &lt;MATCH&gt;</b></dt> 
<dd>The window to match. Match specifications are of the form: field:query. Where field can be one of: <b>id</b>, <b>title</b>, <b>pid</b>, <b>cwd</b>, <b>cmdline</b>, <b>num</b>, <b>env</b>, <b>var</b>, <b>state</b>, <b>neighbor</b>, <b>session</b> and <b>recent</b>. query is the expression to match. Expressions can be either a number or a regular expression, and can be combined using Boolean operators. <p>The special value <b>all</b> matches all windows.</p> <p>For numeric fields: <b>id</b>, <b>pid</b>, <b>num</b> and <b>recent</b>, the expression is interpreted as a number, not a regular expression. Negative values for <b>id</b> match from the highest id number down, in particular, -1 is the most recently created window.</p> <p>The field <b>num</b> refers to the window position in the current tab, starting from zero and counting clockwise (this is the same as the order in which the windows are reported by the kitten @ ls command).</p> <p>The window id of the current window is available as the <b>KITTY_WINDOW_ID</b> environment variable.</p> <p>The field <b>recent</b> refers to recently active windows in the currently active tab, with zero being the currently active window, one being the previously active window and so on.</p> <p>The field <b>neighbor</b> refers to a neighbor of the active window in the specified direction, which can be: <b>left</b>, <b>right</b>, <b>top</b> or <b>bottom</b>.</p> <p>The field <b>session</b> matches windows that were created in the specified session. Use the expression <b>^$</b> to match windows that were not created in a session and <b>.</b> to match the currently active session and <b>~</b> to match either the currently active session or the last active session when no session is active.</p> <p>When using the <b>env</b> field to match on environment variables, you can specify only the environment variable name or a name and value, for example, <b>env:MY_ENV_VAR=2</b>.</p> <p>Similarly, the <b>var</b> field matches on user variables set on the window. You can specify name or name and value as with the <b>env</b> field.</p> <p>The field <b>state</b> matches on the state of the window. Supported states are: <b>active</b>, <b>focused</b>, <b>needs_attention</b>, <b>parent_active</b>, <b>parent_focused</b>, <b>focused_os_window</b>, <b>self</b>, <b>overlay_parent</b>. Active windows are the windows that are active in their parent tab. There is only one focused window and it is the window to which keyboard events are delivered. If no window is focused, the last focused window is matched. The value <b>focused_os_window</b> matches all windows in the currently focused OS window. The value <b>self</b> matches the window in which the remote control command is run. The value <b>overlay_parent</b> matches the window that is under the <b>self</b> window, when the self window is an overlay.</p> <p>Note that you can use the kitten @ ls command to get a list of windows.</p> </dd>
</dl><dl> 
<dt><b>--match-tab &lt;MATCH_TAB&gt;, -t &lt;MATCH_TAB&gt;</b></dt> 
<dd>The tab to match. Match specifications are of the form: field:query. Where field can be one of: <b>id</b>, <b>index</b>, <b>title</b>, <b>window_id</b>, <b>window_title</b>, <b>pid</b>, <b>cwd</b>, <b>cmdline</b> <b>env</b>, <b>var</b>, <b>state</b>, <b>session</b> and <b>recent</b>. query is the expression to match. Expressions can be either a number or a regular expression, and can be combined using Boolean operators. <p>The special value <b>all</b> matches all tabs.</p> <p>For numeric fields: <b>id</b>, <b>index</b>, <b>window_id</b>, <b>pid</b> and <b>recent</b>, the expression is interpreted as a number, not a regular expression. Negative values for <b>id</b>/<b>window_id</b> match from the highest id number down, in particular, -1 is the most recently created tab/window.</p> <p>When using <b>title</b> or <b>id</b>, first a matching tab is looked for, and if not found a matching window is looked for, and the tab for that window is used.</p> <p>You can also use <b>window_id</b> and <b>window_title</b> to match the tab that contains the window with the specified id or title.</p> <p>The <b>index</b> number is used to match the nth tab in the currently active OS window. The <b>recent</b> number matches recently active tabs in the currently active OS window, with zero being the currently active tab, one the previously active tab and so on.</p> <p>The field <b>session</b> matches tabs that were created in the specified session. Use the expression <b>^$</b> to match windows that were not created in a session and <b>.</b> to match the currently active session and <b>~</b> to match either the currently active session or the last active session when no session is active.</p> <p>When using the <b>env</b> field to match on environment variables, you can specify only the environment variable name or a name and value, for example, <b>env:MY_ENV_VAR=2</b>. Tabs containing any window with the specified environment variables are matched. Similarly, <b>var</b> matches tabs containing any window with the specified user variable.</p> <p>The field <b>state</b> matches on the state of the tab. Supported states are: <b>active</b>, <b>focused</b>, <b>needs_attention</b>, <b>parent_active</b>, <b>parent_focused</b> and <b>focused_os_window</b>. Active tabs are the tabs that are active in their parent OS window. There is only one focused tab and it is the tab to which keyboard events are delivered. If no tab is focused, the last focused tab is matched. The value <b>focused_os_window</b> matches all tabs in the currently focused OS window.</p> <p>Note that you can use the kitten @ ls command to get a list of tabs.</p> </dd>
</dl><h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
