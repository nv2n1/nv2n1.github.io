---
title: "if_kue(4)"
name: "if_kue"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_kue/"
description: "kue – Kawasaki LSI KL5KUSB101B USB Ethernet driver"
---

<p><code>kue</code> – Kawasaki LSI KL5KUSB101B USB Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device kue</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_kue_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>kue</code> driver provides support for USB Ethernet adapters based on the Kawasaki LSI KL5KLUSB101B chipset.</p>
<p>The KL5KLUSB101B supports a 128-entry multicast filter, single perfect filter entry for the station address and promiscuous mode. Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>The Kawasaki chipset supports only 10Mbps half-duplex mode, hence there are no ifmedia(4) modes to select.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>kue</code> driver supports Kawasaki LSI KL5KLUSB101B based USB Ethernet adapters including:</p>

<ul> <li>3Com 3c19250</li> <li>3Com 3c460 HomeConnect Ethernet USB Adapter</li> <li>ADS Technologies USB-10BT</li> <li>AOX USB101</li> <li>ATen UC10T</li> <li>Abocom URE 450</li> <li>Corega USB-T</li> <li>D-Link DSB-650C</li> <li>Entrega NET-USB-E45, NET-HUB-3U1E</li> <li>I/O Data USB ETT</li> <li>Kawasaki DU-H3E</li> <li>LinkSys USB10T</li> <li>Netgear EA101</li> <li>Peracom USB Ethernet Adapter</li> <li>Psion Gold Port USB Ethernet adapter</li> <li>SMC 2102USB, 2104USB</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>kue%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd> 
<dt>kue%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>kue</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>kue</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ee.columbia.edu">wpaul@ee.columbia.edu</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>kue</code> driver does not accumulate Ethernet collisions statistics because the Kawasaki firmware does not appear to maintain any internal statistics.</p>
