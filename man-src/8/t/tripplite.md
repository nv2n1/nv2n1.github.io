---
title: "tripplite(8)"
name: "tripplite"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tripplite/"
description: "tripplite – Driver for Tripp-Lite SmartPro UPS equipment"
---

<p>tripplite – Driver for Tripp-Lite SmartPro UPS equipment</p> <h2>SYNOPSIS</h2>
<p>tripplite -h</p><p>tripplite -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the tripplite driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>This driver should work on the SmartPro line, including the SMART700 and SMART700SER. It only supports SmartPro models that communicate using the serial port.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in the <b>ups.conf</b>(5):</p>
<p><b>offdelay</b>=<i>num</i></p>
<p>Time to wait before the UPS is turned off after the kill power command is sent. The default value is 64 (in seconds).</p>
<p><b>rebootdelay</b>=<i>num</i></p>
<p>Set the timer before the UPS is cycled after the reboot command is sent. The default value is 64 (in seconds).</p>
<p><b>startdelay</b>=<i>num</i></p>
<p>Set the time that the UPS waits before it turns itself back on after a reboot command. The default value is 60 (in seconds).</p> <h2>KNOWN ISSUES AND BUGS</h2>
<p>Battery charge information may not be correct for all UPSes. It is tuned to be correct for a SMART700SER. Other models may not provide correct information. Information from the manufacturer would be helpful.</p> <h2>AUTHORS</h2>
<p>•Rickard E. (Rik) Faith</p>

<p>•Nicholas Kain</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Other drivers for Tripp-Lite hardware:</h3>
<p><b><a href="/docs/linux/man/8-tripplitesu/">tripplitesu</a></b>(8), <b><a href="/docs/linux/man/8-tripplite_usb/">tripplite_usb</a></b>(8), <b><a href="/docs/linux/man/8-usbhid-ups/">usbhid-ups</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
