---
title: "kitten-quick-access-terminal(1)"
name: "kitten-quick-access-terminal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-quick-access-terminal/"
description: "kitten-quick-access-terminal – A quick access terminal window that you can bring up instantly with a keypress or a command."
---

<p>kitten-quick-access-terminal - A quick access terminal window that you can bring up instantly with a keypress or a command.</p> <h2>Overview</h2>
<p>Added in version 0.42.0: See here for what platforms it works on.</p>

<p>This kitten can be used to make a quick access terminal, that appears and disappears at a key press. To do so use the following command:</p> 
<pre>kitten quick-access-terminal
</pre>
<p>Run this command in a terminal, and a quick access kitty window will show up at the top of your screen. Run it again, and the window will be hidden.</p>
<p>To make the terminal appear and disappear at a key press:</p>
<p>In Linux, simply assign the above command to a global shortcut in your window manager. In macOS, go to System Preferences-&gt;Keyboard-&gt;Keyboard Shortcuts-&gt;Services-&gt;General and set a shortcut for the Quick access to kitty entry.</p> <h2>Configuration</h2>
<p>You can configure the appearance and behavior of the quick access window by creating a <b>quick-access-terminal.conf</b> file in your kitty config folder. In particular, you can use the <b>kitty_conf</b> option to change various kitty settings, just for the quick access window.</p>
<p><b>Note:</b></p> <p>This kitten uses the panel kitten under the hood. You can use the techniques described there for remote controlling the quick access window, remember to add <b>kitty_override allow_remote_control=socket-only</b> and <b>kitty_override</b> <b>listen_on=unix:/tmp/whatever</b> to <b>quick-access-terminal.conf</b>.</p><p>See below for the supported configuration directives:</p> <h2>Window appearance</h2> <dl> 
<dt><b>lines</b></dt> 

</dl>
<pre>lines 25
</pre>
<p>The number of lines shown in the panel. Ignored for background, centered, and vertical panels. If it has the suffix <b>px</b> then it sets the height of the panel in pixels instead of lines.</p> <dl> 
<dt><b>columns</b></dt> 

</dl>
<pre>columns 80
</pre>
<p>The number of columns shown in the panel. Ignored for background, centered, and horizontal panels. If it has the suffix <b>px</b> then it sets the width of the panel in pixels instead of columns.</p> <dl> 
<dt><b>edge</b></dt> 

</dl>
<pre>edge top
</pre>
<p>Which edge of the screen to place the panel on. Note that some window managers (such as i3) do not support placing docked windows on the left and right edges. The value <b>background</b> means make the panel the &quot;desktop wallpaper&quot;. Note that when using sway if you set a background in your sway config it will cover the background drawn using this kitten. Additionally, there are three more values: <b>center</b>, <b>center-sized</b> and <b>none</b>. The value <b>center</b> anchors the panel to all sides and covers the entire display (on macOS the part of the display not covered by titlebar and dock). The panel can be shrunk and placed using the margin parameters. The value <b>none</b> anchors the panel to the top left corner and should be placed using the margin parameters. Its size is set by <b>lines</b> and <b>columns</b>. The value <b>center-sized</b> is just like <b>none</b> except that the panel is centered instead of in the top left corner and the margins have no effect.</p> <dl> 
<dt><b>layer</b></dt> 

</dl>
<pre>layer overlay
</pre>
<p>Controls the z-index layer on which the quick access terminal is displayed. On Linux, if you want the quick access terminal to inter operate with IME systems, you might need to change this to <b>top</b>. See the documentation of the <b>kitty +kitten panel --layer</b> for details.</p> <dl> 
<dt><b>background_opacity</b></dt> 

</dl>
<pre>background_opacity 0.85
</pre>
<p>The background opacity of the window. This works the same as the kitty option of the same name, it is present here as it has a different default value for the quick access terminal.</p> <dl> 
<dt><b>hide_on_focus_loss</b></dt> 

</dl>
<pre>hide_on_focus_loss no
</pre>
<p>Hide the window when it loses keyboard focus automatically. Using this option will force <b>focus_policy</b> to <b>on-demand</b>.</p> <dl> 
<dt><b>grab_keyboard</b></dt> 

</dl>
<pre>grab_keyboard no
</pre>
<p>Grab the keyboard. This means global shortcuts defined in the OS will be passed to kitty instead. Useful if you want to create an OS modal window. How well this works depends on the OS/window manager/desktop environment. On Wayland it works only if the compositor implements the inhibit-keyboard-shortcuts protocol &lt;https://wayland.app/protocols/keyboard-shortcuts-inhibit-unstable-v1&gt;. On macOS Apple doesn't allow applications to grab the keyboard without special permissions, so it doesn't work.</p> <dl> 
<dt><b>margin_left</b></dt> 

</dl>
<pre>margin_left 0
</pre>
<p>Set the left margin for the panel, in pixels. Has no effect for right edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol.</p> <dl> 
<dt><b>margin_right</b></dt> 

</dl>
<pre>margin_right 0
</pre>
<p>Set the right margin for the panel, in pixels. Has no effect for left edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol.</p> <dl> 
<dt><b>margin_top</b></dt> 

</dl>
<pre>margin_top 0
</pre>
<p>Set the top margin for the panel, in pixels. Has no effect for bottom edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol.</p> <dl> 
<dt><b>margin_bottom</b></dt> 

</dl>
<pre>margin_bottom 0
</pre>
<p>Set the bottom margin for the panel, in pixels. Has no effect for top edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol.</p> <dl> 
<dt><b>kitty_conf</b></dt> 

</dl><p>Path to config file to use for kitty when drawing the window. Can be specified multiple times. By default, the normal kitty.conf is used. Relative paths are resolved with respect to the kitty config directory.</p> <dl> 
<dt><b>kitty_override</b></dt> 

</dl><p>Override individual kitty configuration options, can be specified multiple times. Syntax: kitty_override name=value. For example: <b>kitty_override font_size=20</b>.</p> <dl> 
<dt><b>app_id</b></dt> 

</dl>
<pre>app_id kitty-quick-access
</pre>
<p>On Wayland set the namespace of the layer shell surface. On X11 set the WM_CLASS assigned to the quick access window. (Linux only)</p> <dl> 
<dt><b>output_name</b></dt> 

</dl><p>The panel can only be displayed on a single monitor (output) at a time. This allows you to specify which output is used, by name. If not specified the compositor will choose an output automatically, typically the last output the user interacted with or the primary monitor. Run <b>kitten panel --output-name list</b> to get a list of available outputs. Use <b>listjson</b> for a json encoded output. Note that on Wayland the output can only be set at panel creation time, it cannot be changed after creation, nor is there anyway to display a single panel on all outputs. Please complain to the Wayland developers about this.</p> <dl> 
<dt><b>start_as_hidden</b></dt> 

</dl>
<pre>start_as_hidden no
</pre>
<p>Whether to start the quick access terminal hidden. Useful if you are starting it as part of system startup.</p> <dl> 
<dt><b>focus_policy</b></dt> 

</dl>
<pre>focus_policy exclusive
</pre>
<p>On a Wayland compositor that supports the wlr layer shell protocol, specify the focus policy for keyboard interactivity with the panel. Please refer to the wlr layer shell protocol documentation for more details. Note that different Wayland compositors behave very differently with <b>exclusive</b>, your mileage may vary. On macOS, <b>exclusive</b> and <b>on-demand</b> are currently the same.</p> <h2>Source code for quick_access_terminal</h2>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/quick_access_terminal&gt;.</p> <h2>Command line interface</h2> 
<pre>kitten quick_access_terminal [options] [cmdline-to-run ...]
</pre>
<p>A quick access terminal window that you can bring up instantly with a keypress or a command.</p> <h3>Options</h3> <dl> 
<dt><b>--config &lt;CONFIG&gt;, -c &lt;CONFIG&gt;</b></dt> 
<dd>Specify a path to the configuration file(s) to use. All configuration files are merged onto the builtin <b>quick-access-terminal.conf</b>, overriding the builtin values. This option can be specified multiple times to read multiple configuration files in sequence, which are merged. Use the special value <b>NONE</b> to not load any config file. <p>If this option is not specified, config files are searched for in the order: <b>$XDG_CONFIG_HOME/kitty/quick-access-terminal.conf</b>, <b>~/.config/kitty/quick-access-terminal.conf</b>, <b>$XDG_CONFIG_DIRS/kitty/quick-access-terminal.conf</b>. The first one that exists is used as the config file.</p> <p>If the environment variable <b>KITTY_CONFIG_DIRECTORY</b> is specified, that directory is always used and the above searching does not happen.</p> <p>If <b>/etc/xdg/kitty/quick-access-terminal.conf</b> exists, it is merged before (i.e. with lower priority) than any user config files. It can be used to specify system-wide defaults for all users. You can use either <b>-</b> or <b>/dev/stdin</b> to read the config from STDIN.</p> </dd>
</dl><dl> 
<dt><b>--override &lt;OVERRIDE&gt;, -o &lt;OVERRIDE&gt;</b></dt> 
<dd>Override individual configuration options, can be specified multiple times. Syntax: name=value. For example: -o lines=12</dd>
</dl><dl> 
<dt><b>--detach [=no]</b></dt> 
<dd>Detach from the controlling terminal, if any, running in an independent child process, the parent process exits immediately.</dd>
</dl><dl> 
<dt><b>--detached-log &lt;DETACHED_LOG&gt;</b></dt> 
<dd>Path to a log file to store STDOUT/STDERR when using <b>--detach</b></dd>
</dl><dl> 
<dt><b>--instance-group &lt;INSTANCE_GROUP&gt;</b></dt> 
<dd>The unique name of this quick access terminal Use a different name if you want multiple such terminals. Default: <b>quick-access</b></dd>
</dl><dl> 
<dt><b>--debug-rendering [=no]</b></dt> 
<dd>For debugging interactions with the compositor/window manager.</dd>
</dl><dl> 
<dt><b>--debug-input [=no]</b></dt> 
<dd>For debugging interactions with the compositor/window manager.</dd>
</dl><h2>Sample quick-access-terminal.conf</h2>
<p>You can download a sample <b>quick-access-terminal.conf</b> file with all default settings and comments describing each setting by clicking: <b>sample quick-access-terminal.conf</b>.</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
