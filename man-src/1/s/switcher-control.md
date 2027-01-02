---
title: "switcher-control(1)"
name: "switcher-control"
section: "1"
letter: "s"
url: "/docs/linux/man/1-switcher-control/"
description: "switcher-control – graphical OpenSwitcher video switcher frontend"
---

<p>switcher-control – graphical OpenSwitcher video switcher frontend</p> <h2>SYNOPSIS</h2>
<pre><code>switcher-control [OPTIONS] [ip]</code></pre><h2>DESCRIPTION</h2>
<p>Switcher Control is a GTK application for controlling Blackmagic Design video switchers.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show the help message and quit</p>
<p><b>--persist</b></p>
<p>Save the ip address for subsequent runs</p>
<p><b>--debug</b></p>
<p>Output extra debugging info</p>
<p><b>--dump [DUMP ...]</b></p>
<p>Dump raw data for specific protocol packets</p>
<p><b>--view {switcher,media,audio,camera}</b></p>
<p>Start the application with a specific view open</p>
<p><b>ip</b></p>
<p>The ip address of the switcher to connect to, can also be a proxy uri</p> <h2>AUTHOR</h2>
<p>Written by Martijn Braam</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2022 Martijn Braam and the OpenSwitcher contributors GPL version 3 only. &lt;https://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
