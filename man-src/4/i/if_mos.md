---
title: "if_mos(4)"
name: "if_mos"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_mos/"
description: "mos – Moschip MCS7730/MCS7830/MCS7832 USB Ethernet driver"
---

<p><code>mos</code> – Moschip MCS7730/MCS7830/MCS7832 USB Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device ehci device usb device miibus device uether device mos</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_mos_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mos</code> driver provides support for USB Ethernet adapters based on the Moschip MCS7730/MCS7830/MCS7832 chipset.</p>
<p>The adapters that contain the Moschip MCS7730/MCS7830/MCS7832 chipset will operate at 100Base-TX and full-duplex.</p>
<p>The Moschip contains a 10/100 Ethernet MAC with MII interface and is designed to work with both Ethernet and HomePNA transceivers. Although designed to interface with 100Mbps peripherals, this only works with USB 2.0. The existing USB 1.0 standard specifies a maximum transfer speed of 12Mbps. USB 1.0 Users should therefore not expect to actually achieve 100Mbps speeds with these devices.</p>
<p>The Moschip supports a 64-bit multicast hash table, single perfect filter entry for the station address and promiscuous mode. Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>mos</code> driver include:</p>

<ul> <li>Sitecom LN030</li>
</ul> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>ADMtek AN986 data sheet, http://www.moschip.com/data/products/MCS7830/Data%20Sheet_7830.pdf.</cite></p> <h2>HISTORY</h2>
<p>The <code>mos</code> device driver first appeared in FreeBSD 8.2.</p> <h2>AUTHORS</h2>
<p>The <code>mos</code> driver was written by Rick van der Zwet info@rickvanderzwet.nl.</p>
