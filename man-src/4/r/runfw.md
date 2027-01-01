---
title: "runfw(4)"
name: "runfw"
section: "4"
letter: "r"
url: "/docs/linux/man/4-runfw/"
description: "runfw – Firmware Module for Ralink driver"
---

<p><code>runfw</code> – Firmware Module for Ralink driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device runfw</p><p>This will include two firmware images, RT2870 and RT3071, inside the kernel. run(4) will load the appropriate image into the chip.</p><p>Alternatively, to load the firmware images as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>runfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides firmware sets for the Ralink RT2700U, RT2800U, RT3000U and RT3900E chip based USB WiFi adapters. Please read Ralink's license, src/sys/contrib/dev/run/LICENSE.</p> <h2>SEE ALSO</h2>
<p>run(4), firmware(9)</p>
