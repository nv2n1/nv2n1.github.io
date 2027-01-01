---
title: "if_an(4)"
name: "if_an"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_an/"
description: "an – Aironet Communications 4500/4800 wireless network adapter driver"
---

<p><code>an</code> – Aironet Communications 4500/4800 wireless network adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device an device wlan</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_an_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>DESCRIPTION</h2>
<p>The <code>an</code> driver provides support for Aironet Communications 4500 and 4800 wireless network adapters and variants, including the following:</p>

<ul> <li>Aironet Communications 4500 and 4800 series</li> <li>Cisco Aironet 340 and 350 series</li> <li>Xircom Wireless Ethernet Adapter</li>
</ul>
<p>Support for these devices include the ISA, PCI and PCMCIA varieties. The Aironet 4500 series adapters operate at 1 and 2Mbps while the Aironet 4800 series and Cisco adapters can operate at 1, 2, 5.5 and 11Mbps. The ISA, PCI and PCMCIA devices are all based on the same core PCMCIA modules and all have the same programming interface, however unlike the Lucent WaveLAN/IEEE cards, the ISA and PCI cards appear to the host as normal ISA and PCI devices and do not require any PCCARD support.</p>
<p>The PCMCIA Aironet cards require PC Card support, including the kernel pccard(4) driver. ISA cards can either be configured to use ISA Plug and Play or to use a particular I/O address and IRQ by properly setting the DIP switches on the board. (The default switch setting is for Plug and Play.) The <code>an</code> driver has Plug and Play support and will work in either configuration, however when using a hard-wired I/O address and IRQ, the driver configuration and the NIC's switch settings must agree. PCI cards require no switch settings of any kind and will be automatically probed and attached.</p>
<p>All host/device interaction with the Aironet cards is via programmed I/O. The Aironet devices support 802.11 and 802.3 frames, power management, BSS (infrastructure) and IBSS (ad-hoc) operation modes. The <code>an</code> driver encapsulates all IP and ARP traffic as 802.11 frames, however it can receive either 802.11 or 802.3 frames. Transmit speed is selectable between 1Mbps, 2Mbps, 5.5Mbps, 11Mbps or &quot;auto&quot; (the NIC automatically chooses the best speed).</p>
<p>By default, the <code>an</code> driver configures the Aironet card for infrastructure operation.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>an%d: init failed</dt> 
<dd>The Aironet card failed to become ready after an initialization command was issued.</dd> 
<dt>an%d: failed to allocate %d bytes on NIC</dt> 
<dd>The driver was unable to allocate memory for transmit frames in the NIC's on-board RAM.</dd> 
<dt>an%d: device timeout</dt> 
<dd>The Aironet card failed to generate an interrupt to acknowledge a transmit command.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), wlan(4), ancontrol(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>an</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>an</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ee.columbia.edu">wpaul@ee.columbia.edu</a>&gt;.</p>
