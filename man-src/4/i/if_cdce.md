---
title: "if_cdce(4)"
name: "if_cdce"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_cdce/"
description: "cdce – USB Communication Device Class Ethernet (CDC ECM/NCM) driver"
---

<p><code>cdce</code> – USB Communication Device Class Ethernet (CDC ECM/NCM) driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device cdce</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cdce_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cdce</code> driver provides support for USB Host-to-Host (aka USB-to-USB) and USB-to-Ethernet bridges based on the USB Communication Device Class Ethernet Control Model (CDC ECM) and Network Control Model (CDC NCM) specifications. It also provides device-side CDC ECM support.</p>
<p>The USB bridge appears as a regular network interface on both sides, transporting Ethernet frames.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p>
<p>USB 1.x bridges support speeds of up to 12Mbps, and USB 2.0 speeds of up to 480Mbps.</p>
<p>Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>The <code>cdce</code> driver does not support different media types or options.</p> <h2>HARDWARE</h2>
<p>The following devices are supported by the <code>cdce</code> driver:</p>

<ul> <li>Prolific PL-2501 Host-to-Host Bridge Controller</li> <li>Sharp Zaurus PDA</li> <li>Terayon TJ-715 DOCSIS Cable Modem</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>cdce%d: no union descriptor</dt> 
<dd>The driver could not fetch an interface descriptor from the USB device. For a manually added USB vendor/product, the CDCE_NO_UNION flag can be tried to work around the missing descriptor.</dd> 
<dt>cdce%d: no data interface</dt> 
 
<dt>cdce%d: could not read endpoint descriptor</dt> 
 
<dt>cdce%d: unexpected endpoint</dt> 
 
<dt>cdce%d: could not find data bulk in/out</dt> 
<dd>For a manually added USB vendor/product, these errors indicate that the bridge is not compatible with the driver.</dd> 
<dt>cdce%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd> 
<dt>cdce%d: no memory for rx list -- packet dropped!</dt> 
<dd>Memory allocation through MGETHDR or MCLGET failed, the system is running low on mbufs.</dd> 
<dt>cdce%d: abort/close rx/tx pipe failed</dt> 
 
<dt>cdce%d: rx/tx list init failed</dt> 
 
<dt>cdce%d: open rx/tx pipe failed</dt> 
 
<dt>cdce%d: usb error on rx/tx</dt> 

</dl> <h2>SEE ALSO</h2>
<p>arp(4), cdceem(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipheth(4), netintro(4), urndis(4), usb(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>Universal Serial Bus Class Definitions for Communication Devices, <a href="http://www.usb.org/developers/devclass_docs/usbcdc11.pdf">http://www.usb.org/developers/devclass_docs/usbcdc11.pdf</a>.</cite></p>
<p><cite>Data sheet Prolific PL-2501 Host-to-Host Bridge/Network Controller, <a href="http://tech.prolific.com.tw/visitor/fcabdl.asp?fid=20679530">http://tech.prolific.com.tw/visitor/fcabdl.asp?fid=20679530</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>cdce</code> device driver first appeared in OpenBSD 3.6, NetBSD 3.0 and FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>cdce</code> driver was written by Craig Boston &lt;<a href="mailto:craig@tobuj.gank.org">craig@tobuj.gank.org</a>&gt; based on the aue(4) driver written by Bill Paul &lt;<a href="mailto:wpaul@windriver.com">wpaul@windriver.com</a>&gt; and ported to OpenBSD by Daniel Hartmeier &lt;<a href="mailto:dhartmei@openbsd.org">dhartmei@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>Many USB devices notoriously fail to report their class and interfaces correctly. Undetected products might work flawlessly when their vendor and product IDs are added to the driver manually.</p>
