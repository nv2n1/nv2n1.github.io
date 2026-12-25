---
title: "liebert-esp2(8)"
name: "liebert-esp2"
section: "8"
letter: "l"
url: "/docs/linux/man/8-liebert-esp2/"
description: "liebert-esp2 – Driver for Liebert UPS, using the ESP-II serial protocol"
---

<p>liebert-esp2 – Driver for Liebert UPS, using the ESP-II serial protocol</p> <h2>SYNOPSIS</h2>
<p>liebert-esp2 -h</p><p>liebert-esp2 -a UPS_NAME [OPTIONS]</p><p>Note</p><p>This man page only documents the hardware-specific features of the liebert-esp2 driver. For information about the core driver, see <a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a>(8).</p><h2>SPECIAL CABLING NOTE</h2>
<p>Be aware that an RS-232 cable with ONLY the RX, TX and ground pin must be used when interfacing with GXT2 series UPS units (and possibly others), since the handshaking lines are used for purposes other than RS-232 flow control.</p>
<p>Use of a standard RS-232 cable with full handshaking may result in undesired operation and/or shutdown. It is therefore advisable to confirm the proper cable/wiring with the diagram provided in the manual with your UPS.</p> <h2>SUPPORTED HARDWARE</h2>
<p>Tested to work on the following units:</p>

<p>•Liebert GXT2-6000RT208</p>
<p>This is an experimental driver. You have been warned.</p>
<p>This driver currently does not support modification of configuration parameters, such as the low battery warning time and automatic restart policy.</p> <h2>EXTRA ARGUMENTS</h2>
<p>This driver supports the following optional settings in <b>ups.conf</b>(5):</p>
<p><b>baudrate=</b><i>num</i></p>
<p>Set the speed of the serial connection — 1200, 2400 (default), 4800, 9600 or 19200.</p> <h2>AUTHORS</h2>
<p>•Richard Gregory &lt;R.Gregory at liverpool.ac.uk&gt;</p>

<p>•Arjen de Korte &lt;adkorte-guest at alioth.debian.org&gt;</p>

<p>•Nash Kaminski &lt;nashkaminski at kaminski.io&gt;</p> <h2>SEE ALSO</h2> <h3>The core driver:</h3>
<p><b><a href="/docs/linux/man/8-nutupsdrv/">nutupsdrv</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
