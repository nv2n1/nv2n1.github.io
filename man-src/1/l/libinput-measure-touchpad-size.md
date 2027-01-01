---
title: "libinput-measure-touchpad-size(1)"
name: "libinput-measure-touchpad-size"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-measure-touchpad-size/"
description: "libinput-measure-touchpad-size – measure the size of a touchpad"
---

<p>libinput-measure-touchpad-size – measure the size of a touchpad</p> <h2>SYNOPSIS</h2>
<pre><code>libinput measure touchpad-size [--help] WxH [/dev/input/event0]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput measure touchpad-size</b> tool measures the size of a touchpad. This is an interactive tool. When executed, the tool will prompt the user to interact with the touchpad. The tool records the axis ranges and calculates the size and resolution based on those. On termination, the tool prints a hwdb entry that can be added to the <b>60-evdev.hwdb</b> file provided by system.</p>
<p>For details see the online documentation here: <i>https://wayland.freedesktop.org/libinput/doc/latest/absolute-coordinate-ranges.html</i></p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p>
<p>This tool usually needs to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<p>This tool must be provided the physical dimensions of the device in mm. For example, if your touchpad is 100mm wide and 55mm high, run this tool as <b>libinput measure touchpad-size 100x55</b></p>
<p>If a device node is given, this tool opens that device node. Otherwise, this tool searches for the first node that looks like a touchpad and uses that node.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
