---
title: "rtwnfw(4)"
name: "rtwnfw"
section: "4"
letter: "r"
url: "/docs/linux/man/4-rtwnfw/"
description: "rtwnfw – Firmware Module for Realtek Wireless driver"
---

<p><code>rtwnfw</code> – Firmware Module for Realtek Wireless driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device rtwnfw</p><p>This will include all firmware images inside the kernel. If you want to pick only the firmware image for your network adapter choose one of the following:</p><p>device rtwn-rtl8188eefw device rtwn-rtl8188eufw device rtwn-rtl8192cfwE_B device rtwn-rtl8192cfwE device rtwn-rtl8192cfwT device rtwn-rtl8192cfwU device rtwn-rtl8192eufw device rtwn-rtl8812aufw device rtwn-rtl8821aufw</p><p>Alternatively, to load all firmware images as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>rtwn-rtl8188eefw_load="YES"
rtwn-rtl8188eufw_load="YES"
rtwn-rtl8192cfwE_B_load="YES"
rtwn-rtl8192cfwE_load="YES"
rtwn-rtl8192cfwT_load="YES"
rtwn-rtl8192cfwU_load="YES"
rtwn-rtl8192eufw_load="YES"
rtwn-rtl8812aufw_load="YES"
rtwn-rtl8821aufw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>rtwn-rtl8192cfwE and rtl8192cfwE_B modules provide access to firmware sets for the Realtek RTL8188CE chip based PCIe adapters. rtwn-rtl8188ee module provides access to firmware sets for the Realtek RTL8188EE chip based PCIe adapters. Other modules provide access to firmware sets for the Realtek RTL8188CUS, RTL8188CE-VAU, RTL8188EUS, RTL8188RU, RTL8192CU, RTL8192EU, RTL8812AU and RTL8821AU chip based USB WiFi adapters. They may be statically linked into the kernel, or loaded as a modules.</p>
<p>For the loaded firmware to be enabled for use the license at /usr/share/doc/legal/realtek.LICENSE must be agreed to by adding the following line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p>

<p><code>legal.realtek.license_ack=1</code></p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/realtek.LICENSE</dt> 
<dd><code>rtwnfw</code> firmware license</dd>
</dl> <h2>SEE ALSO</h2>
<p>rtwn(4), firmware(9)</p>
