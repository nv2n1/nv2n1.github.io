---
title: "iwifw(4)"
name: "iwifw"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iwifw/"
description: "iwifw – Firmware Module for Intel PRO/Wireless 2200BG/2225BG/2915ABG driver"
---

<p><code>iwifw</code> – Firmware Module for Intel PRO/Wireless 2200BG/2225BG/2915ABG driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device iwifw</p><p>This will include three firmware images inside the kernel. If you want to pick only the firmware image for the mode you want to operate your network adapter in choose one of the following:</p><p>device iwibssfw device iwiibssfw device iwimonitorfw</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iwi_bss_load="YES"
iwi_ibss_load="YES"
iwi_monitor_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to firmware sets for the Intel PRO/Wireless 2200BG/2225BG/2915ABG series of IEEE 802.11 adapters. It may be statically linked into the kernel, or loaded as a module.</p>
<p>For the loaded firmware to be enabled for use the license at /usr/share/doc/legal/intel_iwi.LICENSE must be agreed to by adding the following line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p>

<p><code>legal.intel_iwi.license_ack=1</code></p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/intel_iwi.LICENSE</dt> 
<dd><code>iwifw</code> firmware license</dd>
</dl> <h2>SEE ALSO</h2>
<p>iwi(4), firmware(9)</p>
