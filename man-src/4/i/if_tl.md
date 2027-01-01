---
title: "if_tl(4)"
name: "if_tl"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_tl/"
description: "tl – Texas Instruments ThunderLAN Ethernet device driver"
---

<p><code>tl</code> – Texas Instruments ThunderLAN Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device tl</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_tl_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>tl</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>tl</code> driver provides support for PCI Ethernet adapters based on the Texas Instruments ThunderLAN Ethernet controller chip.</p>
<p>The ThunderLAN controller has a standard MII interface that supports up to 32 physical interface devices (PHYs). It also has a built-in 10baseT PHY hardwired at MII address 31, which may be used in some 10Mbps-only hardware configurations. In 100Mbps configurations, a National Semiconductor DP83840A or other MII-compliant PHY may be attached to the ThunderLAN's MII bus. If a DP83840A or equivalent is available, the ThunderLAN chip can operate at either 100Mbps or 10Mbps in either half-duplex or full-duplex modes. The ThunderLAN's built-in PHY and the DP83840A also support autonegotiation.</p>
<p>The <code>tl</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. Note that this option is only available on those PHYs that support autonegotiation. Also, the PHY will not advertise those modes that have been explicitly disabled using the following media options.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd> 
<dt>10base5/AUI</dt> 
<dd>Enable AUI/BNC interface (useful only with the built-in PHY).</dd>
</dl>
<p>The <code>tl</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd> 
<dt>hw-loopback</dt> 
<dd>Enable hardware loopback mode.</dd>
</dl>
<p>Note that the 100baseTX media type is only available if supported by the PHY. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>tl</code> driver supports Texas Instruments ThunderLAN based Ethernet and Fast Ethernet adapters including a large number of Compaq PCI Ethernet adapters. Also supported are:</p>

<ul> <li>Olicom OC-2135/2138 10/100 TX UTP adapter</li> <li>Olicom OC-2325/OC-2326 10/100 TX UTP adapter</li> <li>Racore 8148 10baseT/100baseTX/100baseFX adapter</li> <li>Racore 8165 10/100baseTX adapter</li>
</ul>
<p>The <code>tl</code> driver also supports the built-in Ethernet adapters of various Compaq Prosignia servers and Compaq Deskpro desktop machines including:</p>

<ul> <li>Compaq Netelligent 10</li> <li>Compaq Netelligent 10 T PCI UTP/Coax</li> <li>Compaq Netelligent 10/100</li> <li>Compaq Netelligent 10/100 Dual-Port</li> <li>Compaq Netelligent 10/100 Proliant</li> <li>Compaq Netelligent 10/100 TX Embedded UTP</li> <li>Compaq Netelligent 10/100 TX UTP</li> <li>Compaq NetFlex 3P</li> <li>Compaq NetFlex 3P Integrated</li> <li>Compaq NetFlex 3P w/BNC</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>tl%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>tl%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>tl%d: device timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>tl%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>tl%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>tl</code> device driver first appeared in FreeBSD 2.2.</p> <h2>AUTHORS</h2>
<p>The <code>tl</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p>
