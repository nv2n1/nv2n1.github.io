---
title: "axge(4)"
name: "axge"
section: "4"
letter: "a"
url: "/docs/linux/man/4-axge/"
description: "axge – ASIX Electronics AX88178A/AX88179 USB Gigabit Ethernet driver"
---

<p><code>axge</code> – ASIX Electronics AX88178A/AX88179 USB Gigabit Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device xhci device ehci device uhci device ohci device usb device miibus device uether device axge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_axge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>axge</code> driver provides support for USB Gigabit Ethernet adapters based on the ASIX Electronics AX88179 USB 3.0 and AX88178A USB 2.0 chipsets.</p>
<p>The AX88179 and AX88178A contain a 10/100/1000 Ethernet MAC with a GMII interface for interfacing with the Gigabit Ethernet PHY.</p>
<p>These devices will operate with both USB 1.x and USB 2.0 controllers, and the AX88179 will operate with USB 3.0 controllers. Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>The <code>axge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseT</code></dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation (AX88178 only). The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd>
</dl>
<p>The <code>axge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), rgephy(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>axge</code> device driver first appeared in FreeBSD 10.1.</p> <h2>AUTHORS</h2>
<p>The <code>axge</code> driver was written by Kevin Lo &lt;<a href="mailto:kevlo@FreeBSD.org">kevlo@FreeBSD.org</a>&gt; and Li-Wen Hsu &lt;<a href="mailto:lwhsu@FreeBSD.org">lwhsu@FreeBSD.org</a>&gt;. This manual page was adapted by Mark Johnston &lt;<a href="mailto:markj@FreeBSD.org">markj@FreeBSD.org</a>&gt; from the axe(4) manual page.</p>
