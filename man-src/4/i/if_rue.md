---
title: "if_rue(4)"
name: "if_rue"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_rue/"
description: "rue – RealTek RTL8150 USB to Fast Ethernet controller driver"
---

<p><code>rue</code> – RealTek RTL8150 USB to Fast Ethernet controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device rue</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_rue_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rue</code> driver provides support for USB Ethernet adapters based on the RealTek RTL8150 USB to Fast Ethernet controller chip.</p>
<p>The RTL8150 contains an integrated Fast Ethernet MAC, which supports both 10 and 100Mbps speeds in either full or half duplex. Although designed to interface with 100Mbps peripheral, the existing USB standard specifies a maximum transfer speed of 12Mbps. Users should therefore not expect to actually achieve 100Mbps speeds with this device.</p>
<p>The <code>rue</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable auto selection of the media type and options. The user can manually override the auto selected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd>
</dl>
<p>The <code>rue</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>rue</code> driver supports RealTek RTL8150 based USB Ethernet adapters including:</p>

<ul> <li>Buffalo (Melco Inc.) LUA-KTX</li> <li>Green House GH-USB100B</li> <li>LinkSys USB100M</li> <li>Billionton 10/100 FastEthernet USBKR2</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>rue%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd> 
<dt>rue%d: rx list init failed</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring.</dd> 
<dt>rue%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>RealTek RTL8150 data sheet, <a href="http://pdf.seekdatasheet.com/2008714/200807142333305235.pdf">http://pdf.seekdatasheet.com/2008714/200807142333305235.pdf</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>rue</code> device driver first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>The <code>rue</code> driver was written by Shunsuke Akiyama &lt;<a href="mailto:akiyama@FreeBSD.org">akiyama@FreeBSD.org</a>&gt;.</p>
