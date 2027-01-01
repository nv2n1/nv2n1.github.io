---
title: "iwnfw(4)"
name: "iwnfw"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iwnfw/"
description: "iwnfw – Firmware Module for Intel Wireless driver"
---

<p><code>iwnfw</code> – Firmware Module for Intel Wireless driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device iwnfw</p><p>This will include firmware images for all iwn(4) devices inside the kernel. If you want to pick only the firmware image for your network adapter choose one of the following:</p><p>device iwn1000fw device iwn100fw device iwn105fw device iwn135fw device iwn2000fw device iwn2030fw device iwn4965fw device iwn5000fw device iwn5150fw device iwn6000fw device iwn6000g2afw device iwn6000g2bfw device iwn6050fw</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iwn1000fw_load="YES"
iwn100fw_load="YES"
iwn105fw_load="YES"
iwn135fw_load="YES"
iwn2000fw_load="YES"
iwn2030fw_load="YES"
iwn4965fw_load="YES"
iwn5000fw_load="YES"
iwn5150fw_load="YES"
iwn6000fw_load="YES"
iwn6000g2afw_load="YES"
iwn6000g2bfw_load="YES"
iwn6050fw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to firmware sets for the Intel Wireless WiFi Link 100, 105, 135, 1000, 2000, 2030, 4965, 5000 and 6000 series of IEEE 802.11n adapters. It may be statically linked into the kernel, or loaded as a module.</p> <h2>SEE ALSO</h2>
<p>iwn(4), firmware(9)</p>
