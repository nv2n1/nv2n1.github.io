---
title: "otusfw(4)"
name: "otusfw"
section: "4"
letter: "o"
url: "/docs/linux/man/4-otusfw/"
description: "otusfw – Firmware Module for AR9170 driver"
---

<p><code>otusfw</code> – Firmware Module for AR9170 driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device otusfw</p><p>This will include the firmware image, AR9170, inside the kernel. otus(4) will load the image into the chip.</p><p>Alternatively, to load the firmware images as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>otusfw_init_load="YES"
otusfw_main_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the firmware for the Atheros AR9170 based USB WiFi adapters.</p> <h2>SEE ALSO</h2>
<p>otus(4), firmware(9)</p>
