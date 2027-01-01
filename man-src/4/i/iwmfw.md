---
title: "iwmfw(4)"
name: "iwmfw"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iwmfw/"
description: "iwmfw – Firmware Module for Intel Wireless driver"
---

<p><code>iwmfw</code> – Firmware Module for Intel Wireless driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device iwmfw</p><p>This will include firmware images for all iwm(4) devices inside the kernel. If you want to pick only the firmware image for your network adapter choose one of the following:</p><p>device iwm3160fw device iwm3168fw device iwm7260fw device iwm7265fw device iwm8000Cfw device iwm8265fw device iwm9000fw device iwm9260fw</p><p>Alternatively, to load the driver as a module at boot time, place one of the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iwm3160fw_load="YES"
iwm3168fw_load="YES"
iwm7260fw_load="YES"
iwm7265fw_load="YES"
iwm7265Dfw_load="YES"
iwm8000Cfw_load="YES"
iwm8265fw_load="YES"
iwm9000fw_load="YES"
iwm9260fw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to firmware sets for the Intel Dual Band Wireless WiFi 3160, 3165, 3168, 7260, 7265, 8000, 8260, 8265, 9000 and 9260 series of IEEE 802.11n/11ac adapters. It may be statically linked into the kernel, or loaded as a module.</p> <h2>SEE ALSO</h2>
<p>iwm(4), firmware(9)</p>
