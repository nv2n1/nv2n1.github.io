---
title: "rsufw(4)"
name: "rsufw"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rsufw/"
description: "rsufw – Firmware Module for Realtek driver"
---

<p><code>rsufw</code> – Firmware Module for Realtek driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device rsufw</p><p>This will include the firmware image, RTL8712, inside the kernel. rsu(4) will load the image into the chip.</p><p>Alternatively, to load the firmware images as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>rsu-rtl8712fw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the firmware for the Realtek RTL8188SU and RTL8192SU chip based USB WiFi adapters. Please read Realtek's license, /usr/share/doc/legal/realtek.LICENSE.</p> <h2>SEE ALSO</h2>
<p>rsu(4), firmware(9)</p>
