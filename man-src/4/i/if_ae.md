---
title: "if_ae(4)"
name: "if_ae"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ae/"
description: "ae – Attansic/Atheros L2 FastEthernet controller driver"
---

<p><code>ae</code> – Attansic/Atheros L2 FastEthernet controller driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device ae</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ae_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ae</code> device driver provides support for Attansic/Atheros L2 PCIe FastEthernet controllers.</p>
<p>The controller supports hardware Ethernet checksum processing, hardware VLAN tag stripping/insertion and an interrupt moderation mechanism. Attansic L2 also features a 64-bit multicast hash filter.</p>
<p>The <code>ae</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Select 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (FastEthernet) operation.</dd>
</dl>
<p>The <code>ae</code> driver provides support for the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>ae</code> driver supports Attansic/Atheros L2 PCIe FastEthernet controllers, and is known to support the following hardware:</p>

<ul> <li>ASUS EeePC 701</li> <li>ASUS EeePC 900</li>
</ul>
<p>Other hardware may or may not work with this driver.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.ae.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The <code>ae</code> driver collects a number of useful MAC counter during the work. The statistics is available via the <var>dev.ae.%d.stats</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tree, where %d corresponds to the controller number.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ae%d: watchdog timeout.</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>ae%d: reset timeout.</dt> 
<dd>The card reset operation has been timed out.</dd> 
<dt>ae%d: Generating random ethernet address.</dt> 
<dd>No valid Ethernet address was found in the controller NVRAM and registers. Random locally administered address with ASUS OUI identifier will be used instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ae</code> driver and this manual page was written by Stanislav Sedov &lt;<a href="mailto:stas@FreeBSD.org">stas@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 7.1.</p> <h2>BUGS</h2>
<p>The Attansic L2 FastEthernet controller supports DMA but does not use a descriptor based transfer mechanism via scatter-gather DMA. Thus the data should be copied to/from the controller memory on each transmit/receive. Furthermore, a lot of data alignment restrictions apply. This may introduce a high CPU load on systems with heavy network activity. Luckily enough this should not be a problem on modern hardware as L2 does not support speeds faster than 100Mbps.</p>
