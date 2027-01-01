---
title: "if_nge(4)"
name: "if_nge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_nge/"
description: "nge – National Semiconductor PCI Gigabit Ethernet adapter driver"
---

<p><code>nge</code> – National Semiconductor PCI Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device nge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_nge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nge</code> driver provides support for various NICs based on the National Semiconductor DP83820 and DP83821 Gigabit Ethernet controller chips.</p>
<p>The DP83820 supports TBI (ten bit interface) and GMII transceivers, which means it can be used with either copper or 1000baseX fiber applications. The DP83820 supports TCP/IP checksum offload and VLAN tagging/insertion as well as a 2048-bit multicast hash filter and up to 4 pattern match buffers.</p>
<p>Most cards also use the DP83861 10/100/1000 copper gigabit transceiver chip, which supports autonegotiation of 10, 100 and 1000Mbps modes in full or half duplex.</p>
<p>The DP83820 and DP83821 also support jumbo frames, which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit jumbo frames. Using jumbo frames can greatly improve performance for certain tasks, such as file transfers and data streaming.</p>
<p>The <code>nge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. <code>full-duplex</code> and <code>half-duplex</code> modes are supported.</dd> 
<dt><code>1000baseSX</code></dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation. Both <code>full-duplex</code> and <code>half-duplex</code> modes are supported.</dd>
</dl>
<p>The <code>nge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>nge</code> driver supports National Semiconductor DP83820 and DP83821 based Gigabit Ethernet adapters including:</p>

<ul> <li>Addtron AEG320T</li> <li>Ark PC SOHO-GA2500T (32-bit PCI) and SOHO-GA2000T (64-bit PCI)</li> <li>Asante FriendlyNet GigaNIX 1000TA and 1000TPC</li> <li>D-Link DGE-500T</li> <li>Linksys EG1032, revision 1</li> <li>Netgear GA621</li> <li>Netgear GA622T</li> <li>SMC EZ Card 1000 (SMC9462TX)</li> <li>Surecom Technology EP-320G-TX</li> <li>Trendware TEG-PCITX (32-bit PCI) and TEG-PCITX2 (64-bit PCI)</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.nge.%d.int_holdoff</var></dt> 
<dd>Maximum amount of time to delay interrupt processing in units of 100us. The accepted range is 0 to 255, the default is 1(100us). Value 0 completely disables the interrupt moderation. The interface has to be brought down and up again before a change takes effect.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>nge%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>nge%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>nge%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>nge%d: no memory for softc struct!</dt> 
<dd>The driver failed to allocate memory for per-device instance information during initialization.</dd> 
<dt>nge%d: failed to enable memory mapping!</dt> 
<dd>The driver failed to initialize PCI shared memory mapping. This might happen if the card is not in a bus-master slot.</dd> 
<dt>nge%d: no memory for jumbo buffers!</dt> 
<dd>The driver failed to allocate memory for jumbo frames during initialization.</dd> 
<dt>nge%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>National Semiconductor DP83820 datasheet, <a href="http://www.national.com">http://www.national.com</a>.</cite></p>
<p><cite>National Semiconductor DP83861 datasheet, <a href="http://www.national.com">http://www.national.com</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>nge</code> device driver first appeared in FreeBSD 4.4.</p> <h2>AUTHORS</h2>
<p>The <code>nge</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@bsdi.com">wpaul@bsdi.com</a>&gt;.</p>
