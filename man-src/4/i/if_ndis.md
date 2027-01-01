---
title: "if_ndis(4)"
name: "if_ndis"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ndis/"
description: "ndis – NDIS miniport driver wrapper"
---

<p><code>ndis</code> – NDIS miniport driver wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>options NDISAPI
device ndis
device wlan</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ndis</code> driver is a wrapper designed to allow binary Windows® NDIS miniport network drivers to be used with FreeBSD. The <code>ndis</code> driver is provided in source code form and must be combined with the Windows® driver supplied with your network adapter. The <code>ndis</code> driver uses the <code>ndisapi</code> kernel subsystem to relocate and link the Windows® binary so that it can be used in conjunction with native code. The <code>ndisapi</code> subsystem provides an interface between the NDIS API and the FreeBSD networking infrastructure. The Windows® driver is essentially fooled into thinking it is running on Windows®. Note that this means the <code>ndis</code> driver is only useful on x86 machines.</p>
<p>To build a functional driver, the user must have a copy of the driver distribution media for his or her card. From this distribution, the user must extract two files: the .SYS file containing the driver binary code, and its companion .INF file, which contains the definitions for driver-specific registry keys and other installation data such as device identifiers. These two files can be converted into a kernel module file using the ndisgen(8) utility. This file contains a binary image of the driver plus registry key data. When the <code>ndis</code> driver loads, it will create sysctl(3) nodes for each registry key extracted from the .INF file.</p>
<p>The <code>ndis</code> driver is designed to support mainly Ethernet and wireless network devices with PCI, PCMCIA and USB bus attachments. (Cardbus devices are also supported as a subset of PCI.) It can support many different media types and speeds. One limitation however, is that there is no consistent way to learn if an Ethernet device is operating in full or half duplex mode. The NDIS API allows for a generic means for determining link state and speed, but not the duplex setting. There may be driver-specific registry keys to control the media setting which can be configured via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) command.</p> <h2>DEPRECATION NOTICE</h2>
<p>The PC Card attachment of this driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ndis%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), ndis_events(8), ndiscvt(8), ndisgen(8), <a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a>(8)</p>
<p><cite>NDIS 5.1 specification, <a href="http://www.microsoft.com">http://www.microsoft.com</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>ndis</code> device driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>ndis</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@windriver.com">wpaul@windriver.com</a>&gt;.</p>
