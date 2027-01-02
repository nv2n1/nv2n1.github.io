---
title: "swaybg(1)"
name: "swaybg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swaybg/"
description: "swaybg – Background for Wayland"
---

<p>swaybg – Background for Wayland</p> <h2>SYNOPSIS</h2>
<p>swaybg [options...]</p><p>Displays a background image on all outputs of your Wayland session.</p><p>Without an output specified, appearance options apply to all outputs. Per-output appearance options can be set by passing -o, --output followed by these options.</p><h2>OPTIONS</h2>
<p><b>-c, --color</b> &lt;[#]rrggbb&gt;</p>
<p>Set the background color.</p>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-i, --image</b> &lt;path&gt;</p>
<p>Set the background image.</p>
<p><b>-m, --mode</b> &lt;mode&gt;</p>
<p>Scaling mode for images: <i>stretch</i>, <i>fill</i>, <i>fit</i>, <i>center</i>, or <i>tile</i>. Default is <i>stretch</i>. Use the additional mode <i>solid_color</i> to display only the background color, even if a background image is specified.</p>
<p><b>-o, --output</b> &lt;name&gt;</p>
<p>Select an output to configure. Subsequent appearance options will only apply to this output. The special value <i>*</i> selects all outputs.</p>
<p><b>-v, --version</b></p>
<p>Show the version number and quit.</p> <h2>AUTHORS</h2>
<p>Maintained by Simon Ser &lt;contact@emersion.fr&gt;, who is assisted by other open source contributors. For more information about swaybg development, see &lt;https://github.com/swaywm/swaybg&gt;.</p>
