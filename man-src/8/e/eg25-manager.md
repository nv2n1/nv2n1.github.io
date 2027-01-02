---
title: "eg25-manager(8)"
name: "eg25-manager"
section: "8"
letter: "e"
url: "/docs/linux/man/8-eg25-manager/"
description: "eg25-manager – a daemon for managing the Quectel EG25 modem found on the Pine64 PinePhone."
---

<p>eg25-manager – a daemon for managing the Quectel EG25 modem found on the Pine64 PinePhone.</p> <h2>SYNOPSIS</h2>
<pre><code>eg25-manager [-v] [-c config_file]</code></pre><h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>Show the version number and quit.</p><p><b>-c</b></p><p>User configuration file, defaults to the device configuration file in /etc/eg25-manager.</p> <h2>FILES</h2>
<p>Configurations are loaded from:</p> <ul> <li><b>/etc/eg25-manager/&lt;compatible&gt;.toml</b>: User-provided overrides (optional)</li> <li><b>/usr/share/eg25-manager/&lt;compatible&gt;.toml</b>: Default configuration (required)</li>
</ul> <p>eg25-manager will search these folders for files named after the value of the compatible device-tree property (with the .toml file extension) and use the first matching file in each directory. If no matching default configuration is found, eg25-manager will exit with an error message.</p>
<p>Values from the user-provided overrides will take priority over values stored in the default configuration. Only changed values must be stored as user overrides, so eg25-manager can fall back to the default configuration as often as possible.</p>
<p>The file names eg25-manager will check can be listed using:</p> <pre>xargs -0 printf '%s.toml\n' &lt; /proc/device-tree/compatible</pre> <h2>SEE ALSO</h2>
<p><b>eg25-manager</b>(5) <b><a href="/docs/linux/man/8-modemmanager/">ModemManager</a></b>(8) <b>ofono</b>(8)</p>
