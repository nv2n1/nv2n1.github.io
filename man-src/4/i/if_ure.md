---
title: "if_ure(4)"
name: "if_ure"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ure/"
description: "ure – RealTek RTL8152/RTL8153 USB to Ethernet controller driver"
---

<p><code>ure</code> – RealTek RTL8152/RTL8153 USB to Ethernet controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device ure</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ure_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ure</code> driver provides support for USB Ethernet adapters based on the RealTek RealTek RTL8152 and RTL8153 USB Ethernet controllers.</p>
<p>NICs based on the RTL8152 are capable of 10 and 100Mbps speeds. NICs based on the RTL8153 are capable of 10, 100 and 1000Mbps operation.</p>
<p>The <code>ure</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable auto selection of the media type and options. The user can manually override the auto selected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. The RealTek gigE chips support 1000Mbps in <code>full-duplex</code> mode only.</dd>
</dl>
<p>The <code>ure</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ure%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>ure</code> driver was written by Kevin Lo &lt;<a href="mailto:kevlo@FreeBSD.org">kevlo@FreeBSD.org</a>&gt;.</p>
