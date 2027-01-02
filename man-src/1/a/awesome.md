---
title: "awesome(1)"
name: "awesome"
section: "1"
letter: "a"
url: "/docs/linux/man/1-awesome/"
description: "awesome – awesome window manager"
---

<p>awesome – awesome window manager</p> <h2>SYNOPSIS</h2>
<pre><code>awesome [-v | --version] [-h | --help] [-c | --config FILE] [-k | --check] [--search DIRECTORY] [-a | --no-argb] [-r | *--replace]</code></pre><h2>DESCRIPTION</h2>
<p><b>awesome</b> is a window manager for X. It manages windows in different layouts, like floating or tiled. Any layout can be applied dynamically, optimizing the environment for the application in use and the task currently being performed.</p>
<p>In a tiled layout, windows are managed in a master and stacking area. The master area contains the windows which currently need the most attention, whereas the stacking area contains all other windows. In a floating layout windows can be resized and moved freely. Dialog windows are always managed as floating, regardless of the layout currently applied. The spiral and dwindle layouts are special cases of the tiled layout where the stacking area is arranged in a spiral for the former or as a rectangular fractal for the later.</p>
<p>Windows are grouped by tags in awesome. Each window can be tagged with one or more tags. Selecting certain tags displays all windows with these tags.</p>
<p><b>awesome</b> can contain small wiboxes which can display anything you want: all available tags, the current layout, the title of the visible windows, text, etc.</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b></p>
<p>Print version information to standard output, then exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help information, then exit.</p>
<p><b>-c</b>, <b>--config</b> <i>FILE</i></p>
<p>Use an alternate configuration file instead of <i>$XDG_CONFIG_HOME/awesome/rc.lua</i>.</p>
<p><b>-k</b>, <b>--check</b></p>
<p>Check configuration file syntax.</p>
<p><b>--search</b></p>
<p>Add a directory to the library search path.</p>
<p><b>-a</b>, <b>--no-argb</b></p>
<p>Don’t use ARGB visuals.</p>
<p><b>-r</b>, <b>--replace</b></p>
<p>Replace an existing window manager.</p> <h2>DEFAULT MOUSE BINDINGS</h2> <h3>Navigation</h3>
<p><b>Button1</b> on tag name</p>
<p>View tag.</p>
<p><b>Button4</b>, <b>Button5</b> on tag name</p>
<p>Switch to previous or next tag.</p>
<p><b>Button4</b>, <b>Button5</b> on root window</p>
<p>Switch to previous or next tag.</p>
<p><b>Button1</b>, <b>Button3</b>, <b>Button4</b>, <b>Button5</b> on layout symbol</p>
<p>Switch to previous or next layout.</p> <h3>Layout modification</h3>
<p><b>Mod4 + Button1</b> on tag name</p>
<p>Tag current client with this tag only.</p>
<p><b>Mod4 + Button3</b> on tag name</p>
<p>Toggle this tag for client.</p>
<p><b>Button3</b> on tag name</p>
<p>Add this tag to current view.</p>
<p><b>Mod4 + Button1</b> on client window</p>
<p>Move window.</p>
<p><b>Mod4 + Button3</b> on client window</p>
<p>Resize window.</p> <h2>DEFAULT KEY BINDINGS</h2> <h3>Help</h3>
<p><b>Mod4 + s</b></p>
<p>Show currently assigned key bindings.</p> <h3>Window manager control</h3>
<p><b>Mod4 + Control + r</b></p>
<p>Restart <b>awesome</b>.</p>
<p><b>Mod4 + Shift + q</b></p>
<p>Quit <b>awesome</b>.</p>
<p><b>Mod4 + r</b></p>
<p>Run prompt.</p>
<p><b>Mod4 + x</b></p>
<p>Run Lua code prompt.</p>
<p><b>Mod4 + Return</b></p>
<p>Spawn terminal emulator.</p>
<p><b>Mod4 + w</b></p>
<p>Open main menu.</p> <h3>Clients</h3>
<p><b>Mod4 + m</b></p>
<p>Maximize client.</p>
<p><b>Mod4 + n</b></p>
<p>Minimize client.</p>
<p><b>Mod4 + Control + n</b></p>
<p>Restore client.</p>
<p><b>Mod4 + f</b></p>
<p>Set client fullscreen.</p>
<p><b>Mod4 + Shift + c</b></p>
<p>Kill focused client.</p>
<p><b>Mod4 + t</b></p>
<p>Set client on-top.</p> <h3>Navigation</h3>
<p><b>Mod4 + j</b></p>
<p>Focus next client.</p>
<p><b>Mod4 + k</b></p>
<p>Focus previous client.</p>
<p><b>Mod4 + u</b></p>
<p>Focus first urgent client.</p>
<p><b>Mod4 + Left</b></p>
<p>View previous tag.</p>
<p><b>Mod4 + Right</b></p>
<p>View next tag.</p>
<p><b>Mod4 + 1-9</b></p>
<p>Switch to tag 1-9.</p>
<p><b>Mod4 + Control + j</b></p>
<p>Focus next screen.</p>
<p><b>Mod4 + Control + k</b></p>
<p>Focus previous screen.</p>
<p><b>Mod4 + Escape</b></p>
<p>Focus previously selected tag set.</p> <h3>Layout modification</h3>
<p><b>Mod4 + Shift + j</b></p>
<p>Switch client with next client.</p>
<p><b>Mod4 + Shift + k</b></p>
<p>Switch client with previous client.</p>
<p><b>Mod4 + o</b></p>
<p>Send client to next screen.</p>
<p><b>Mod4 + h</b></p>
<p>Decrease master width factor by 5%.</p>
<p><b>Mod4 + l</b></p>
<p>Increase master width factor by 5%.</p>
<p><b>Mod4 + Shift + h</b></p>
<p>Increase number of master windows by 1.</p>
<p><b>Mod4 + Shift + l</b></p>
<p>Decrease number of master windows by 1.</p>
<p><b>Mod4 + Control + h</b></p>
<p>Increase number of columns for non-master windows by 1.</p>
<p><b>Mod4 + Control + l</b></p>
<p>Decrease number of columns for non-master windows by 1.</p>
<p><b>Mod4 + space</b></p>
<p>Switch to next layout.</p>
<p><b>Mod4 + Shift + space</b></p>
<p>Switch to previous layout.</p>
<p><b>Mod4 + Control + space</b></p>
<p>Toggle client floating status.</p>
<p><b>Mod4 + Control + Return</b></p>
<p>Swap focused client with master.</p>
<p><b>Mod4 + Control + 1-9</b></p>
<p>Toggle tag view.</p>
<p><b>Mod4 + Shift + 1-9</b></p>
<p>Tag client with tag.</p>
<p><b>Mod4 + Shift + Control + 1-9</b></p>
<p>Toggle tag on client.</p> <h2>CUSTOMIZATION</h2>
<p><b>awesome</b> is customized by creating a custom <i>$XDG_CONFIG_HOME/awesome/rc.lua</i> file.</p> <h2>SIGNALS</h2>
<p><b>awesome</b> can be restarted by sending it a SIGHUP.</p> <h2>SEE ALSO</h2>
<p><b>awesomerc</b>(5) <b>awesome-client</b>(1)</p> <h2>BUGS</h2>
<p>Of course there’s no bug in <b>awesome</b>. But there may be unexpected behaviors.</p> <h2>AUTHORS</h2>
<p>Julien Danjou <i></i> &lt;julien@danjou.info&gt; and others.</p> <h2>WWW</h2>
<p><i></i> &lt;https://awesomewm.org&gt;</p>
