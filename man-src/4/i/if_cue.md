---
title: "if_cue(4)"
name: "if_cue"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_cue/"
description: "cue – CATC USB-EL1210A USB Ethernet driver"
---

<p><code>cue</code> – CATC USB-EL1210A USB Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device cue</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cue_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cue</code> driver provides support for USB Ethernet adapters based on the Computer Access Technology Corporation's USB-EL1210A chipset.</p>
<p>The USB-EL1210A supports a 512-bit multicast hash filter, single perfect filter entry for the station address and promiscuous mode. Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>The CATC chipset supports only 10Mbps half-duplex mode, hence there are no ifmedia(4) modes to select.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>cue</code> driver supports CATC USB-EL1210A based USB Ethernet adapters including:</p>

<ul> <li>Belkin F5U011/F5U111</li> <li>CATC Netmate</li> <li>CATC Netmate II</li> <li>SmartBridges SmartLink</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>cue%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd> 
<dt>cue%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>cue</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>cue</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ee.columbia.edu">wpaul@ee.columbia.edu</a>&gt;.</p>
