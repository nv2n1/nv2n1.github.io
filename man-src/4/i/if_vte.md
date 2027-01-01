---
title: "if_vte(4)"
name: "if_vte"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vte/"
description: "vte – Vortex86 RDC R6040 Fast Ethernet driver"
---

<p><code>vte</code> – Vortex86 RDC R6040 Fast Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device vte</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_vte_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vte</code> device driver provides support for RDC R6040 Fast Ethernet controller which is commonly found on Vortex86 System On a Chip (SoC).</p>
<p>The RDC R6040 has integrated 10/100 PHY for 10/100Mbps support in full or half-duplex. The controller supports interrupt moderation mechanism, a 64-bit multicast hash filter, VLAN over-size frame and four station addresses. The <code>vte</code> device driver uses three station addresses out of four as perfect multicast filter.</p>
<p>The <code>vte</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd>
</dl>
<p>The <code>vte</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>vte</code> device driver provides support for the following Ethernet controllers:</p>

<ul> <li>DM&amp;P Vortex86 RDC R6040 Fast Ethernet controller</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vte.tx_deep_copy</var></dt> 
<dd>The RDC R6040 controller has no auto-padding support for short frames and the controller's DMA engine does not have capability to handle multiple buffers for a TX frame such that driver has to create a single contiguous TX buffer. This hardware limitation leads to poor TX performance since most of CPU cycles are wasted on both de-fragmenting mbuf chains and padding. This tunable enables deep copy operation for TX frames such that driver will spend less CPU cycles in de-fragmentation with the cost of extra TX buffer memory. The default value is 1 to use deep copy.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.vte.%d.rx_mod</var></dt> 
<dd>Maximum number of packets to fire RX completion interrupt. The accepted range is 0 to 15, the default is 15.</dd> 
<dt><var>dev.vte.%d.tx_mod</var></dt> 
<dd>Maximum number of packets to fire TX completion interrupt. The accepted range is 0 to 15, the default is 15.</dd> 
<dt><var>dev.vte.%d.stats</var></dt> 
<dd>Show hardware MAC statistics maintained in driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>DM&amp;P Electronics Inc. Vortex86, <a href="http://www.dmp.com.tw">http://www.dmp.com.tw</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>vte</code> driver was written by Pyun YongHyeon &lt;<a href="mailto:yongari@FreeBSD.org">yongari@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 8.3.</p>
