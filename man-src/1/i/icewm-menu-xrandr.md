---
title: "icewm-menu-xrandr(1)"
name: "icewm-menu-xrandr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icewm-menu-xrandr/"
description: "icewm-menu-xrandr"
---

<h3>NAME</h3>
<pre> icewm-menu-xrandr - IceWM menu provider for multi-monitor setup shortcuts
</pre> <h3>SYNOPSIS</h3>
<p><b>icewm-menu-xrandr</b></p> <h3>DESCRIPTION</h3>
<p><b>icewm-menu-xrandr</b> is a helper to manage multi-screen configurations in a semi-automated way. It is a regular icewm menu generator that detects the available xrandr screens (i.e. connected monitors) and creates menu entries that call the xrandr command to setup this configuration.</p>
<p>Optionally, the contents of the generated configurations can be accessed on-the-fly through a &quot;quick-switch&quot; style menu which pops up upon pressing Super-P key binding (or a manually configured key, see <b>icewm-keys</b>(5) for the configuration of <b>switchkey</b> directive).</p>
<p>The tool does not examine the exact monitor resolutions, refresh rates or screen orientation. For this matters it uses auto selected mode by default. However, it is possible to replace the custom option selection for each output using <i>xrandr</i> options in a custom configuration file (see <i>CONFIGURATION</i> below). Also tuning specific options like --brightness and --gamma is possible there.</p>
<p>The displayed name of the monitors is constructed using the output name and the monitor information from its EDID data. Either from its &quot;Display Name&quot; field or from the &quot;Unspecified ASCII text&quot; fields (concatenated).</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>--max</b></dt> 
<dd>Obsolete and ineffective option. Used to select the <i>xrandr</i> mode with the highest detected refresh rate. However, the maximum rate might cause problems, therefore the explicit configuration in the <i>INI file</i> should be used now, see <i>CONFIGURATION</i>.</dd> 
<dt><b>--auto-number [ init value ]</b></dt> 
<dd>Adding a auto-incremented numbered prefix to each display name, optionally started at the specified value. This mostly useful for menu creation.</dd> 
<dt><b>--xrandr command</b></dt> 
<dd>Replacement for <i>xrandr</i> command that should deliver equivalent data and accept the same options as <i>xrandr</i>.</dd> 
<dt><b>--activate combo-name</b></dt> 
<dd>A shortcut to run the activation command of the specified combo, just like <i>IceWM</i> would run the commmand when selected from the menu or quick-switch dialog. The <i>combo-name</i> parameter needs to match the displayed name exactly.</dd>
</dl> <h3>CONFIGURATION</h3>
<p>Optionally, a local configuration can specify command line options to <i>xrandr</i> calls, and further commands to run after mode switching.</p>
<p>Refer to configuration examples (<i>xrandr_menu</i>) in <i>icewm</i> documentation or its contrib folder for the syntax and rules of that file. It can be placed into <i>$HOME</i><i>/.config/icewm</i> or into <i></i><i>$HOME</i><i>/.icewm</i> or wherever <i></i><i>$XDG_CONFIG_HOME</i><i>/.config/icewm</i> might resolve to.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1), <b><a href="/docs/linux/man/1-xrandr/">xrandr</a></b>(1).</p> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Eduard Bloch &lt;mailto:edi@gmx.de&gt;.</p> <h3>LICENSE</h3>
<p><b>icewm-menu-xrandr</b> is licensed under the Simplified BSD License. <b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution.</p>
