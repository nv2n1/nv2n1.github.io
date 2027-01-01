---
title: "i3-config-wizard(1)"
name: "i3-config-wizard"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-config-wizard/"
description: "i3-config-wizard – creates a keysym based config based on your layout"
---

<p>i3-config-wizard – creates a keysym based config based on your layout</p> <h2>SYNOPSIS</h2>
<pre><code>i3-config-wizard [-s socket] [-m modifier] [-v] [-h]</code></pre><h2>OPTIONS</h2>
<p><b>-s, --socket</b> <i>socket</i></p>
<p>Overwrites the path to the i3 IPC socket.</p>
<p><b>-m, --modifier</b> <i>modifier</i></p>
<p>Generates the configuration file headlessly. Accepts win or alt.</p>
<p><b>-v, --version</b></p>
<p>Display version number and exit.</p>
<p><b>-h, --help</b></p>
<p>Display a short help message and exit.</p> <h2>FILES</h2> <h3>/etc/i3/config.keycodes</h3>
<p>This file contains the default configuration with keycodes. All the bindcode lines will be transformed to bindsym and the user-specified modifier will be used.</p> <h2>DESCRIPTION</h2>
<p>i3-config-wizard is started by i3 in its default config, unless ~/.i3/config exists. i3-config-wizard creates a keysym based i3 config file (based on /etc/i3/config.keycodes) in ~/.i3/config.</p>
<p>The advantage of using keysyms is that the config file is easy to read, understand and modify. However, if we shipped with a keysym based default config file, the key positions would not be consistent across different keyboard layouts (take for example the homerow for movement). Therefore, we ship with a keycode based default config and let the wizard transform it according to your current keyboard layout.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
