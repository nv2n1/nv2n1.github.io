---
title: "if_vge(4)"
name: "if_vge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vge/"
description: "vge – VIA Networking Technologies Velocity Gigabit Ethernet adapter driver"
---

<p><code>vge</code> – VIA Networking Technologies Velocity Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device vge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_vge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vge</code> driver provides support for various NICs and embedded Ethernet interfaces based on the VIA Technologies VT6120, VT6122, VT6130 and VT6132 Velocity Family Gigabit Ethernet controller chips.</p>
<p>The VT6120/VT6122 is a 33/66MHz 64-bit PCI device which combines a tri-speed MAC with an integrated 10/100/1000 copper PHY. (Some older cards use an external PHY.) The VT6130/VT6132 is the PCI express version of Velocity family. The MAC supports TCP/IP hardware checksums (IPv4 only), TCP large send, VLAN tag insertion and stripping, as well as VLAN filtering, a 64-entry CAM filter and a 64-entry VLAN filter, 64-bit multicast hash filter, 4 separate transmit DMA queues, flow control and jumbo frames (not on VT6130/VT6132) up to 16K in size. The Velocity family controllers have a 16K receive FIFO and 48K transmit FIFO.</p>
<p>The <code>vge</code> driver takes advantage of the controller's checksum offload and VLAN tagging features, as well as the jumbo frame (except VT6130/VT6132) and CAM filter support. The CAM filter is used for multicast address filtering to provide 64 perfect multicast address filter support. If it is necessary for the interface to join more than 64 multicast groups, the driver will switch over to using the hash filter.</p>
<p>The jumbo frame support can be enabled by setting the interface MTU to any value larger than the default of 1500 bytes, up to a maximum of 9000 bytes. Jumbo frames are disabled on the VT6130/VT6132 controllers because the TX MAC will hang when trying to send a frame that is larger than 4K. The receive and transmit checksum offload support can be toggled on and off using the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility.</p>
<p>The <code>vge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd>
</dl>
<p>The <code>vge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>vge</code> driver supports VIA Networking VT6120, VT6122, VT6130 and VT6132 based Gigabit Ethernet adapters including:</p>

<ul> <li>VIA Networking LAN-on-motherboard Gigabit Ethernet</li> <li>ZyXEL GN650-T 64-bit PCI Gigabit Ethernet NIC (ZX1701)</li> <li>ZyXEL GN670-T 32-bit PCI Gigabit Ethernet NIC (ZX1702)</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.vge.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.vge.%d.int_holdoff</var></dt> 
<dd>Maximum number of time to delay interrupts. The valid range is 0 to 5100 in units of 1us, the default is 150 (150us). The resolution of timer is about 20us so finer tuning than 20us wouldn't be available. The interface should be brought down and up again before a change takes effect.</dd> 
<dt><var>dev.vge.%d.rx_coal_pkt</var></dt> 
<dd>Maximum number of packets to fire Rx completion interrupt. The valid range is 1 to 255, the default is 64.</dd> 
<dt><var>dev.vge.%d.tx_coal_pkt</var></dt> 
<dd>Maximum number of packets to fire Tx completion interrupt. The valid range is 1 to 255, the default is 128.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>vge%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>vge%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>vge%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>vge%d: failed to enable memory mapping!</dt> 
<dd>The driver failed to initialize PCI shared memory mapping. This might happen if the card is not in a bus-master slot.</dd> 
<dt>vge%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>vge</code> device driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>vge</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@windriver.com">wpaul@windriver.com</a>&gt;.</p>
