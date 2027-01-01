---
title: "if_le(4)"
name: "if_le"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_le/"
description: "le – AMD Am7900 LANCE and Am79C9xx ILACC/PCnet Ethernet interface driver"
---

<p><code>le</code> – AMD Am7900 LANCE and Am79C9xx ILACC/PCnet Ethernet interface driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device le</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_le_load="YES"</code></pre><p>For ISA non-PnP adapters, the port address as well as the IRQ and the DRQ numbers have to be specified in /boot/device.hints: hint.le.0.at="isa" hint.le.0.port="0x280" hint.le.0.irq="10" hint.le.0.drq="0"</p><h2>DESCRIPTION</h2>
<p>The <code>le</code> driver provides support for Ethernet adapters based on the AMD Am7990 and Am79C90 (CMOS, pin-compatible) Local Area Network Controller for Ethernet (LANCE) chips.</p>
<p>The <code>le</code> driver also supports Ethernet adapters based on the AMD Am79C900 Integrated Local Area Communications Controller (ILACC) as well as the Am79C9xx PCnet family of chips, which are single-chip implementations of a LANCE chip and a DMA engine. This includes a superset of the PCI bus Ethernet chips supported by the pcn(4) driver. The <code>le</code> driver treats all of these PCI bus Ethernet chips as an AMD Am79C970 PCnet-PCI and does not support the additional features like the MII bus and burst mode of AMD Am79C971 PCnet-FAST and greater chips. Thus the pcn(4) driver should be preferred for the latter.</p>
<p>Generally, the <code>le</code> driver aims at supporting as many different chips on as many different platforms as possible, partially at the cost of the best performance with some of these.</p>
<p>The <code>le</code> driver supports reception and transmission of extended frames for vlan(4). Selective reception of multicast Ethernet frames is provided by a 64-bit mask; multicast destination addresses are hashed to a bit entry using the Ethernet CRC function.</p> <h2>HARDWARE</h2> <h3>ISA</h3>
<p>The <code>le</code> driver supports ISA bus Ethernet adapters which are based on the following chips:</p>

<ul> <li>AMD Am7990 and Am79C90 LANCE</li> <li>AMD Am79C960 PCnet-ISA</li> <li>AMD Am79C961 PCnet-ISA+</li> <li>AMD Am79C961A PCnet-ISA II</li>
</ul>
<p>This includes support for the following Ethernet adapters:</p>
<p>ISA non-PnP:</p>

<ul> <li>BICC Isolan</li> <li>Novell NE2100</li>
</ul>
<p>ISA PnP:</p>

<ul> <li>AMD AM1500T/AM2100</li> <li>AMD PCnet-32</li> <li>AMD PCnet-ISA</li> <li>Allied Telesyn AT-1500</li> <li>Boca LANCard Combo</li> <li>Cabletron E2100 Series DNI</li> <li>Cabletron E2200 Single Chip</li> <li>Melco Inc. LGY-IV</li> <li>Novell NE2100</li> <li>Racal InterLan EtherBlaster</li>
</ul>
<p>The <code>le</code> driver does not support the selection of media types and options via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) with ISA bus Ethernet adapters.</p> <h3>PCI</h3>
<p>The PCI bus Ethernet chips supported by the <code>le</code> driver are:</p>

<ul> <li>AMD Am53C974/Am79C970/Am79C974 PCnet-PCI</li> <li>AMD Am79C970A PCnet-PCI II</li> <li>AMD Am79C971 PCnet-FAST</li> <li>AMD Am79C972 PCnet-FAST+</li> <li>AMD Am79C973/Am79C975 PCnet-FAST III</li> <li>AMD Am79C976 PCnet-PRO</li> <li>AMD Am79C978 PCnet-Home</li>
</ul>
<p>This includes support for the following Ethernet adapters:</p>

<ul> <li>AcerLAN NIC P20</li> <li>Allied Telesyn AT-2450 and AT-2700 series</li> <li>VMware emulated AMD Am79C970A PCnet-PCI II interface</li>
</ul>
<p>The <code>le</code> driver supports the selection of the following media types via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) with PCI bus Ethernet adapters:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Select UTP media.</dd> 
<dt><code>10base5/AUI</code></dt> 
<dd>Select AUI/BNC media.</dd>
</dl>
<p>The following media option is supported with these media types:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Select full duplex operation.</dd>
</dl>
<p>Note that unlike the pcn(4) driver, the <code>le</code> driver does not support selecting 100Mbps (Fast Ethernet) media types.</p> <h3>sparc64</h3>
<p>The <code>le</code> driver supports the on-board LANCE interfaces found in Sun Ultra 1 machines. The <code>le</code> driver allows the selection of the following media types via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) with these on-board interfaces:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Select UTP media.</dd> 
<dt><code>10base5/AUI</code></dt> 
<dd>Select AUI media.</dd>
</dl>
<p>When using autoselection, a default media type is selected for use by examining all ports for carrier. The first media type with which a carrier is detected will be selected. Additionally, if carrier is dropped on a port, the driver will switch between the possible ports until one with carrier is found.</p>
<p>The <code>le</code> driver also supports the following Sun SBus Ethernet add-on adapters:</p>

<ul> <li>SCSI HBA and Buffered Ethernet (SBE/S, P/N 501-1869)</li> <li>Fast SCSI and Buffered Ethernet (FSBE/S, P/N 501-2015 and 501-2981)</li>
</ul>
<p>The <code>le</code> driver does not support the selection of media types and options via <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) with SBus Ethernet add-on adapters.</p>
<p>For further information on configuring media types and options, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>le%d: overflow</dt> 
<dd>More packets came in from the Ethernet than there was space in the LANCE receive buffers. Packets were missed.</dd> 
<dt>le%d: receive buffer error</dt> 
<dd>The LANCE ran out of buffer space, packet dropped.</dd> 
<dt>le%d: lost carrier</dt> 
<dd>The Ethernet carrier disappeared during an attempt to transmit. The LANCE will finish transmitting the current packet, but will not automatically retry transmission if there is a collision.</dd> 
<dt>le%d: excessive collisions, tdr %d</dt> 
<dd>The Ethernet was extremely busy or jammed, outbound packets were dropped after 16 attempts to retransmit. <p>TDR is the abbreviation of &quot;Time Domain Reflectometry&quot;. The optionally reported TDR value is an internal counter of the interval between the start of a transmission and the occurrence of a collision. This value can be used to determine the distance from the Ethernet tap to the point on the Ethernet cable that is shorted or open (unterminated).</p> </dd> 
<dt>le%d: dropping chained buffer</dt> 
<dd>A packet did not fit into a single receive buffer and was dropped. Since the <code>le</code> driver allocates buffers large enough to receive maximum sized Ethernet packets, this means some other station on the LAN transmitted a packet larger than allowed by the Ethernet standard.</dd> 
<dt>le%d: transmit buffer error</dt> 
<dd>The LANCE ran out of buffer space before finishing the transmission of a packet. If this error occurs, the driver software has a bug.</dd> 
<dt>le%d: underflow</dt> 
<dd>The LANCE ran out of buffer space before finishing the transmission of a packet. If this error occurs, the driver software has a bug.</dd> 
<dt>le%d: controller failed to initialize</dt> 
<dd>Driver failed to start the LANCE. This is potentially a hardware failure.</dd> 
<dt>le%d: memory error</dt> 
<dd>RAM failed to respond within the timeout when the LANCE wanted to read or write it. This is potentially a hardware failure.</dd> 
<dt>le%d: receiver disabled</dt> 
<dd>The receiver of the LANCE was turned off due to an error.</dd> 
<dt>le%d: transmitter disabled</dt> 
<dd>The transmitter of the LANCE was turned off due to an error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), pcn(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>le</code> driver was ported from NetBSD and first appeared in FreeBSD 6.1. The NetBSD version in turn was derived from the <code>le</code> driver which first appeared in 4.4BSD.</p> <h2>AUTHORS</h2>
<p>The <code>le</code> driver was ported by Marius Strobl &lt;<a href="mailto:marius@FreeBSD.org">marius@FreeBSD.org</a>&gt;.</p>
