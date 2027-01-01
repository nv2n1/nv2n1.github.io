---
title: "ipwfw(4)"
name: "ipwfw"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ipwfw/"
description: "ipwfw – Firmware Module for Intel PRO/Wireless 2100 driver"
---

<p><code>ipwfw</code> – Firmware Module for Intel PRO/Wireless 2100 driver</p> <h2>SYNOPSIS</h2>
<p>To compile this module into the kernel, place the following line in your kernel configuration file:</p><p>device ipwfw</p><p>This will include three firmware images inside the kernel. If you want to pick only the firmware image for the mode you want to operate your network adapter in choose one of the following:</p><p>device ipwbssfw device ipwibssfw device ipwmonitorfw</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ipw_bss_load="YES"
ipw_ibss_load="YES"
ipw_monitor_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to firmware sets for the Intel PRO/Wireless 2100 series of IEEE 802.11 adapters. It may be statically linked into the kernel, or loaded as a module.</p>
<p>For the loaded firmware to be enabled for use the license at /usr/share/doc/legal/intel_ipw.LICENSE must be agreed to by adding the following line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p>

<p><code>legal.intel_ipw.license_ack=1</code></p> <h2>FILES</h2>
<dl> 
<dt>/usr/share/doc/legal/intel_ipw.LICENSE</dt> 
<dd><code>ipwfw</code> firmware license</dd>
</dl> <h2>SEE ALSO</h2>
<p>ipw(4), firmware(9)</p>
