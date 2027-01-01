---
title: "libwacom-show-stylus(1)"
name: "libwacom-show-stylus"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libwacom-show-stylus/"
description: "libwacom-show-stylus – utility to show the tool id and serial number of a stylus"
---

<p>libwacom-show-stylus – utility to show the tool id and serial number of a stylus</p>
 <h2>SYNOPSIS</h2>
<pre><code>libwacom-show-stylus [path]</code></pre><h2>DESCRIPTION</h2>
<p>libwacom-show-stylus is an interactive debug utility to show the tool id and serial number of a pen currently in proximity.</p>
<p>This tool needs read access to the <i>/dev/input/event*</i> device node. Typically this means it should be run as root.</p>
<p>If no path is provided this tool searches for the first available tablet device and uses that. Otherwise the path must be an evdev device node, e.g.<i>/dev/input/event0</i>.</p>
