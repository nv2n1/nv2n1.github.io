---
title: "if_re(4)"
name: "if_re"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_re/"
description: "re – RealTek 8139C+/8169/816xS/811xS/8168/810xE/8111 PCI/PCIe Ethernet adapter driver"
---

<p><code>re</code> – RealTek 8139C+/8169/816xS/811xS/8168/810xE/8111 PCI/PCIe Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device re</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_re_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>re</code> driver provides support for various NICs based on the RealTek RTL8139C+, RTL8169, RTL816xS, RTL811xS, RTL8168, RTL810xE and RTL8111 PCI and PCIe Ethernet controllers.</p>
<p>NICs based on the 8139C+ and 810xE are capable of 10 and 100Mbps speeds over CAT5 cable. NICs based on the 8169, 816xS, 811xS, 8168 and 8111 are capable of 10, 100 and 1000Mbps operation.</p>
<p>All NICs supported by the <code>re</code> driver have TCP/IP checksum offload and hardware VLAN tagging/insertion features, and use a descriptor-based DMA mechanism. They are also capable of TCP large send (TCP segmentation offload).</p>
<p>The 8139C+ is a single-chip solution combining both a 10/100 MAC and PHY. The 8169 is a 10/100/1000 MAC only, requiring a GMII or TBI external PHY. The 816xS, 811xS, 8168 and 8111 are single-chip devices containing both a 10/100/1000 MAC and 10/100/1000 copper PHY. Standalone 10/100/1000 cards are available in both 32-bit PCI and 64-bit PCI models. The 8110S is designed for embedded LAN-on-motherboard applications.</p>
<p>The 8169, 8169S and 8110S also support jumbo frames, which can be configured via the interface MTU setting. The MTU is limited to 7422, since the chip cannot transmit larger frames. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit jumbo frames.</p>
<p>The <code>re</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair. The RealTek gigE chips support 1000Mbps in <code>full-duplex</code> mode only.</dd>
</dl>
<p>The <code>re</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>re</code> driver supports RealTek RTL8139C+, RTL8169, RTL816xS, RTL811xS, RTL8168, RTL810xE and RTL8111 based Fast Ethernet and Gigabit Ethernet adapters including:</p>

<ul> <li>Alloy Computer Products EtherGOLD 1439E 10/100 (8139C+)</li> <li>Compaq Evo N1015v Integrated Ethernet (8139C+)</li> <li>Corega CG-LAPCIGT Gigabit Ethernet (8169S)</li> <li>D-Link DGE-528(T) Gigabit Ethernet (8169S)</li> <li>Gigabyte 7N400 Pro2 Integrated Gigabit Ethernet (8110S)</li> <li>LevelOne GNC-0105T (8169S)</li> <li>LinkSys EG1032 (32-bit PCI)</li> <li>PLANEX COMMUNICATIONS Inc. GN-1200TC (8169S)</li> <li>TP-Link TG-3468 v2 Gigabit Ethernet (8168)</li> <li>USRobotics USR997902 Gigabit Ethernet (8169S)</li> <li>Xterasys XN-152 10/100/1000 NIC (8169)</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.re.intr_filter</var></dt> 
<dd>This tunable makes driver use interrupt filter handler on controllers that support MSI/MSI-X capability. If MSI/MSI-X is disabled by administrator this tunable has no effect and driver will use interrupt filter handler. The default value is 0 to use interrupt thread handler.</dd> 
<dt><var>hw.re.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd> 
<dt><var>hw.re.msix_disable</var></dt> 
<dd>This tunable disables MSI-X support on the Ethernet hardware. The default value is 0.</dd> 
<dt><var>hw.re.prefer_iomap</var></dt> 
<dd>This tunable controls which register mapping should be used on the specified device. A non-zero value enables I/O space register mapping. The default value is 0 to use memory space register mapping.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.re.%d.int_rx_mod</var></dt> 
<dd>Maximum amount of time to delay receive interrupt processing in units of 1us. The accepted range is 0 to 65, the default is 65(65us). Value 0 completely disables the interrupt moderation. The interface need to be brought down and up again before a change takes effect.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>re%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>re%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>re%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>re%d: no memory for softc struct!</dt> 
<dd>The driver failed to allocate memory for per-device instance information during initialization.</dd> 
<dt>re%d: failed to enable memory mapping!</dt> 
<dd>The driver failed to initialize PCI shared memory mapping. This might happen if the card is not in a bus-master slot.</dd> 
<dt>re%d: no memory for jumbo buffers!</dt> 
<dd>The driver failed to allocate memory for jumbo frames during initialization.</dd> 
<dt>re%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), rgephy(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>RealTek Semiconductor RTL8139C+, RTL8169, RTL8169S and RTL8110S datasheets, <a href="http://www.realtek.com.tw/">http://www.realtek.com.tw/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>re</code> device driver first appeared in FreeBSD 5.2.</p> <h2>AUTHORS</h2>
<p>The <code>re</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@windriver.com">wpaul@windriver.com</a>&gt;.</p> <h2>BUGS</h2>
<p>The Xterasys XN-152 32-bit PCI NIC, which uses the RTL8169 MAC and Marvell 88E1000 PHY, has a defect that causes DMA corruption if the board is plugged into a 64-bit PCI slot. The defect lies in the board design, not the chip itself: the PCI REQ64# and ACK64# lines should be pulled high, but they are not. The result is that the 8169 chip is tricked into performing 64-bit DMA transfers even though a 64-bit data path between the NIC and the bus does not actually exist.</p>
<p>Unfortunately, it is not possible to correct this problem in software, however it is possible to detect it. When the <code>re</code> driver is loaded, it will run a diagnostic routine designed to validate DMA operation by placing the chip in digital loopback mode and initiating a packet transmission. If the card functions properly, the transmitted data will be echoed back unmodified. If the echoed data is corrupt, the driver will print an error message on the console and abort the device attach. The user should ensure the NIC is installed in a 32-bit PCI slot to avoid this problem.</p>
<p>The RealTek 8169, 8169S and 8110S chips appear to only be capable of transmitting jumbo frames up to 7.5K in size.</p>
