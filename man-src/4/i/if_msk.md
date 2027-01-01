---
title: "if_msk(4)"
name: "if_msk"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_msk/"
description: "msk – Marvell/SysKonnect Yukon II Gigabit Ethernet adapter driver"
---

<p><code>msk</code> – Marvell/SysKonnect Yukon II Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device msk</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_msk_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>msk</code> device driver provides support for various NICs based on the Marvell/SysKonnect Yukon II Gigabit Ethernet controller chip.</p>
<p>All NICs supported by the <code>msk</code> driver have TCP/UDP/IP checksum offload for transmit, TCP segmentation offload (TSO), hardware VLAN tag stripping/insertion features and an interrupt moderation mechanism as well as a 64-bit multicast hash filter. The Yukon II supports TBI (ten bit interface) and GMII transceivers, which means it can be used with either copper or 1000baseX fiber applications.</p>
<p>The Yukon II also supports Jumbo Frames (up to 9022 bytes), which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p>
<p>The <code>msk</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseSX</code></dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation. Both <code>full-duplex</code> and <code>half-duplex</code> modes are supported.</dd>
</dl>
<p>The <code>msk</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>msk</code> driver provides support for various NICs based on the Marvell/SysKonnect Yukon II based Gigabit Ethernet controller chips, including:</p>

<ul> <li>D-Link 550SX Gigabit Ethernet</li> <li>D-Link 560SX Gigabit Ethernet</li> <li>D-Link 560T Gigabit Ethernet</li> <li>Marvell Yukon 88E8021CU Gigabit Ethernet</li> <li>Marvell Yukon 88E8021 SX/LX Gigabit Ethernet</li> <li>Marvell Yukon 88E8022CU Gigabit Ethernet</li> <li>Marvell Yukon 88E8022 SX/LX Gigabit Ethernet</li> <li>Marvell Yukon 88E8061CU Gigabit Ethernet</li> <li>Marvell Yukon 88E8061 SX/LX Gigabit Ethernet</li> <li>Marvell Yukon 88E8062CU Gigabit Ethernet</li> <li>Marvell Yukon 88E8062 SX/LX Gigabit Ethernet</li> <li>Marvell Yukon 88E8035 Fast Ethernet</li> <li>Marvell Yukon 88E8036 Fast Ethernet</li> <li>Marvell Yukon 88E8038 Fast Ethernet</li> <li>Marvell Yukon 88E8039 Fast Ethernet</li> <li>Marvell Yukon 88E8040 Fast Ethernet</li> <li>Marvell Yukon 88E8040T Fast Ethernet</li> <li>Marvell Yukon 88E8042 Fast Ethernet</li> <li>Marvell Yukon 88E8048 Fast Ethernet</li> <li>Marvell Yukon 88E8050 Gigabit Ethernet</li> <li>Marvell Yukon 88E8052 Gigabit Ethernet</li> <li>Marvell Yukon 88E8053 Gigabit Ethernet</li> <li>Marvell Yukon 88E8055 Gigabit Ethernet</li> <li>Marvell Yukon 88E8056 Gigabit Ethernet</li> <li>Marvell Yukon 88E8057 Gigabit Ethernet</li> <li>Marvell Yukon 88E8058 Gigabit Ethernet</li> <li>Marvell Yukon 88E8059 Gigabit Ethernet</li> <li>Marvell Yukon 88E8070 Gigabit Ethernet</li> <li>Marvell Yukon 88E8071 Gigabit Ethernet</li> <li>Marvell Yukon 88E8072 Gigabit Ethernet</li> <li>Marvell Yukon 88E8075 Gigabit Ethernet</li> <li>SysKonnect SK-9Sxx Gigabit Ethernet</li> <li>SysKonnect SK-9Exx Gigabit Ethernet</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.msk.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.mskc.%d.int_holdoff</var></dt> 
<dd>Maximum number of time to delay interrupts. The valid range is 0 to 34359738 for 125MHz clock in units of 1us, the default is 100 (100us). The interface need to be brought down and up again before a change takes effect.</dd> 
<dt><var>dev.mskc.%d.process_limit</var></dt> 
<dd>Maximum amount of Rx events to be processed in the event loop before rescheduling a taskqueue. The accepted range is 30 to 256, the default value is 128 events. The interface does not need to be brought down and up again before a change takes effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>msk</code> driver was written by Pyun YongHyeon &lt;<a href="mailto:yongari@FreeBSD.org">yongari@FreeBSD.org</a>&gt; and it is based on sk(4) and Marvell's FreeBSD driver. It first appeared in FreeBSD 7.0 and FreeBSD 6.3.</p>
