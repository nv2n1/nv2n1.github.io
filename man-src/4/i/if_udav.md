---
title: "if_udav(4)"
name: "if_udav"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_udav/"
description: "udav – Davicom DM9601 USB Ethernet driver"
---

<p><code>udav</code> – Davicom DM9601 USB Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device miibus device uether device udav</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_udav_load="YES"</code></pre><h2>HARDWARE</h2>
<p>The <code>udav</code> driver supports the following adapters:</p>

<ul> <li>Corega FEther USB-TXC</li> <li>ShanTou ST268 USB NIC</li>
</ul> <h2>DESCRIPTION</h2>
<p>The <code>udav</code> driver provides support for USB Ethernet adapters based on the Davicom DM9601 chipset.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), usb(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>Davicom DM9601 data sheet, <a href="http://ptm2.cc.utu.fi/ftp/network/cards/DM9601/From_NET/DM9601-DS-P01-930914.pdf">http://ptm2.cc.utu.fi/ftp/network/cards/DM9601/From_NET/DM9601-DS-P01-930914.pdf</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>udav</code> device driver first appeared in NetBSD 2.0.</p> <h2>AUTHORS</h2>
<p>The <code>udav</code> driver was written by Shingo WATANABE &lt;<a href="mailto:nabe@nabechan.org">nabe@nabechan.org</a>&gt;.</p>
