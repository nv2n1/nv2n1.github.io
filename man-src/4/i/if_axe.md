---
title: "if_axe(4)"
name: "if_axe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_axe/"
description: "axe – ASIX Electronics AX88x7x/760 USB Ethernet driver"
---

<p><code>axe</code> – ASIX Electronics AX88x7x/760 USB Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device usb device miibus device uether device axe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_axe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>axe</code> driver provides support for USB Ethernet adapters based on the ASIX Electronics AX88172, AX88178, AX88772, AX88772A, AX88772B and AX88760 USB 2.0 chipsets.</p>
<p>The AX88172, AX88772, AX88772A, AX88772B and AX88760 contain a 10/100 Ethernet MAC with MII interface and are designed to work with both Ethernet and HomePNA transceivers. The AX88178 has a 10/100/1000 Ethernet MAC with GMII/RGMII interface for interfacing with Gigabit Ethernet PHY.</p>
<p>These devices will operate with both USB 1.x and USB 2.0 controllers, however performance with 1.x controllers will be limited since the USB 1.x standard specifies a maximum transfer speed of 12Mbps. Users with USB 1.x controllers should therefore not expect to actually achieve 100Mbps speeds with these devices.</p>
<p>All chipsets support a 64-bit multicast hash table, single perfect filter entry for the station address, all-multicast mode and promiscuous mode. Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>The <code>axe</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd> 
<dt><code>1000baseT</code></dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation (AX88178 only). The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either <code>full-duplex</code> or <code>half-duplex</code> modes.</dd>
</dl>
<p>The <code>axe</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>axe</code> driver supports ASIX Electronics AX88172/AX88178/AX88772/AX88772A/AX88772B/AX88760 based USB Ethernet adapters including:</p>
<p>AX88172:</p>
<ul> <li>AboCom UF200</li> <li>Acer Communications EP1427X2</li> <li>ASIX AX88172</li> <li>ATen UC210T</li> <li>Billionton SnapPort</li> <li>Billionton USB2AR</li> <li>Buffalo (Melco Inc.) LUA-U2-KTX</li> <li>Corega USB2_TX</li> <li>D-Link DUBE100</li> <li>Goodway GWUSB2E</li> <li>JVC MP_PRX1</li> <li>LinkSys USB200M</li> <li>Netgear FA120</li> <li>Sitecom LN-029</li> <li>System TALKS Inc. SGC-X2UL</li>
</ul>
<p>AX88178:</p>
<ul> <li>ASIX AX88178</li> <li>Belkin F5D5055</li> <li>Logitec LAN-GTJ/U2A</li> <li>Buffalo (Melco Inc.) LUA3-U2-AGT</li> <li>Planex Communications GU1000T</li> <li>Sitecom Europe LN-028</li>
</ul>
<p>AX88772:</p>
<ul> <li>ASIX AX88772</li> <li>Buffalo (Melco Inc.) LUA3-U2-ATX</li> <li>D-Link DUBE100B1</li> <li>Planex UE-200TX-G</li> <li>Planex UE-200TX-G2</li>
</ul>
<p>AX88772A:</p>
<ul> <li>ASIX AX88772A</li> <li>Cisco-Linksys USB200Mv2</li>
</ul>
<p>AX88772B:</p>
<ul> <li>ASIX AX88772B</li> <li>Lenovo USB 2.0 Ethernet</li>
</ul>
<p>AX88760:</p>
<ul> <li>ASIX AX88760</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>axe%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd> 
<dt>axe%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), rgephy(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>ASIX AX88x7x and AX88760 data sheets, <a href="http://www.asix.com.tw">http://www.asix.com.tw</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>axe</code> device driver first appeared in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>axe</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@windriver.com">wpaul@windriver.com</a>&gt;.</p>
