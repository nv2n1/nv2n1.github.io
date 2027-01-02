---
title: "mouse-dpi-tool(1)"
name: "mouse-dpi-tool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mouse-dpi-tool/"
description: "mouse-dpi-tool – mouse resolution estimation tool"
---

<p>mouse-dpi-tool – mouse resolution estimation tool</p> <h2>SYNOPSIS</h2>
<pre><code>mouse-dpi-tool &lt;evdev device&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mouse-dpi-tool</b> reads relative events (mouse movement events) and calculates the distance covered and maximum frequency of the incoming events. Combined with a measurement of the actual distance physically covered, this allows the mouse's resolution to be estimated.</p>
<p>Some mouse devices provide dynamic frequencies, it is recommended to measure multiple times to obtain the highest value.</p> <h2>OPTIONS</h2>
<p><b>mouse-dpi-tool</b> accepts no options.</p>
