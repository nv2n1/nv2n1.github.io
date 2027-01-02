---
title: "kitten-panel(1)"
name: "kitten-panel"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-panel/"
description: "kitten-panel – Use a command line program to draw a GPU accelerated panel on your desktop"
---

<p>kitten-panel - Use a command line program to draw a GPU accelerated panel on your desktop</p> <h2>Overview</h2>
<p>Draw the desktop wallpaper or docks and panels using arbitrary terminal programs, For example, have btop &lt;https://github.com/aristocratos/btop&gt; or cava &lt;https://github.com/karlstav/cava/&gt; be your desktop wallpaper.</p>
<p>It is useful for showing status information or notifications on your desktop using terminal programs instead of GUI toolkits.</p>
<p>The screenshot to the side shows some uses of the panel kitten to draw various desktop components such as the background, a quick access floating terminal and a dock panel showing system information (Linux only).</p>
<p>Added in version 0.42.0: Support for macOS, see compatibility matrix for details. and X11 (background and overlay).</p>

<p>Added in version 0.34.0: Support for Wayland. See below for which Wayland compositors work.</p>

<p>Using this kitten is simple, for example:</p> 
<pre>kitten panel sh -c 'printf &quot;\n\n\nHello, world.&quot;; sleep 5s'
</pre>
<p>This will show <b>Hello, world.</b> at the top edge of your screen for five seconds. Here, the terminal program we are running is <b>sh</b> with a script to print out <b>Hello, world!</b>. You can make the terminal program as complex as you like, as demonstrated in the screenshots.</p>
<p>If you are on Wayland or macOS, you can, for instance, run:</p> 
<pre>kitten panel --edge=background htop
</pre>
<p>to display <b>htop</b> as your desktop background. Remember this works in everything but GNOME and also, in sway, you have to disable the background wallpaper as sway renders that over the panel kitten surface.</p>
<p>There are projects that make use of this facility to implement generalised panels and desktop components:</p> <ul> <li>kitty panel &lt;https://github.com/5hubham5ingh/kitty-panel&gt;</li> <li>pawbar &lt;https://github.com/codelif/pawbar&gt;</li>
</ul>
<h2>Controlling panels via remote control</h2>
<p>You can control panels via the kitty remote control facility. Create a panel with remote control enabled:</p> 
<pre>kitten panel -o allow_remote_control=socket-only --lines=2 \
    --listen-on=unix:/tmp/panel kitten run-shell
</pre>
<p>Now you can control this panel using remote control, for example to show/hide it, use:</p> 
<pre>kitten @ --to=unix:/tmp/panel resize-os-window --action=toggle-visibility
</pre>
<p>To move the panel to the bottom of the screen and increase its height:</p> 
<pre>kitten @ --to=unix:/tmp/panel resize-os-window --action=os-panel \
    --incremental edge=bottom lines=4
</pre>
<p>To create a new panel running the program top, in the same instance (like creating a new OS window):</p> 
<pre>kitten @ --to=unix:/tmp/panel launch --type=os-panel --os-panel edge=top \
    --os-panel lines=8 top
</pre>
<h3>Source code for panel</h3>
<p>The source code for this kitten is available on GitHub &lt;https://github.com/kovidgoyal/kitty/tree/master/kittens/panel&gt;.</p> <h3>Command Line Interface</h3> 
<pre>kitty +kitten panel [options] [cmdline-to-run ...]
</pre>
<p>Use a command line program to draw a GPU accelerated panel on your desktop</p> <h2>Options</h2> <dl> 
<dt><b>--lines &lt;LINES&gt;</b></dt> 
<dd>The number of lines shown in the panel. Ignored for background, centered, and vertical panels. If it has the suffix <b>px</b> then it sets the height of the panel in pixels instead of lines. Default: <b>1</b></dd>
</dl><dl> 
<dt><b>--columns &lt;COLUMNS&gt;</b></dt> 
<dd>The number of columns shown in the panel. Ignored for background, centered, and horizontal panels. If it has the suffix <b>px</b> then it sets the width of the panel in pixels instead of columns. Default: <b>1</b></dd>
</dl><dl> 
<dt><b>--margin-top &lt;MARGIN_TOP&gt;</b></dt> 
<dd>Set the top margin for the panel, in pixels. Has no effect for bottom edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--margin-left &lt;MARGIN_LEFT&gt;</b></dt> 
<dd>Set the left margin for the panel, in pixels. Has no effect for right edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--margin-bottom &lt;MARGIN_BOTTOM&gt;</b></dt> 
<dd>Set the bottom margin for the panel, in pixels. Has no effect for top edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--margin-right &lt;MARGIN_RIGHT&gt;</b></dt> 
<dd>Set the right margin for the panel, in pixels. Has no effect for left edge panels. Only works on macOS and Wayland compositors that supports the wlr layer shell protocol. Default: <b>0</b></dd>
</dl><dl> 
<dt><b>--edge &lt;EDGE&gt;</b></dt> 
<dd>Which edge of the screen to place the panel on. Note that some window managers (such as i3) do not support placing docked windows on the left and right edges. The value <b>background</b> means make the panel the &quot;desktop wallpaper&quot;. Note that when using sway if you set a background in your sway config it will cover the background drawn using this kitten. Additionally, there are three more values: <b>center</b>, <b>center-sized</b> and <b>none</b>. The value <b>center</b> anchors the panel to all sides and covers the entire display (on macOS the part of the display not covered by titlebar and dock). The panel can be shrunk and placed using the margin parameters. The value <b>none</b> anchors the panel to the top left corner and should be placed using the margin parameters. Its size is set by <b>--lines</b> and <b>--columns</b>. The value <b>center-sized</b> is just like <b>none</b> except that the panel is centered instead of in the top left corner and the margins have no effect. Default: <b>top</b> Choices: <b>background</b>, <b>bottom</b>, <b>center</b>, <b>center-sized</b>, <b>left</b>, <b>none</b>, <b>right</b>, <b>top</b></dd>
</dl><dl> 
<dt><b>--layer &lt;LAYER&gt;</b></dt> 
<dd>On a Wayland compositor that supports the wlr layer shell protocol, specifies the layer on which the panel should be drawn. This parameter is ignored and set to <b>background</b> if <b>--edge</b> is set to <b>background</b>. On macOS, maps these to appropriate NSWindow <i>levels</i>. Note that on macOS, you can use <b>macos_ns_window_layer</b> for more fine control over the layer, using the <b>--override</b> flag, for example: <b>--override macos_ns_window_layer=NSPopUpMenuWindowLevel</b>. Default: <b>bottom</b> Choices: <b>background</b>, <b>bottom</b>, <b>overlay</b>, <b>top</b></dd>
</dl><dl> 
<dt><b>--config &lt;CONFIG&gt;, -c &lt;CONFIG&gt;</b></dt> 
<dd>Path to config file to use for kitty when drawing the panel.</dd>
</dl><dl> 
<dt><b>--override &lt;OVERRIDE&gt;, -o &lt;OVERRIDE&gt;</b></dt> 
<dd>default= Override individual kitty configuration options, can be specified multiple times. Syntax: name=value. For example: <b>kitty +kitten panel -o</b> font_size=20</dd>
</dl><dl> 
<dt><b>--output-name &lt;OUTPUT_NAME&gt;</b></dt> 
<dd>The panel can only be displayed on a single monitor (output) at a time. This allows you to specify which output is used, by name. If not specified the compositor will choose an output automatically, typically the last output the user interacted with or the primary monitor. Use the special value <b>list</b> to get a list of available outputs. Use <b>listjson</b> for a json encoded output. Note that on Wayland the output can only be set at panel creation time, it cannot be changed after creation, nor is there anyway to display a single panel on all outputs. Please complain to the Wayland developers about this.</dd>
</dl><dl> 
<dt><b>--app-id &lt;CLS&gt;, --class &lt;CLS&gt;</b></dt> 
<dd>On Wayland set the namespace of the layer shell surface. On X11 set the class part of the WM_CLASS window property. Default: <b>kitty-panel</b></dd>
</dl><dl> 
<dt><b>--name &lt;NAME&gt;, --os-window-tag &lt;NAME&gt;</b></dt> 
<dd>On X11 sets the name part of the WM_CLASS property on X11, when unspecified uses the value from <b>kitty --class</b> on X11.</dd>
</dl><dl> 
<dt><b>--focus-policy &lt;FOCUS_POLICY&gt;</b></dt> 
<dd>On a Wayland compositor that supports the wlr layer shell protocol, specify the focus policy for keyboard interactivity with the panel. Please refer to the wlr layer shell protocol documentation for more details. Note that different Wayland compositors behave very differently with <b>exclusive</b>, your mileage may vary. On macOS, <b>exclusive</b> and <b>on-demand</b> are currently the same. Default: <b>not-allowed</b> Choices: <b>exclusive</b>, <b>not-allowed</b>, <b>on-demand</b></dd>
</dl><dl> 
<dt><b>--hide-on-focus-loss [=no]</b></dt> 
<dd>Automatically hide the panel window when it loses focus. Using this option will force <b>--focus-policy</b> to <b>on-demand</b>. Note that on Wayland, depending on the compositor, this can result in the window never becoming visible.</dd>
</dl><dl> 
<dt><b>--grab-keyboard [=no]</b></dt> 
<dd>Grab the keyboard. This means global shortcuts defined in the OS will be passed to kitty instead. Useful if you want to create an OS modal window. How well this works depends on the OS/window manager/desktop environment. On Wayland it works only if the compositor implements the inhibit-keyboard-shortcuts protocol &lt;https://wayland.app/protocols/keyboard-shortcuts-inhibit-unstable-v1&gt;. On macOS Apple doesn't allow applications to grab the keyboard without special permissions, so it doesn't work.</dd>
</dl><dl> 
<dt><b>--exclusive-zone &lt;EXCLUSIVE_ZONE&gt;</b></dt> 
<dd>On a Wayland compositor that supports the wlr layer shell protocol, request a given exclusive zone for the panel. Please refer to the wlr layer shell documentation for more details on the meaning of exclusive and its value. If <b>--edge</b> is set to anything other than <b>center</b> or <b>none</b>, this flag will not have any effect unless the flag <b>--override-exclusive-zone</b> is also set. If <b>--edge</b> is set to <b>background</b>, this option has no effect. Ignored on X11 and macOS. Default: <b>-1</b></dd>
</dl><dl> 
<dt><b>--override-exclusive-zone [=no]</b></dt> 
<dd>On a Wayland compositor that supports the wlr layer shell protocol, override the default exclusive zone. This has effect only if <b>--edge</b> is set to <b>top</b>, <b>left</b>, <b>bottom</b> or <b>right</b>. Ignored on X11 and macOS. Default: <b>no</b></dd>
</dl><dl> 
<dt><b>--single-instance [=no], -1 [=no]</b></dt> 
<dd>If specified only a single instance of the panel will run. New invocations will instead create a new top-level window in the existing panel instance. Default: <b>no</b></dd>
</dl><dl> 
<dt><b>--instance-group &lt;INSTANCE_GROUP&gt;</b></dt> 
<dd>default= Used in combination with the <b>--single-instance</b> option. All panel invocations with the same <b>--instance-group</b> will result in new panels being created in the first panel instance within that group.</dd>
</dl><dl> 
<dt><b>--wait-for-single-instance-window-close [=no]</b></dt> 
<dd>Normally, when using <b>kitty --single-instance</b>, kitty will open a new window in an existing instance and quit immediately. With this option, it will not quit till the newly opened window is closed. Note that if no previous instance is found, then kitty will wait anyway, regardless of this option.</dd>
</dl><dl> 
<dt><b>--listen-on &lt;LISTEN_ON&gt;</b></dt> 
<dd>Listen on the specified socket address for control messages. For example, <b>kitty --listen-on</b><b>=unix:/tmp/mykitty</b> or <b>kitty --listen-on</b><b>=tcp:localhost:12345</b>. On Linux systems, you can also use abstract UNIX sockets, not associated with a file, like this: <b>kitty --listen-on</b><b>=unix:@mykitty</b>. Environment variables are expanded and relative paths are resolved with respect to the temporary directory. To control kitty, you can send commands to it with kitten @ using the <b>kitten @ --to</b> option to specify this address. Note that if you run kitten @ within a kitty window, there is no need to specify the <b>kitten @ --to</b> option as it will automatically read from the environment. Note that this will be ignored unless <b>allow_remote_control</b> is set to either: <b>yes</b>, <b>socket</b> or <b>socket-only</b>. This can also be specified in <b>kitty.conf</b>.</dd>
</dl><dl> 
<dt><b>--toggle-visibility [=no]</b></dt> 
<dd>When set and using <b>--single-instance</b> will toggle the visibility of the existing panel rather than creating a new one. Default: <b>no</b></dd>
</dl><dl> 
<dt><b>--move-to-active-monitor [=no]</b></dt> 
<dd>When set and using <b>--toggle-visibility</b> to show an existing panel, the panel is moved to the active monitor (typically the monitor with the mouse on it). This works only if the underlying OS supports it. It is currently supported on macOS only. Default: <b>false</b></dd>
</dl><dl> 
<dt><b>--start-as-hidden [=no]</b></dt> 
<dd>Start in hidden mode, useful with <b>--toggle-visibility</b>. Default: <b>no</b></dd>
</dl><dl> 
<dt><b>--detach [=no]</b></dt> 
<dd>Detach from the controlling terminal, if any, running in an independent child process, the parent process exits immediately. Default: <b>no</b></dd>
</dl><dl> 
<dt><b>--detached-log &lt;DETACHED_LOG&gt;</b></dt> 
<dd>default= Path to a log file to store STDOUT/STDERR when using <b>--detach</b></dd>
</dl><dl> 
<dt><b>--debug-rendering [=no]</b></dt> 
<dd>For internal debugging use.</dd>
</dl><dl> 
<dt><b>--debug-input [=no]</b></dt> 
<dd>For internal debugging use.</dd>
</dl><h2>How the screenshots were generated</h2>
<p>The system statistics in the background were created using:</p> 
<pre>kitten panel --edge=background -o background_opacity=0.2 -o background=black btop
</pre>
<p>This creates a kitty background window and inside it runs the btop &lt;https://github.com/aristocratos/btop&gt; program to display the statistics.</p>
<p>The floating quick access window was created by running:</p> 
<pre>kitten quick-access-terminal kitten run-shell \
   zsh -c 'printf &quot;\e]66;s=4;Quick access kitty in Hyprland\a\n\n\n\nAlso uses kitty to draw desktop background\n&quot;'
</pre>
<p>This starts the quick access window and inside it runs <b>kitten run-shell</b>, which in turn first runs <b>zsh</b> to print out the message and then starts the users login shell.</p>
<p>The Linux dock panel was:</p> 
<pre>wm bar
</pre>
<p>This is a custom program I wrote for my personal use. It uses kitty's kitten infrastructure to implement the bar in a few hundred lines of code &lt;https://github.com/kovidgoyal/wm/blob/master/bar/main.go&gt;. This was designed for my personal use only, but, there are public projects implementing general purpose panels using kitty.</p> <h2>Compatibility with various platforms</h2>
<p>See the HTML documentation for the compatibility matrix.</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
