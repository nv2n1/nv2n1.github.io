---
title: "sway(1)"
name: "sway"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sway/"
description: "sway – An i3-compatible Wayland compositor"
---

<p>sway – An i3-compatible Wayland compositor</p> <h2>SYNOPSIS</h2>
<pre><code>sway [options...] [command]</code></pre><h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-c, --config</b> &lt;config&gt;</p>
<p>Specifies a config file.</p>
<p><b>-C, --validate</b></p>
<p>Check the validity of the config file, then exit.</p>
<p><b>-d, --debug</b></p>
<p>Enables full logging, including debug information.</p>
<p><b>-v, --version</b></p>
<p>Show the version number and quit.</p>
<p><b>-V, --verbose</b></p>
<p>Enables more verbose logging.</p>
<p><b>--get-socketpath</b></p>
<p>Gets the IPC socket path and prints it, then exits.</p> <h2>DESCRIPTION</h2>
<p>sway was created to fill the need of an i3-like window manager for Wayland. The upstream i3 developers have no intention of porting i3 to Wayland, and projects proposed by others ended up as vaporware. Many thanks to the i3 folks for providing such a great piece of software, so good that your users would rather write an entirely new window manager from scratch that behaved <i>exactly</i> like i3 rather than switch to something else.</p>
<p>You can run sway directly from a tty, or via a Wayland-compatible login manager.</p> <h2>CONFIGURATION</h2>
<p>sway searches for a config file in the following locations, in this order:</p>

<dl> 
<dt>1.</dt> 
<dd>~/.sway/config</dd> 
<dt>2.</dt> 
<dd>$XDG_CONFIG_HOME/sway/config (suggested location)</dd> 
<dt>3.</dt> 
<dd>~/.i3/config</dd> 
<dt>4.</dt> 
<dd>$XDG_CONFIG_HOME/i3/config</dd> 
<dt>5.</dt> 
<dd>/etc/sway/config</dd> 
<dt>6.</dt> 
<dd>/etc/i3/config</dd>
</dl>
<p>If unset, $XDG_CONFIG_HOME defaults to <b>~/.config</b>.</p>
<p>An error is raised when no config file is found. The recommended default configuration is usually installed to <b>/etc/sway/config</b>; you are encouraged to copy this to <b>~/.config/sway/config</b> and edit it from there.</p>
<p>For information on the config file format, see <b>sway</b>(5).</p> <h2>IPC COMMANDS</h2>
<p>Though <b>swaymsg</b>(1) is generally preferred, you may run <b>sway</b> <i>command</i> to send <i>command</i> to the running instance of sway. You can also issue commands with <b><a href="/docs/linux/man/1-i3-msg/">i3-msg</a></b>(1) or even with <b><a href="/docs/linux/man/1-i3/">i3</a></b>(1).</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables have an effect on sway:</p>
<p><i>SWAYSOCK</i></p>
<p>Specifies the path to the sway IPC socket.</p>
<p><i>XKB_DEFAULT_RULES</i>, <i>XKB_DEFAULT_MODEL</i>, <i>XKB_DEFAULT_LAYOUT</i>, <i>XKB_DEFAULT_VARIANT</i>, <i>XKB_DEFAULT_OPTIONS</i></p>
<p>Configures the xkb keyboard settings. See <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a></b>(7). The preferred way to configure the keyboard is via the configuration file, see <b>sway-input</b>(5).</p>
<p>The following environment variables are set by sway:</p>
<p><i>DISPLAY</i></p>
<p>If compiled with Xwayland support and Xwayland is not disabled by the config, this will be set to the name of the X display used for Xwayland.</p>
<p><i>I3SOCK</i></p>
<p>For compatibility with i3, specifies the path to the sway IPC socket.</p>
<p><i>SWAYSOCK</i></p>
<p>Specifies the path to the sway IPC socket.</p>
<p><i>WAYLAND_DISPLAY</i></p>
<p>Specifies the name of the Wayland display that sway is running on.</p>
<p><i>XCURSOR_SIZE</i></p>
<p>Specifies the configured cursor size.</p>
<p><i>XCURSOR_THEME</i></p>
<p>Specifies the configured cursor theme.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open source contributors. For more information about sway development, see &lt;https://github.com/swaywm/sway&gt;.</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(5) <b>swaymsg</b>(1) <b>sway-input</b>(5) <b>sway-output</b>(5) <b>sway-bar</b>(5) <b>sway-ipc</b>(7)</p>
