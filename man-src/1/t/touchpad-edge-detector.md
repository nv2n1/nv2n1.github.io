---
title: "touchpad-edge-detector(1)"
name: "touchpad-edge-detector"
section: "1"
letter: "t"
url: "/docs/linux/man/1-touchpad-edge-detector/"
description: "touchpad-edge-detector – print the axis ranges for a touchpad device"
---

<p>touchpad-edge-detector – print the axis ranges for a touchpad device</p> <h2>SYNOPSIS</h2>
<pre><code>touchpad-edge-detector [--help] WxH /dev/input/eventX</code></pre><h2>DESCRIPTION</h2>
<p>The <b>touchpad-edge-detector</b> tool reads touchpad events from the kernel and records the minimum and maximum coordinates based on user input. This is an interactive tool, the user must move a finger around the touchpad, attempting to trigger an event at all edges of the touchpad.</p>
<p>To terminate the event collection and print a summary, press Ctrl+C. It is recommended that the tool is run several times to guarantee a reliable result.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>WxH</i></dt> 
<dd>The width and height of the touchpad in mm. For a touchpad 100mm wide and 75mm high, the argument is thus <i>100x75</i>. This is a required argument.</dd> 
<dt><i>/dev/input/eventX</i></dt> 
<dd>The event node of the touchpad to read events from. A list of possible event nodes can be obtained with either one of the following commands: <b>libinput</b> <b>record</b>, <b>evemu-record</b>, or <b>evtest</b>. Alternatively the event node for a device is listed in the <b>Handlers=</b> line <i>/proc/bus/input/devices</i>. This is a required argument.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a short help description</dd>
</dl> <h2>NOTES</h2>
<p>On completion, this tool prints a summary of the collected events and a suggested udev rule. Due to rounding errors it is rare to get an exact match for the touchpad's dimensions, but any discrepancy of more than 5mm should be corrected with the suggested udev rule.</p>
<p>The udev rule should be simplified and submitted as a pull request to the system repository at <i>https://github.com/systemd/systemd</i>. For further guidance, see the file <i>/usr/lib/udev/hwdb.d/60-evdev.hwdb</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-udev/">udev</a>(7)</p>
