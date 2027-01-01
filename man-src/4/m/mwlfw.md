---
title: "mwlfw(4)"
name: "mwlfw"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mwlfw/"
description: "mwlfw – Firmware Module for Marvell 88W8363 Wireless driver"
---

<p><code>mwlfw</code> – Firmware Module for Marvell 88W8363 Wireless driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device mwlfw</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mwlfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to firmware sets for the Marvell 88W8363 IEEE 802.11n wireless adapters. It may be statically linked into the kernel, or loaded as a module.</p> <h2>SEE ALSO</h2>
<p>mwl(4), firmware(9)</p>
