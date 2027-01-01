---
title: "if_bge(4)"
name: "if_bge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bge/"
description: "bge – Broadcom BCM57xx/BCM590x Gigabit/Fast Ethernet driver"
---

<p><code>bge</code> – Broadcom BCM57xx/BCM590x Gigabit/Fast Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device bge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bge</code> driver provides support for various NICs based on the Broadcom BCM570x, 571x, 572x, 575x, 576x, 578x, 5776x and 5778x Gigabit Ethernet controller chips and the 590x and 5779x Fast Ethernet controller chips.</p>
<p>All of these NICs are capable of 10, 100 and 1000Mbps speeds over CAT5 copper cable, except for the SysKonnect SK-9D41 which supports only 1000Mbps over multimode fiber. The BCM570x builds upon the technology of the Alteon Tigon II. It has two R4000 CPU cores and is PCI v2.2 and PCI-X v1.0 compliant. It supports IP, TCP and UDP checksum offload for both receive and transmit, multiple RX and TX DMA rings for QoS applications, rules-based receive filtering, and VLAN tag stripping/insertion as well as a 256-bit multicast hash filter. Additional features may be provided via value-add firmware updates. The BCM570x supports TBI (ten bit interface) and GMII transceivers, which means it can be used with either copper or 1000baseX fiber applications. Note however the device only supports a single speed in TBI mode.</p>
<p>Most BCM5700-based cards also use the Broadcom BCM5401 or BCM5411 10/100/1000 copper gigabit transceivers, which support autonegotiation of 10, 100 and 1000Mbps modes in full or half duplex.</p>
<p>The BCM5700, BCM5701, BCM5702, BCM5703, BCM5704, BCM5714, BCM5717, BCM5719, BCM5720, BCM5780 and BCM57765 also support jumbo frames, which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit jumbo frames. Using jumbo frames can greatly improve performance for certain tasks, such as file transfers and data streaming.</p>
<p>The <code>bge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. Only <code>full-duplex</code> mode is supported.</dd> 
<dt><code>1000baseSX</code></dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation. Both <code>full-duplex</code> and <code>half-duplex</code> modes are supported.</dd>
</dl>
<p>The <code>bge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>bge</code> driver provides support for various NICs based on the Broadcom BCM570x family of Gigabit Ethernet controller chips, including the following:</p>

<ul> <li>3Com 3c996-SX (1000baseSX)</li> <li>3Com 3c996-T (10/100/1000baseTX)</li> <li>Apple Thunderbolt Display (10/100/1000baseTX)</li> <li>Apple Thunderbolt to Gigabit Ethernet Adapter (10/100/1000baseTX)</li> <li>Dell PowerEdge 1750 integrated BCM5704C NIC (10/100/1000baseTX)</li> <li>Dell PowerEdge 2550 integrated BCM5700 NIC (10/100/1000baseTX)</li> <li>Dell PowerEdge 2650 integrated BCM5703 NIC (10/100/1000baseTX)</li> <li>Dell PowerEdge R200 integrated BCM5750 NIC (10/100/1000baseTX)</li> <li>Dell PowerEdge R300 integrated BCM5722 NIC (10/100/1000baseTX)</li> <li>IBM x235 server integrated BCM5703x NIC (10/100/1000baseTX)</li> <li>HP Compaq dc7600 integrated BCM5752 NIC (10/100/1000baseTX)</li> <li>HP ProLiant NC7760 embedded Gigabit NIC (10/100/1000baseTX)</li> <li>HP ProLiant NC7770 PCI-X Gigabit NIC (10/100/1000baseTX)</li> <li>HP ProLiant NC7771 PCI-X Gigabit NIC (10/100/1000baseTX)</li> <li>HP ProLiant NC7781 embedded PCI-X Gigabit NIC (10/100/1000baseTX)</li> <li>Netgear GA302T (10/100/1000baseTX)</li> <li>SysKonnect SK-9D21 (10/100/1000baseTX)</li> <li>SysKonnect SK-9D41 (1000baseSX)</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>The following tunables can be set at the loader(8) prompt before booting the kernel, or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.bge.allow_asf</var></dt> 
<dd>Allow the ASF feature for cooperating with IPMI. Can cause system lockup problems on a small number of systems. Enabled by default.</dd> 
<dt><var>dev.bge.%d.msi</var></dt> 
<dd>Non-zero value enables MSI support on the Ethernet hardware. The default value is 1.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.bge.%d.forced_collapse</var></dt> 
<dd>Allow collapsing multiple transmit buffers into a single buffer to increase transmit performance with the cost of CPU cycles. The default value is 0 to disable transmit buffer collapsing.</dd> 
<dt><var>dev.bge.%d.forced_udpcsum</var></dt> 
<dd>Enable UDP transmit checksum offloading even if controller can generate UDP datagrams with checksum value 0. UDP datagrams with checksum value 0 can confuse receiver host as it means sender did not compute UDP checksum. The default value is 0 which disables UDP transmit checksum offloading. The interface need to be brought down and up again before a change takes effect.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>bge%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>bge%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>bge%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>bge%d: no memory for softc struct!</dt> 
<dd>The driver failed to allocate memory for per-device instance information during initialization.</dd> 
<dt>bge%d: failed to enable memory mapping!</dt> 
<dd>The driver failed to initialize PCI shared memory mapping. This might happen if the card is not in a bus-master slot.</dd> 
<dt>bge%d: firmware handshake timed out, found 0xffffffff</dt> 
<dd>The device was physically disconnected from the system, or there is a problem with the device causing it to stop responding to the host it is attached to.</dd> 
<dt>bge%d: no memory for jumbo buffers!</dt> 
<dd>The driver failed to allocate memory for jumbo frames during initialization.</dd> 
<dt>bge%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bge</code> device driver first appeared in FreeBSD 4.5.</p> <h2>AUTHORS</h2>
<p>The <code>bge</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@windriver.com">wpaul@windriver.com</a>&gt;.</p> <h2>BUGS</h2>
<p>Hotplug is not currently supported in FreeBSD, hence, Thunderbolt interfaces need to be connected prior to system power up on Apple systems in order for the interface to be detected. Also, due to the lack of hotplug support, Thunderbolt-based interfaces must not be removed while the system is up as the kernel is currently unable to cope with a <code>bge</code> interface disappearing.</p>
