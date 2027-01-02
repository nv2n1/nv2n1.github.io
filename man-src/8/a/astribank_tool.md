---
title: "astribank_tool(8)"
name: "astribank_tool"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astribank_tool/"
description: "astribank_tool – Xorcom Astribank (xpp) control tool"
---

<p>astribank_tool – Xorcom Astribank (xpp) control tool</p> <h2>SYNOPSIS</h2>
<p>astribank_tool [ options ] [ operation... ] -D device-path</p><p>astribank_tool [-h]</p><h2>DESCRIPTION</h2>
<p><b>astribank_tool</b> is a tool to control the USB-level functionality of an Astribank. The tool operates on a single Astribank at a time (given as parameter to the -D command line option).</p>
 <h2>OPTIONS</h2>
<p><b>-D</b> <i>device-path</i></p>
<p>Required. The device to read from/write to. This is <i>bus_num</i>/<i>device_num</i>, where <i>bus_num</i> and <i>device_num</i> are the first two numbers in the output of <a href="/docs/linux/man/8-lsusb/">lsusb</a>(8) or <a href="/docs/linux/man/8-dahdi_hardware/">dahdi_hardware</a>(8). On older versions of this tool you needed a complete path to the device, which would be /dev/bus/usb/<i>bus_num</i>/<i>device_num</i>, or /proc/bus/usb/<i>bus_num</i>/<i>device_num</i>.</p>
<p><b>-p <i>num</i></b></p>
<p>Set the TwinStar port number. Either 0 or 1.</p><p>(TODO: explain).</p> <p><b>-r <i>type</i></b></p>
<p>Reset the Astribank and renumerate its USB connection to power on product ID.</p><p>Tyep can be: <b>half</b> or <b>full</b>.</p>
<p>(TODO: explain those).</p> <p><b>-w 0|1</b></p>
<p>Enable (1) or disable (0) the TwinStar watchdog. When enabled, the Astribank will jump to the second port if this system is &quot;not working&quot; and the system on the second port is available.</p>
<p><b>-Q</b></p>
<p>Query astribank properties via MPP protocol.</p>
<p><b>-n</b></p>
<p>Renumerate the Astribank product number (e.g: from 1161 to 1162).</p>
<p><b>-v</b></p>
<p>Increase verbosity. May be used multiple times.</p>
<p><b>-d <i>mask</i></b></p>
<p>Set debug mask to <i>mask</i>. Default is 0, 0xFF is &quot;everything&quot;.</p>
<p><b>-h</b></p>
<p>Displays usage message.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fxload/">fxload</a>(8), <a href="/docs/linux/man/8-lsusb/">lsusb</a>(8), astribank_hexload(8)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; . Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
