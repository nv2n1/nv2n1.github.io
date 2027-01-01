---
title: "if_stge(4)"
name: "if_stge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_stge/"
description: "stge – Sundance/Tamarack TC9021 Gigabit Ethernet adapter driver"
---

<p><code>stge</code> – Sundance/Tamarack TC9021 Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device stge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_stge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>stge</code> device driver provides support for various NICs based on the Sundance/Tamarack TC9021 Gigabit Ethernet controller chip.</p>
<p>The Sundance/Tamarack TC9021 is found on the D-Link DGE-550T and the Antares Microsystems Gigabit Ethernet board. It uses an external PHY or an external 10-bit interface.</p>
<p>All NICs supported by the <code>stge</code> driver have TCP/UDP/IP checksum offload for both receive and transmit, hardware VLAN tag stripping/insertion features, and receive interrupt moderation mechanism as well as a 64-bit multicast hash filter. The Sundance/Tamarack TC9021 supports TBI (ten bit interface) and GMII transceivers, which means it can be used with either copper or 1000baseX fiber applications.</p>
<p>The Sundance/Tamarack TC9021 also supports jumbo frames, which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit jumbo frames.</p>
<p>The <code>stge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. The Sundance/Tamarack supports 1000Mbps in <code>autoselect</code> mode only.</dd>
</dl>
<p>The <code>stge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>stge</code> driver provides support for various NICs based on the Sundance/Tamarack TC9021 based Gigabit Ethernet controller chips, including:</p>

<ul> <li>Antares Microsystems Gigabit Ethernet</li> <li>ASUS NX1101 Gigabit Ethernet</li> <li>D-Link DL-4000 Gigabit Ethernet</li> <li>IC Plus IP1000A Gigabit Ethernet</li> <li>Sundance ST-2021 Gigabit Ethernet</li> <li>Sundance ST-2023 Gigabit Ethernet</li> <li>Sundance TC9021 Gigabit Ethernet</li> <li>Tamarack TC9021 Gigabit Ethernet</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.stge.%d.rxint_nframe</var></dt> 
<dd>Number of frames between RxDMAComplete interrupts. The accepted range is 1 to 255, default value is 8 frames. The interface has to be brought down and up again before a change takes effect.</dd> 
<dt><var>dev.stge.%d.rxint_dmawait</var></dt> 
<dd>Maximum amount of time to wait in 1us increments before issuing an Rx interrupt if the number of frames received is less than <var>rxint_nframe</var>. The accepted range is 0 to 4194, default value is 30 microseconds. The interface has to be brought down and up again before a change takes effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>stge</code> driver was ported from NetBSD and first appeared in FreeBSD 6.2. The NetBSD version was written by Jason R. Thorpe &lt;<a href="mailto:thorpej@NetBSD.org">thorpej@NetBSD.org</a>&gt;.</p> <h2>AUTHORS</h2>
<p>The <code>stge</code> driver was ported by Pyun YongHyeon &lt;<a href="mailto:yongari@FreeBSD.org">yongari@FreeBSD.org</a>&gt;.</p>
