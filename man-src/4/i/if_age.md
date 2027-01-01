---
title: "if_age(4)"
name: "if_age"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_age/"
description: "age – Attansic/Atheros L1 Gigabit Ethernet driver"
---

<p><code>age</code> – Attansic/Atheros L1 Gigabit Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device age</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_age_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>age</code> device driver provides support for Attansic/Atheros L1 PCI Express Gigabit Ethernet controllers.</p>
<p>All LOMs supported by the <code>age</code> driver have TCP/UDP/IP checksum offload for both transmit and receive, TCP segmentation offload (TSO), hardware VLAN tag stripping/insertion features and an interrupt moderation mechanism as well as a 64-bit multicast hash filter.</p>
<p>The L1 also supports Jumbo Frames (up to 10240 bytes), which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p>
<p>The <code>age</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair.</dd>
</dl>
<p>The <code>age</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>age</code> driver provides support for LOMs based on Attansic/Atheros L1 Gigabit Ethernet controller chips, including:</p>

<ul> <li>ASUS M2N8-VMX</li> <li>ASUS M2V</li> <li>ASUS M3A</li> <li>ASUS P2-M2A590G</li> <li>ASUS P5B-E</li> <li>ASUS P5B-MX/WIFI-AP</li> <li>ASUS P5B-VMSE</li> <li>ASUS P5K</li> <li>ASUS P5KC</li> <li>ASUS P5KPL-C</li> <li>ASUS P5KPL-VM</li> <li>ASUS P5K-SE</li> <li>ASUS P5K-V</li> <li>ASUS P5L-MX</li> <li>ASUS P5DL2-VM</li> <li>ASUS P5L-VM 1394</li> <li>ASUS G2S</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.age.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd> 
<dt><var>hw.age.msix_disable</var></dt> 
<dd>This tunable disables MSI-X support on the Ethernet hardware. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.age.%d.int_mod</var></dt> 
<dd>Maximum amount of time to delay interrupt processing in units of 2us. The accepted range is 0 to 65000, the default is 50 (100us). Value 0 completely disables the interrupt moderation.</dd> 
<dt><var>dev.age.%d.process_limit</var></dt> 
<dd>Maximum amount of Rx events to be processed in the event loop before rescheduling a taskqueue. The accepted range is 30 to 255, the default value is 128 events. The interface does not need to be brought down and up again before a change takes effect.</dd> 
<dt><var>dev.age.%d.stats</var></dt> 
<dd>Display lots of useful MAC counters maintained in the driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>age</code> driver was written by Pyun YongHyeon &lt;<a href="mailto:yongari@FreeBSD.org">yongari@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 7.1.</p>
