---
title: "jalv.qt6(1)"
name: "jalv-qt6"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jalv-qt6/"
description: "jalv.qt6 – run an LV2 plugin with a Qt6 interface"
---

<p><code>jalv.qt6</code> – run an LV2 plugin with a Qt6 interface</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>jalv.qt6</code></td> <td><var>plugin_uri</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>jalv.qt6</code> is a simple LV2 host that runs a single plugin. This version has a Qt6 interface that shows either generic controls or a custom plugin GUI.</p>
<p><code>jalv.qt6</code> has one positional argument, which can be a plugin URI, preset URI, or the path to a bundle or data file that describes one.</p>
<p>This version is mainly for testing and has no options or plugin selector. For a more complete graphical version, see jalv.gtk3(1).</p> <h2>SEE ALSO</h2>
<p>jalv(1), jalv.gtk3(1), <a href="/docs/linux/man/1-lv2ls/">lv2ls</a>(1)</p> <h2>AUTHORS</h2>
<p>jalv was written by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt; with contributions by others. Most of the Qt interface was added by Amadeus Folego and Timo Westkämper.</p>
