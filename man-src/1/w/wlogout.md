---
title: "wlogout(1)"
name: "wlogout"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wlogout/"
description: "wlogout – A Wayland logout menu"
---

<p>wlogout – A Wayland logout menu</p> <h2>SYNOPSIS</h2>
<pre><code>wlogout [options...]</code></pre><h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and stop</p>
<p><b>-l, --layout</b> &lt;layout&gt;</p>
<p>Specify a custom layout file</p>
<p><b>-v, --version</b></p>
<p>Show version number and stop</p>
<p><b>-C, -css</b> &lt;css&gt;</p>
<p>Specify a custom css file</p>
<p><b>-b, --buttons-per-row</b> &lt;num&gt;</p>
<p>Set the number of buttons per row</p>
<p><b>-c, --column-spacing</b> &lt;space&gt;</p>
<p>Set space between buttons columns</p>
<p><b>-r, --row-spacing</b> &lt;space&gt;</p>
<p>Set space between buttons rows</p>
<p><b>-m, --margin</b> &lt;padding&gt;</p>
<p>Set margin on all sides</p>
<p><b>-L, --margin-left</b> &lt;padding&gt;</p>
<p>Set margin for left of buttons</p>
<p><b>-R, --margin-right</b> &lt;padding&gt;</p>
<p>Set margin for right of buttons</p>
<p><b>-T, --margin-right</b> &lt;padding&gt;</p>
<p>Set margin for top of buttons</p>
<p><b>-B, --margin-right</b> &lt;padding&gt;</p>
<p>Set margin for bottom of buttons</p>
<p><b>-p, --protocol</b> &lt;protocol&gt;</p>
<p>Takes either layer-shell or xdg. The layer-shell allows transparency effects; however, only a few compositors correctly support it. The xdg protocol will work on almost all compositors, but does not allow for transparency.</p>
<p><b>-s, --show-binds</b></p>
<p>Will show the keybinds of a button by inserting the key needed to activate the button next to its label.</p>
<p><b>-P, --primary-monitor</b> &lt;num&gt;</p>
<p>Select the monitor to display buttons on; Monitors are numbered from 0 up.</p>
<p><b>-n, --no-span</b></p>
<p>Stops wlogout from spanning across multiple monitors, can be combined with `--primary-monitor` to only appear on one monitor.</p> <h2>DESCRIPTION</h2>
<p>wlogout was created to replace oblogout with a native logout script for Wayland. It also seeks to be a faster alternative that does not rely on deprecated technology such as python 2; while maintaining a small code footprint.</p>
<p>You can run wlogout from any Wayland environment and it should just work.</p> <h2>CONFIGURATION</h2>
<p>Wlogout searches for a layout and style.css file in the following locations, in this order:</p>

<dl> 
<dt>1.</dt> 
<dd>$XDG_CONFIG_HOME/wlogout/</dd> 
<dt>2.</dt> 
<dd>/etc/wlogout/</dd> 
<dt>3.</dt> 
<dd>/usr/local/etc/wlogout</dd>
</dl>
<p>If unset, $XDG_CONFIG_HOME defaults to <b>~/.config/</b>.</p>
<p>An error is raised when no layout file is found; However, the style.css file is optional. If you would like to customise either it is recommended that you copy the defaults from <b>/etc/wlogout/</b> into <b>~/.config</b> and make any changes there.</p> <h2>AUTHORS</h2>
<p>Maintained by Haden Collins &lt;collinshaden@gmail.com&gt; for more information about wlogout, see &lt;https://github.com/ArtsyMacaw/wlogout&gt;.</p> <h2>SEE ALSO</h2>
<p><b>wlogout</b>(5)</p>
