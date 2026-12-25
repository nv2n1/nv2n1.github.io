---
title: "bcmxcp(8)"
name: "bcmxcp"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bcmxcp/"
description: "bcmxcp – Driver for UPSes supporting the serial BCM/XCP protocol"
---

<p>bcmxcp – Driver for UPSes supporting the serial BCM/XCP protocol</p> <h2>SYNOPSIS</h2>
<p>bcmxcp -h</p><p>bcmxcp -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the bcmxcp driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should recognize all serial BCM/XCP-compatible UPSes. It has been developed and tested on Powerware PW5115 and PW9120 hardware.</p>
<p>If your UPS has a USB connection, you may also consult the <b><a href="/docs/linux/man/8-bcmxcp_usb/">bcmxcp_usb</a></b>(8) driver documentation.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5).</p>
<p><b>shutdown_delay=</b><i>delay</i></p>
<p>The number of seconds that the UPS should wait between receiving the shutdown command (upsdrvctl shutdown) and actually shutting off.</p>
<p><b>baud_rate=</b><i>rate</i></p>
<p>Communication speed for the UPS. If this is set to 9600, it tries to connect to the UPS at 9600bps. If it fails to communicate, it will go into baud-hunting. It starts at 1200 and goes up to 19200. If it succeeds, it tell you the speed it connected with. If not included in the config, it defaults to baud-hunting.</p> <h2>DEFAULT VALUES FOR THE EXTRA ARGUMENTS</h2>
<p>•<b>shutdown_delay =</b> <i>120</i></p>

<p>•<b>baud_rate =</b> <i>none</i></p> <h2>INSTANT COMMANDS</h2>
<p>This driver supports the following Instant Commands:</p>
<p><b>shutdown.return</b></p>
<p>Turn off the load and return when power is back.</p>
<p><b>shutdown.stayoff</b></p>
<p>Turn off the load and remain off.</p>
<p><b>test.battery.start</b></p>
<p>Start a battery test.</p>
<p><b>outlet.n.shutdown.return</b></p>
<p>Turn off the load on outlet <i>n</i> and return when power is back. (<i>n</i> is the outlet number reported by the upsc command)</p> <h2>TODO LIST</h2>
<p>Report UPS statistics information</p>
<p>BCM/XCP supports reporting of UPS statistics data.</p>
<p>Change settings</p>
<p>Access the config register to change settings.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Tore Ørpetveit &lt;tore@orpetveit.net&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>The USB BCM/XCP driver:</h3>
<p><b><a href="/docs/linux/man/8-bcmxcp_usb/">bcmxcp_usb</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
