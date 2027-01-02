---
title: "kitty(1)"
name: "kitty"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitty/"
description: "kitty – The fast, feature rich terminal emulator"
---

<p>kitty - The fast, feature rich terminal emulator</p> 
<pre>kitty [options] [program-to-run ...]
</pre>
<p>Run the kitty terminal emulator. You can also specify the program to run inside kitty as normal arguments following the options. For example: kitty --hold sh -c &quot;echo hello, world&quot;</p>
<p>For comprehensive documentation for kitty, please see: &lt;https://sw.kovidgoyal.net/kitty/&gt;</p> <h2>Options</h2> <dl> 
<dt><b>--app-id &lt;CLS&gt;, --class &lt;CLS&gt;</b></dt> 
<dd>On Wayland set the application id. On X11 set the class part of the WM_CLASS window property. Default: <b>kitty</b></dd>
</dl><dl> 
<dt><b>--name &lt;NAME&gt;, --os-window-tag &lt;NAME&gt;</b></dt> 
<dd>On Wayland, set the window tag, when specified. On X11, set the name part of the WM_CLASS property, when unset, defaults to using the value from <b>kitty --class</b>.</dd>
</dl><dl> 
<dt><b>--title &lt;TITLE&gt;, -T &lt;TITLE&gt;</b></dt> 
<dd>Set the OS window title. This will override any title set by the program running inside kitty, permanently fixing the OS window's title. So only use this if you are running a program that does not set titles.</dd>
</dl><dl> 
<dt><b>--config &lt;CONFIG&gt;, -c &lt;CONFIG&gt;</b></dt> 
<dd>Specify a path to the configuration file(s) to use. All configuration files are merged onto the builtin <b>kitty.conf</b>, overriding the builtin values. This option can be specified multiple times to read multiple configuration files in sequence, which are merged. Use the special value <b>NONE</b> to not load any config file. <p>If this option is not specified, config files are searched for in the order: <b>$XDG_CONFIG_HOME/kitty/kitty.conf</b>, <b>~/.config/kitty/kitty.conf</b>, <b>$XDG_CONFIG_DIRS/kitty/kitty.conf</b>. The first one that exists is used as the config file.</p> <p>If the environment variable <b>KITTY_CONFIG_DIRECTORY</b> is specified, that directory is always used and the above searching does not happen.</p> <p>If <b>/etc/xdg/kitty/kitty.conf</b> exists, it is merged before (i.e. with lower priority) than any user config files. It can be used to specify system-wide defaults for all users. You can use either <b>-</b> or <b>/dev/stdin</b> to read the config from STDIN.</p> </dd>
</dl><dl> 
<dt><b>--override &lt;OVERRIDE&gt;, -o &lt;OVERRIDE&gt;</b></dt> 
<dd>Override individual configuration options, can be specified multiple times. Syntax: name=value. For example: <b>kitty -o</b> font_size=20</dd>
</dl><dl> 
<dt><b>--directory &lt;DIRECTORY&gt;, --working-directory &lt;DIRECTORY&gt;, -d &lt;DIRECTORY&gt;</b></dt> 
<dd>Change to the specified directory when launching. Default: <b>.</b></dd>
</dl><dl> 
<dt><b>--detach [=no]</b></dt> 
<dd>Detach from the controlling terminal, if any. On macOS use <b>open -a kitty.app -n</b> instead.</dd>
</dl><dl> 
<dt><b>--detached-log &lt;DETACHED_LOG&gt;</b></dt> 
<dd>Path to a log file to store STDOUT/STDERR when using <b>--detach</b></dd>
</dl><dl> 
<dt><b>--session &lt;SESSION&gt;</b></dt> 
<dd>Path to a file containing the startup session (tabs, windows, layout, programs). Use - to read from STDIN. See Sessions for details and an example. Environment variables in the file name are expanded, relative paths are resolved relative to the kitty configuration directory. The special value <b>none</b> means no session will be used, even if the <b>startup_session</b> option has been specified in kitty.conf. Note that using this option means the command line arguments to kitty specifying a program to run are ignored.</dd>
</dl><dl> 
<dt><b>--hold [=no]</b></dt> 
<dd>Remain open, at a shell prompt, after child process exits. Note that this only affects the first window. You can quit by either using the close window shortcut or running the exit command.</dd>
</dl><dl> 
<dt><b>--single-instance [=no], -1 [=no]</b></dt> 
<dd>If specified only a single instance of kitty will run. New invocations will instead create a new top-level window in the existing kitty instance. This allows kitty to share a single sprite cache on the GPU and also reduces startup time. You can also have separate groups of kitty instances by using the <b>kitty --instance-group</b> option. You can use the <b>kitty --start-as</b><b>=hidden</b> flag to start a background kitty instance that acts as a server.</dd>
</dl><dl> 
<dt><b>--instance-group &lt;INSTANCE_GROUP&gt;</b></dt> 
<dd>Used in combination with the <b>kitty --single-instance</b> option. All kitty invocations with the same <b>kitty --instance-group</b> will result in new windows being created in the first kitty instance within that group.</dd>
</dl><dl> 
<dt><b>--wait-for-single-instance-window-close [=no]</b></dt> 
<dd>Normally, when using <b>kitty --single-instance</b>, kitty will open a new window in an existing instance and quit immediately. With this option, it will not quit till the newly opened window is closed. Note that if no previous instance is found, then kitty will wait anyway, regardless of this option.</dd>
</dl><dl> 
<dt><b>--listen-on &lt;LISTEN_ON&gt;</b></dt> 
<dd>Listen on the specified socket address for control messages. For example, <b>kitty --listen-on</b><b>=unix:/tmp/mykitty</b> or <b>kitty --listen-on</b><b>=tcp:localhost:12345</b>. On Linux systems, you can also use abstract UNIX sockets, not associated with a file, like this: <b>kitty --listen-on</b><b>=unix:@mykitty</b>. Environment variables are expanded and relative paths are resolved with respect to the temporary directory. To control kitty, you can send commands to it with kitten @ using the <b>kitten @ --to</b> option to specify this address. Note that if you run kitten @ within a kitty window, there is no need to specify the <b>kitten @ --to</b> option as it will automatically read from the environment. Note that this will be ignored unless <b>allow_remote_control</b> is set to either: <b>yes</b>, <b>socket</b> or <b>socket-only</b>. This can also be specified in <b>kitty.conf</b>. To start in headless mode, without an actual window, use <b>kitty --start-as</b><b>=hidden</b>.</dd>
</dl><dl> 
<dt><b>--start-as &lt;START_AS&gt;</b></dt> 
<dd>Control how the initial kitty OS window is created. Note that this is applies to all OS Windows if you use the <b>kitty --session</b> option to create multiple OS Windows. Any OS Windows state specified in the session file gets overriden. Default: <b>normal</b> Choices: <b>fullscreen</b>, <b>hidden</b>, <b>maximized</b>, <b>minimized</b>, <b>normal</b></dd>
</dl><dl> 
<dt><b>--position &lt;POSITION&gt;</b></dt> 
<dd>The position, for example 10x20, on screen at which to place the first kitty OS Window created by this invocation. This may or may not work depending on the policies of the desktop environment/window manager. It never works on Wayland. See also <b>remember_window_position</b> to have kitty automatically try to restore the previous window position.</dd>
</dl><dl> 
<dt><b>--grab-keyboard [=no]</b></dt> 
<dd>Grab the keyboard. This means global shortcuts defined in the OS will be passed to kitty instead. Useful if you want to create an OS modal window. How well this works depends on the OS/window manager/desktop environment. On Wayland it works only if the compositor implements the inhibit-keyboard-shortcuts protocol &lt;https://wayland.app/protocols/keyboard-shortcuts-inhibit-unstable-v1&gt;. On macOS Apple doesn't allow applications to grab the keyboard without special permissions, so it doesn't work.</dd>
</dl><h3>Debugging options</h3> <dl> 
<dt><b>--version [=no], -v [=no]</b></dt> 
<dd>The current kitty version.</dd>
</dl><dl> 
<dt><b>--dump-commands [=no]</b></dt> 
<dd>Output commands received from child process to STDOUT.</dd>
</dl><dl> 
<dt><b>--replay-commands &lt;REPLAY_COMMANDS&gt;</b></dt> 
<dd>Replay previously dumped commands. Specify the path to a dump file previously created by <b>kitty --dump-commands</b>. You can open a new kitty window to replay the commands with:</dd>
</dl> 
<pre>kitty sh -c &quot;kitty --replay-commands /path/to/dump/file; read&quot;
</pre>
<dl> 
<dt><b>--dump-bytes &lt;DUMP_BYTES&gt;</b></dt> 
<dd>Path to file in which to store the raw bytes received from the child process.</dd>
</dl><dl> 
<dt><b>--debug-gl [=no], --debug-rendering [=no]</b></dt> 
<dd>Debug rendering commands. This will cause all OpenGL calls to check for errors instead of ignoring them. Also prints out miscellaneous debug information. Useful when debugging rendering problems.</dd>
</dl><dl> 
<dt><b>--debug-input [=no], --debug-keyboard [=no]</b></dt> 
<dd>Print out key and mouse events as they are received.</dd>
</dl><dl> 
<dt><b>--debug-font-fallback [=no]</b></dt> 
<dd>Print out information about the selection of fallback fonts for characters not present in the main font.</dd>
</dl><dl> 
<dt><b>--watcher &lt;WATCHER&gt;</b></dt> 
<dd>This option is deprecated in favor of the <b>watcher</b> option in <b>kitty.conf</b> and should not be used.</dd>
</dl><h2>Tabs and windows</h2>
<p><i>kitty</i> is capable of running multiple programs organized into tabs and windows. The top level of organization is the OS window. Each OS window consists of one or more tabs. Each tab consists of one or more kitty windows. The kitty windows can be arranged in multiple different layouts, like windows are organized in a tiling window manager. The keyboard controls (which are all customizable) for tabs and windows are:</p> <h3>Scrolling</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Shortcut</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Line up</td> <td><b>ctrl+shift+up</b> (also <b>⌥</b>+<b>⌘</b>+<b>⇞</b> and <b>⌘</b>+<b>↑</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Line down</td> <td><b>ctrl+shift+down</b> (also <b>⌥</b>+<b>⌘</b>+<b>⇟</b> and <b>⌘</b>+<b>↓</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Page up</td> <td><b>ctrl+shift+page_up</b> (also <b>⌘</b>+<b>⇞</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Page down</td> <td><b>ctrl+shift+page_down</b> (also <b>⌘</b>+<b>⇟</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Top</td> <td><b>ctrl+shift+home</b> (also <b>⌘</b>+<b>↖</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Bottom</td> <td><b>ctrl+shift+end</b> (also <b>⌘</b>+<b>↘</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Previous shell prompt</td> <td><b>ctrl+shift+z</b> (see Shell integration)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Next shell prompt</td> <td><b>ctrl+shift+x</b> (see Shell integration)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Browse scrollback in less</td> <td><b>ctrl+shift+h</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Browse last cmd output</td> <td><b>ctrl+shift+g</b> (see Shell integration)</td> </tr> <tr> <td style="border-right-style: solid;">Search scrollback in less</td> <td><b>ctrl+shift+/</b> (also <b>⌘</b>+<b>F</b> on macOS)</td> </tr>
</table>
<p>The scroll actions only take effect when the terminal is in the main screen. When the alternate screen is active (for example when using a full screen program like an editor) the key events are instead passed to program running in the terminal.</p> <h3>Tabs</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Shortcut</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">New tab</td> <td><b>ctrl+shift+t</b> (also <b>⌘</b>+<b>t</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Close tab</td> <td><b>ctrl+shift+q</b> (also <b>⌘</b>+<b>w</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Next tab</td> <td><b>ctrl+shift+right</b> (also <b>⌃</b>+<b>⇥</b> and <b>⇧</b>+<b>⌘</b>+<b>]</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Previous tab</td> <td><b>ctrl+shift+left</b> (also <b>⇧</b>+<b>⌃</b>+<b>⇥</b> and <b>⇧</b>+<b>⌘</b>+<b>[</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Next layout</td> <td><b>ctrl+shift+l</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Move tab forward</td> <td><b>ctrl+shift+.</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Move tab backward</td> <td><b>ctrl+shift+,</b></td> </tr> <tr> <td style="border-right-style: solid;">Set tab title</td> <td><b>ctrl+shift+alt+t</b> (also <b>⇧</b>+<b>⌘</b>+<b>i</b> on macOS)</td> </tr>
</table> <h3>Windows</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Shortcut</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">New window</td> <td><b>ctrl+shift+enter</b> (also <b>⌘</b>+<b>↩</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">New OS window</td> <td><b>ctrl+shift+n</b> (also <b>⌘</b>+<b>n</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Close window</td> <td><b>ctrl+shift+w</b> (also <b>⇧</b>+<b>⌘</b>+<b>d</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Resize window</td> <td><b>ctrl+shift+r</b> (also <b>⌘</b>+<b>r</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Next window</td> <td><b>ctrl+shift+]</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Previous window</td> <td><b>ctrl+shift+[</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Move window forward</td> <td><b>ctrl+shift+f</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Move window backward</td> <td><b>ctrl+shift+b</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Move window to top</td> <td><b>ctrl+shift+`</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Visually focus window</td> <td><b>ctrl+shift+f7</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Visually swap window</td> <td><b>ctrl+shift+f8</b></td> </tr> <tr> <td style="border-right-style: solid;">Focus specific window</td> <td><b>ctrl+shift+1</b>, <b>ctrl+shift+2</b> ... <b>ctrl+shift+0</b> (also <b>⌘</b>+<b>1</b>, <b>⌘</b>+<b>2</b> ... <b>⌘</b>+<b>9</b> on macOS) (clockwise from the top-left)</td> </tr>
</table>
<p>Additionally, you can define shortcuts in <b>kitty.conf</b> to focus neighboring windows and move windows around (similar to window movement in <b>vim</b>):</p> 
<pre>map ctrl+left neighboring_window left
map shift+left move_window right
map ctrl+down neighboring_window down
map shift+down move_window up
...
</pre>
<p>You can also define a shortcut to switch to the previously active window:</p> 
<pre>map ctrl+p nth_window -1
</pre>
<p><b>nth_window</b> will focus the nth window for positive numbers (starting from zero) and the previously active windows for negative numbers.</p>
<p>To switch to the nth OS window, you can define <b>nth_os_window</b>. Only positive numbers are accepted, starting from one.</p>
<p>You can define shortcuts to detach the current window and move it to another tab or another OS window:</p> 
<pre># moves the window into a new OS window
map ctrl+f2 detach_window
# moves the window into a new tab
map ctrl+f3 detach_window new-tab
# moves the window into the previously active tab
map ctrl+f3 detach_window tab-prev
# moves the window into the tab at the left of the active tab
map ctrl+f3 detach_window tab-left
# moves the window into a new tab created to the left of the active tab
map ctrl+f3 detach_window new-tab-left
# asks which tab to move the window into
map ctrl+f4 detach_window ask
</pre>
<p>Similarly, you can detach the current tab, with:</p> 
<pre># moves the tab into a new OS window
map ctrl+f2 detach_tab
# asks which OS Window to move the tab into
map ctrl+f4 detach_tab ask
</pre>
<p>Note that tabs can be re-arranged, detached and moved to another OS Window in the same kitty instance using drag and drop.</p>
<p>Finally, you can define a shortcut to close all windows in a tab other than the currently active window:</p> 
<pre>map f9 close_other_windows_in_tab
</pre>
<h2>Other keyboard shortcuts</h2>
<p>The full list of actions that can be mapped to key presses is available here. To learn how to do more sophisticated keyboard mappings, such as modal mappings, per application mappings, etc. see Making your keyboard dance.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Action</td> <td>Shortcut</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Show this help</td> <td><b>ctrl+shift+f1</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Copy to clipboard</td> <td><b>ctrl+shift+c</b> (also <b>⌘</b>+<b>c</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Paste from clipboard</td> <td><b>ctrl+shift+v</b> (also <b>⌘</b>+<b>v</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Paste from selection</td> <td><b>ctrl+shift+s</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Pass selection to program</td> <td><b>ctrl+shift+o</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Increase font size</td> <td><b>ctrl+shift+equal</b> (also <b>⌘</b>+<b>+</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Decrease font size</td> <td><b>ctrl+shift+minus</b> (also <b>⌘</b>+<b>-</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Restore font size</td> <td><b>ctrl+shift+backspace</b> (also <b>⌘</b>+<b>0</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Toggle fullscreen</td> <td><b>ctrl+shift+f11</b> (also <b>⌃</b>+<b>⌘</b>+<b>f</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Toggle maximized</td> <td><b>ctrl+shift+f10</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Input Unicode character</td> <td><b>ctrl+shift+u</b> (also <b>⌃</b>+<b>⌘</b>+<b>space</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Open URL in web browser</td> <td><b>ctrl+shift+e</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Reset the terminal</td> <td><b>ctrl+shift+delete</b> (also <b>⌥</b>+<b>⌘</b>+<b>r</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Edit <b>kitty.conf</b></td> <td><b>ctrl+shift+f2</b> (also <b>⌘</b>+<b>,</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Reload <b>kitty.conf</b></td> <td><b>ctrl+shift+f5</b> (also <b>⌃</b>+<b>⌘</b>+<b>,</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Debug <b>kitty.conf</b></td> <td><b>ctrl+shift+f6</b> (also <b>⌥</b>+<b>⌘</b>+<b>,</b> on macOS)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Open a <i>kitty</i> shell</td> <td><b>ctrl+shift+escape</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Increase background opacity</td> <td><b>ctrl+shift+a&gt;m</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Decrease background opacity</td> <td><b>ctrl+shift+a&gt;l</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Full background opacity</td> <td><b>ctrl+shift+a&gt;1</b></td> </tr> <tr> <td style="border-right-style: solid;">Reset background opacity</td> <td><b>ctrl+shift+a&gt;d</b></td> </tr>
</table> <h2>See also</h2>
<p>See kitty.conf(5)</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
