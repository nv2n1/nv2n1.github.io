---
title: "mako(1)"
name: "mako"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mako/"
description: "mako – notification daemon for Wayland"
---

<p>mako – notification daemon for Wayland</p> <h2>SYNOPSIS</h2>
<pre><code>mako [options...]</code></pre><h2>DESCRIPTION</h2>
<p>mako is a graphical notification daemon for Wayland compositors which support the layer-shell protocol. Notifications received over D-Bus are displayed until dismissed with a click or via <b>makoctl</b>(1).</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-c, --config</b></p>
<p>Custom path to the config file.</p>
<p>Additionally, global configuration options can be specified. Passing <b>--key=value</b> is equivalent to a <b>key=value</b> line in the configuration file. See <b>mako</b>(5) for a list of options.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open-source contributors. For more information about mako development, see https://github.com/emersion/mako.</p> <h2>SEE ALSO</h2>
<p><b>mako</b>(5) <b>makoctl</b>(1)</p>
