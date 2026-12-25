---
title: "liebert-gxe(8)"
name: "liebert-gxe"
section: "8"
letter: "l"
url: "/docs/linux/man/8-liebert-gxe/"
description: "liebert-gxe – Driver for Liebert GXE series UPS, using the YDN23 serial protocol"
---

<p>liebert-gxe – Driver for Liebert GXE series UPS, using the YDN23 serial protocol</p> <h2>SYNOPSIS</h2>
<p>liebert-gxe -h</p><p>liebert-gxe -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the liebert-gxe driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SUPPORTED HARDWARE</h2>
<p>Tested to work on the following units:</p>

<p>•Liebert GXE 01k00TS1101C00</p>
<p><br/>
<b>Note</b>
<br/>
This UPS has an RS-232 port and a USB port. The USB port has an ACM interface which functions as a serial port for the host operating system. Both ports can be used managing the device.</p> <p>This is an experimental driver. You have been warned.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in <b>ups.conf</b>(5):</p>
<p><b>addr=</b><i>num</i></p>
<p>Set the address of the UPS — 01 (default) ~ 99.</p>
<p><b>retry=</b><i>num</i></p>
<p>Set the max times of read failures. (UPS sometimes ignores the incoming command and causes driver stales. The driver will ignore <b>retry</b> failures if occurred in a row. However, this does increase the latency if a real stale happened. Default to 3)</p> <h2>AUTHORS</h2>
<p>•Gong Zhile &lt;goodspeed at mailo.cat&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
