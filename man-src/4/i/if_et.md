---
title: "if_et(4)"
name: "if_et"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_et/"
description: "et – Agere ET1310 10/100/Gigabit Ethernet driver"
---

<p><code>et</code> – Agere ET1310 10/100/Gigabit Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device et</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_et_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>et</code> driver supports PCI Express Ethernet adapters based on the Agere ET1310 chip.</p>
<p>The <code>et</code> driver supports the following media types:</p>

<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media types and options. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.  </dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.  </dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.  </dd> 
<dt>1000baseT</dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation. The <var>mediaopt</var> option can only be set to <var>full-duplex</var> mode.</dd>
</dl>
<p>The <code>et</code> driver supports the following <var>media</var> options:</p>

<dl> 
<dt>full-duplex</dt> 
<dd>Force full-duplex operation.  </dd> 
<dt>half-duplex</dt> 
<dd>Force half-duplex operation.</dd>
</dl>
<p>Note that the 1000baseT media type is only available if it is supported by the adapter. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>et</code> driver supports Agere ET1310 10/100/Gigabit Ethernet adapters.</p> <h2>TUNABLES</h2>
<dl> 
<dt><var>hw.et.rx_intr_npkts</var></dt> 
<dd>This value controls how many packets should be received before a receive interrupt is generated. The default value is 32. It is recommended to set this value above 38 to prevent the host from being livelocked under a high degree of stress.</dd> 
<dt><var>hw.et.rx_intr_delay</var></dt> 
<dd>This value delays the generation of receive interrupts in units of ~4 microseconds. It is used together with <var>hw.et.rx_intr_npkts</var> to achieve RX interrupt moderation. The default value is 20.</dd> 
<dt><var>hw.et.tx_intr_nsegs</var></dt> 
<dd>This value controls how many segments (not packets) should be transmitted before a transmit interrupt is generated. The default value is 126. It is recommended to set this value below 280 to prevent the TX ring from underflowing.</dd> 
<dt><var>hw.et.timer</var></dt> 
<dd>This value controls how often a timer interrupt should be generated. It is used together with <var>hw.et.tx_intr_nsegs</var> to achieve TX interrupt moderation. The default value is 1000000000 (nanoseconds).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>et</code> device driver first appeared in DragonFly 1.11. The first FreeBSD release to include it was FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>et</code> driver was written by Sepherosa Ziehau &lt;<a href="mailto:sepherosa@gmail.com">sepherosa@gmail.com</a>&gt; for DragonFly. It was ported to FreeBSD by Xin LI &lt;<a href="mailto:delphij@FreeBSD.org">delphij@FreeBSD.org</a>&gt;.</p>
