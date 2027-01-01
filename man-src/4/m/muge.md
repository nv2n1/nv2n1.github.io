---
title: "muge(4)"
name: "muge"
section: "4"
letter: "m"
url: "/docs/linux/man/4-muge/"
description: "muge – Microchip LAN78xx USB Gigabit Ethernet driver"
---

<p><code>muge</code> – Microchip LAN78xx USB Gigabit Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_muge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>muge</code> device driver provides support for USB Gigabit Ethernet adapters based on Microchip's LAN78xx and LAN7515 chipsets.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>muge</code> driver supports:</p>

<ul> <li>Microchip LAN7800 USB 3.1 Gigabit Ethernet controller with PHY</li> <li>Microchip LAN7850 USB 2.0 Gigabit Ethernet controller with PHY</li> <li>Microchip LAN7515 USB 2 hub and Gigabit Ethernet controller with PHY</li>
</ul> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), usb(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>muge</code> device driver first appeared in FreeBSD 12.0.</p>
