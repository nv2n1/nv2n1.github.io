---
title: "if_alc(4)"
name: "if_alc"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_alc/"
description: "alc – Atheros AR813x/AR815x/AR816x/AR817x Gigabit/Fast Ethernet driver"
---

<p><code>alc</code> – Atheros AR813x/AR815x/AR816x/AR817x Gigabit/Fast Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device alc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_alc_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>alc</code> device driver provides support for Atheros AR813x, AR815x, AR816x and AR817x PCI Express Gigabit/Fast Ethernet controllers.</p>
<p>All LOMs supported by the <code>alc</code> driver have TCP/UDP/IP checksum offload for transmit, TCP segmentation offload (TSO), hardware VLAN tag stripping/insertion features, Wake On Lan (WOL) and an interrupt moderation mechanism as well as a 64-bit multicast hash filter.</p>
<p>The AR813x, AR815x, AR816x and AR817x supports Jumbo Frames (up to 9216, 6144, 9216 and 9216 bytes, respectively), which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p>
<p>The <code>alc</code> driver supports the following media types:</p>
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
<p>The <code>alc</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>alc</code> device driver provides support for the following Ethernet controllers:</p>

<ul> <li>Atheros AR8131 PCI Express Gigabit Ethernet controller</li> <li>Atheros AR8132 PCI Express Fast Ethernet controller</li> <li>Atheros AR8151 v1.0 PCI Express Gigabit Ethernet controller</li> <li>Atheros AR8151 v2.0 PCI Express Gigabit Ethernet controller</li> <li>Atheros AR8152 v1.1 PCI Express Fast Ethernet controller</li> <li>Atheros AR8152 v2.0 PCI Express Fast Ethernet controller</li> <li>Atheros AR8161 PCI Express Gigabit Ethernet controller</li> <li>Atheros AR8162 PCI Express Fast Ethernet controller</li> <li>Atheros AR8171 PCI Express Gigabit Ethernet controller</li> <li>Atheros AR8172 PCI Express Fast Ethernet controller</li> <li>Killer E2200 Gigabit Ethernet controller</li> <li>Killer E2400 Gigabit Ethernet controller</li> <li>Killer E2500 Gigabit Ethernet controller</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.alc.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd> 
<dt><var>hw.alc.msix_disable</var></dt> 
<dd>This tunable disables MSI-X support on the Ethernet hardware. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.alc.%d.int_rx_mod</var></dt> 
<dd>Maximum amount of time to delay receive interrupt processing in units of 1us. The accepted range is 0 to 130000, the default is 100(100us). Value 0 completely disables the interrupt moderation.</dd> 
<dt><var>dev.alc.%d.int_tx_mod</var></dt> 
<dd>Maximum amount of time to delay transmit interrupt processing in units of 1us. The accepted range is 0 to 130000, the default is 1000(1ms). Value 0 completely disables the interrupt moderation.</dd> 
<dt><var>dev.alc.%d.process_limit</var></dt> 
<dd>Maximum amount of Rx frames to be processed in the event loop before rescheduling a taskqueue. The accepted range is 32 to 255, the default value is 64 events. The interface does not need to be brought down and up again before a change takes effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>alc</code> driver was written by Pyun YongHyeon &lt;<a href="mailto:yongari@FreeBSD.org">yongari@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 8.0.</p>
