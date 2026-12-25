---
title: "tripplitesu(8)"
name: "tripplitesu"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tripplitesu/"
description: "tripplitesu – Driver for Tripp-Lite SmartOnline (SU) UPS equipment"
---

<p>tripplitesu – Driver for Tripp-Lite SmartOnline (SU) UPS equipment</p> <h2>SYNOPSIS</h2>
<p>tripplitesu -h</p><p>tripplitesu -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the tripplitesu driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver supports the Tripp Lite SmartOnline family (via the serial port).</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5):</p>
<p><b>lowbatt</b>=<i>num</i></p>
<p>Set the low battery warning threshold in percent at which shutdown is initiated by <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8). By default, the UPS may not report low battery until there are only a few seconds left. Common values are around 25—30.</p> <h2>AUTHOR</h2>
<p>Allan N. Hessenflow &lt;allanh@kallisti.com&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Other drivers for Tripp-Lite hardware:</h3>
<p><b><a href="/docs/linux/man/8-tripplite/">tripplite</a></b>(8), <b><a href="/docs/linux/man/8-tripplite_usb/">tripplite_usb</a></b>(8), <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
