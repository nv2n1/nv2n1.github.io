---
title: "jalv.qt5(1)"
name: "jalv-qt5"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jalv-qt5/"
description: "jalv.qt5 – run an LV2 plugin with a Qt5 interface"
---

<p><code>jalv.qt5</code> – run an LV2 plugin with a Qt5 interface</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>jalv.qt5</code></td> <td><var>plugin_state</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>jalv.qt5</code> is a simple LV2 host that runs a single plugin. This version has a Qt5 interface that shows either generic controls or a custom plugin GUI.</p>
<p><code>jalv.qt5</code> has one positional argument, which can be a plugin URI, preset URI, or the path to a bundle or data file that describes one.</p>
<p>This version is mainly for testing and has no options or plugin selector. For a more complete graphical version, see jalv.gtk3(1).</p> <h2>SEE ALSO</h2>
<p>jalv(1), jalv.gtk3(1), <a href="/docs/linux/man/1-lv2ls/">lv2ls</a>(1)</p> <h2>AUTHORS</h2>
<p>jalv was written by David Robillard &lt;<a href="mailto:d@drobilla.net">d@drobilla.net</a>&gt; with contributions by others. Most of the Qt interface was added by Amadeus Folego and Timo Westkämper.</p>
