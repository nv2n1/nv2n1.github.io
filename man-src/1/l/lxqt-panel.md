---

title: "lxqt-panel(1)"
name: "lxqt-panel"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxqt-panel/"
description: "lxqt-panel – Desktop panel for LXQt: The Lightweight Qt Desktop Environment"
---

<p>lxqt-panel – Desktop panel for <b>LXQt</b>: The Lightweight Qt Desktop Environment</p> <h2>SYNOPSIS</h2>
<pre><code>lxqt-panel [OPTION]</code></pre><h2>OPTIONS</h2>
<p>-h, --help Displays help on commandline options. <br/> --help-all Displays help, including generic Qt options. <br/> -v, --version Displays version information. <br/> -c, --config, --configfile &lt;file&gt; Use specific configuration file.</p> <h2>DESCRIPTION</h2>
<p>This module adds one or more panel(s) with optional plugins to the desktop.</p> <h2>BEHAVIOR</h2>
<p>Under LXQt the panel module is started automatically and by default a horizontal bottom panel is created on the desktop, containing several plugins: fancymenu, desktopswitch, quicklaunch, taskbar, statusnotifier, tray, mount, volume, worldclock, showdesktop.</p>
<p>The panel can be run independently of <b>LXQt</b>, autostarted at logon.</p> <h2>CONFIGURATION</h2>
<p>Position, alignment, size, autohide, transparency (requires compositor), and other attributes are configurable by right click.</p>
<p>The panel is comprised of plugins which provide a visual widget. They can be added, moved or removed in the panel widget settings and by right click menu on the widget itself.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/lxqt/lxqt-panel/issues</p> <h2>SEE ALSO</h2>
<p><b>lxqt-session.1</b> General LXQt overview</p>
<p><b>lxqt-config-session.1</b> Session Settings</p>
<p><b>lxqt-config.1</b> LXQt Configuration Center</p>
