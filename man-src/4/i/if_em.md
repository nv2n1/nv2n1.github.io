---
title: "if_em(4)"
name: "if_em"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_em/"
description: "em – Intel(R) PRO/1000 Gigabit Ethernet adapter driver"
---

<p><code>em</code> – Intel(R) PRO/1000 Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iflib device em</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_em_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>em</code> driver provides support for PCI Gigabit Ethernet adapters based on the Intel 82540, 82541ER, 82541PI, 82542, 82543, 82544, 82545, 82546, 82546EB, 82546GB, 82547, 82571, 81572, 82573, and 82574 Ethernet controller chips.</p>
<p>The <code>em</code> driver also provides support for PCI Express Gigabit Ethernet adapters based on the Intel 82575, 82576, 82580, i21x and i35x.</p>
<p>The driver supports Transmit/Receive checksum offload and Jumbo Frames on all but 82542-based adapters.</p>
<p>Furthermore it supports TCP segmentation offload (TSO) on all adapters but those based on the 82543, 82544 and 82547 controller chips. The identification LEDs of the adapters supported by the <code>em</code> driver can be controlled via the led(4) API for localization purposes. For further hardware information, see the README included with the driver.</p>
<p>For questions related to hardware requirements, refer to the documentation supplied with your Intel PRO/1000 adapter. All hardware requirements listed apply to use with FreeBSD.</p>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames. The maximum MTU size for Jumbo Frames is 16114.</p>
<p>This driver supports hardware assisted VLANs. The <code>em</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enables auto-negotiation for speed and duplex.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Sets 10Mbps operation. Use the <code>mediaopt</code> option to select <code>full-duplex</code> mode.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Sets 100Mbps operation. Use the <code>mediaopt</code> option to select <code>full-duplex</code> mode.</dd> 
<dt><code>1000baseSX</code></dt> 
<dd>Sets 1000Mbps operation. Only <code>full-duplex</code> mode is supported at this speed.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Sets 1000Mbps operation. Only <code>full-duplex</code> mode is supported at this speed.</dd>
</dl>
<p>The <code>em</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Forces full-duplex operation</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Forces half-duplex operation.</dd>
</dl>
<p>Only use <code>mediaopt</code> to set the driver to <code>full-duplex</code>. If <code>mediaopt</code> is not specified, the driver defaults to <code>half-duplex</code>.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>em</code> driver supports Gigabit Ethernet adapters based on the Intel 82540, 82541ER, 82541PI, 82542, 82543, 82544, 82545, 82546, 82546EB, 82546GB, 82547, 82571, 82572, 82573, 82574, 82575, 82576, and 82580 controller chips:</p>

<ul> <li>Intel Gigabit ET Dual Port Server Adapter (82576)</li> <li>Intel Gigabit VT Quad Port Server Adapter (82575)</li> <li>Intel Single, Dual and Quad Gigabit Ethernet Controller (82580)</li> <li>Intel i210 and i211 Gigabit Ethernet Controller</li> <li>Intel i350 and i354 Gigabit Ethernet Controller</li> <li>Intel PRO/1000 CT Network Connection (82547)</li> <li>Intel PRO/1000 F Server Adapter (82543)</li> <li>Intel PRO/1000 Gigabit Server Adapter (82542)</li> <li>Intel PRO/1000 GT Desktop Adapter (82541PI)</li> <li>Intel PRO/1000 MF Dual Port Server Adapter (82546)</li> <li>Intel PRO/1000 MF Server Adapter (82545)</li> <li>Intel PRO/1000 MF Server Adapter (LX) (82545)</li> <li>Intel PRO/1000 MT Desktop Adapter (82540)</li> <li>Intel PRO/1000 MT Desktop Adapter (82541)</li> <li>Intel PRO/1000 MT Dual Port Server Adapter (82546)</li> <li>Intel PRO/1000 MT Quad Port Server Adapter (82546EB)</li> <li>Intel PRO/1000 MT Server Adapter (82545)</li> <li>Intel PRO/1000 PF Dual Port Server Adapter (82571)</li> <li>Intel PRO/1000 PF Quad Port Server Adapter (82571)</li> <li>Intel PRO/1000 PF Server Adapter (82572)</li> <li>Intel PRO/1000 PT Desktop Adapter (82572)</li> <li>Intel PRO/1000 PT Dual Port Server Adapter (82571)</li> <li>Intel PRO/1000 PT Quad Port Server Adapter (82571)</li> <li>Intel PRO/1000 PT Server Adapter (82572)</li> <li>Intel PRO/1000 T Desktop Adapter (82544)</li> <li>Intel PRO/1000 T Server Adapter (82543)</li> <li>Intel PRO/1000 XF Server Adapter (82544)</li> <li>Intel PRO/1000 XT Server Adapter (82544)</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.em.disable_crc_stripping</var></dt> 
<dd>Disable or enable hardware stripping of CRC field. This is mostly useful on BMC/IPMI shared interfaces where stripping the CRC causes remote access over IPMI to fail. Default 0 (enabled).</dd> 
<dt><var>hw.em.eee_setting</var></dt> 
<dd>Disable or enable Energy Efficient Ethernet. Default 1 (disabled).</dd> 
<dt><var>hw.em.msix</var></dt> 
<dd>Enable or disable MSI-X style interrupts. Default 1 (enabled).</dd> 
<dt><var>hw.em.smart_pwr_down</var></dt> 
<dd>Enable or disable smart power down features on newer adapters. Default 0 (disabled).</dd> 
<dt><var>hw.em.sbp</var></dt> 
<dd>Show bad packets when in promiscuous mode. Default 0 (off).</dd> 
<dt><var>hw.em.rxd</var></dt> 
<dd>Number of receive descriptors allocated by the driver. The default value is 1024 for adapters newer than 82547, and 256 for older ones. The 82542 and 82543-based adapters can handle up to 256 descriptors, while others can have up to 4096.</dd> 
<dt><var>hw.em.txd</var></dt> 
<dd>Number of transmit descriptors allocated by the driver. The default value is 1024 for adapters newer than 82547, and 256 for older ones. The 82542 and 82543-based adapters can handle up to 256 descriptors, while others can have up to 4096.</dd> 
<dt><var>hw.em.rx_int_delay</var></dt> 
<dd>This value delays the generation of receive interrupts in units of 1.024 microseconds. The default value is 0, since adapters may hang with this feature being enabled.</dd> 
<dt><var>hw.em.rx_abs_int_delay</var></dt> 
<dd>If <var>hw.em.rx_int_delay</var> is non-zero, this tunable limits the maximum delay in which a receive interrupt is generated.</dd> 
<dt><var>hw.em.tx_int_delay</var></dt> 
<dd>This value delays the generation of transmit interrupts in units of 1.024 microseconds. The default value is 64.</dd> 
<dt><var>hw.em.tx_abs_int_delay</var></dt> 
<dd>If <var>hw.em.tx_int_delay</var> is non-zero, this tunable limits the maximum delay in which a transmit interrupt is generated.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/led/em*</dt> 
<dd>identification LED device nodes</dd>
</dl> <h2>EXAMPLES</h2>
<p>Make the identification LED of em0 blink:</p>

<p><code>echo f2 &gt; /dev/led/em0</code></p>
<p>Turn the identification LED of em0 off again:</p>

<p><code>echo 0 &gt; /dev/led/em0</code></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>em%d: Unable to allocate bus resource: memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>em%d: Unable to allocate bus resource: interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>em%d: watchdog timeout -- resetting</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Intel support website at: http://support.intel.com.</p>
<p>If an issue is identified with the released source code on the supported kernel with a supported adapter, email the specific information related to the issue to &lt;<a href="mailto:freebsd@intel.com">freebsd@intel.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), iflib(4), led(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>em</code> device driver first appeared in FreeBSD 4.4. <code>em</code> was merged with the igb device driver and converted to the iflib framework in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>em</code> driver was originally written by Intel Corporation &lt;<a href="mailto:freebsd@intel.com">freebsd@intel.com</a>&gt;. It was merged with igb driver and converted to the iflib framework by Matthew Macy &lt;<a href="mailto:mmacy@mattmacy.io">mmacy@mattmacy.io</a>&gt; and Sean Bruno &lt;<a href="mailto:sbruno@FreeBSD.org">sbruno@FreeBSD.org</a>&gt;.</p>
