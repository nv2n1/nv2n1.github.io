---
title: "if_tx(4)"
name: "if_tx"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_tx/"
description: "tx – SMC 83c17x Fast Ethernet device driver"
---

<p><code>tx</code> – SMC 83c17x Fast Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device tx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_tx_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>tx</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>tx</code> driver provides support for the Ethernet adapters based on the SMC 83c17x (EPIC) chips. These are mostly SMC 9432 series cards.</p>
<p>The <code>tx</code> driver supports the following media types (depending on card's capabilities):</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autonegotiation (default).</dd> 
<dt><code>100baseFX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) fiber optic operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) twisted pair operation.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps on 10baseT port.</dd> 
<dt><code>10base2/BNC</code></dt> 
<dd>Set 10Mbps on 10base2 port.</dd>
</dl>
<p>The <code>tx</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Set full-duplex operation.</dd>
</dl>
<p>The <code>tx</code> driver supports oversized Ethernet packets (up to 1600 bytes). Refer to the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) man page on setting the interface's MTU.</p>
<p>The old “<code>ifconfig tx0 linkN</code>” method of configuration is not supported.</p> <h3>VLAN (IEEE 802.1Q) support</h3>
<p>The <code>tx</code> driver supports the VLAN operation (using vlan(4) interfaces) without decreasing the MTU on the vlan(4) interfaces.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>tx%d: device timeout %d packets</dt> 
<dd>The device stops responding. Device and driver reset follows this error.</dd> 
<dt>tx%d: PCI fatal error occurred (%s)</dt> 
<dd>One of following errors occurred: PCI Target Abort, PCI Master Abort, Data Parity Error or Address Parity Error. Device and driver reset follows this error.</dd> 
<dt>tx%d: cannot allocate mbuf header/cluster</dt> 
<dd>Cannot allocate memory for received packet. Packet thrown away.</dd> 
<dt>tx%d: can't stop %s DMA</dt> 
<dd>While resetting, the driver failed to stop the device correctly.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>BUGS</h2>
<p>The auto-negotiation does not work very well.</p>
