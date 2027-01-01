---
title: "if_aue(4)"
name: "if_aue"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_aue/"
description: "aue – ADMtek AN986 Pegasus USB Ethernet driver"
---

<p><code>aue</code> – ADMtek AN986 Pegasus USB Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device aue</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_aue_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>aue</code> driver provides support for USB Ethernet adapters based on the ADMtek AN986 Pegasus chipset.</p>
<p>The LinkSys USB10T adapters that contain the AN986 Pegasus chipset will operate at 100Base-TX and full-duplex.</p>
<p>The Pegasus contains a 10/100 Ethernet MAC with MII interface and is designed to work with both Ethernet and HomePNA transceivers. Although designed to interface with 100Mbps peripherals, the existing USB standard specifies a maximum transfer speed of 12Mbps. Users should therefore not expect to actually achieve 100Mbps speeds with these devices.</p>
<p>The Pegasus supports a 64-bit multicast hash table, single perfect filter entry for the station address and promiscuous mode. Packets are received and transmitted over separate USB bulk transfer endpoints.</p>
<p>The <code>aue</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to enable <var>full-duplex</var> operation. Not specifying <var>full duplex</var> implies <var>half-duplex</var> mode.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to enable <var>full-duplex</var> operation. Not specifying <var>full duplex</var> implies <var>half-duplex</var> mode.</dd>
</dl>
<p>The <code>aue</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation. The interface will operate in half duplex mode if this media option is not specified.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>aue</code> driver include:</p>

<ul> <li>Abocom UFE1000, DSB650TX_NA</li> <li>Accton USB320-EC, SpeedStream</li> <li>ADMtek AN986, AN8511</li> <li>Billionton USB100, USB100LP, USB100EL, USBE100</li> <li>Corega Ether FEther USB-T, FEther USB-TX, FEther USB-TXS</li> <li>D-Link DSB-650, DSB-650TX, DSB-650TX-PNA</li> <li>Elecom LD-USBL/TX</li> <li>Elsa Microlink USB2Ethernet</li> <li>HP hn210e</li> <li>I-O Data USB ETTX</li> <li>Kingston KNU101TX</li> <li>LinkSys USB10T adapters that contain the AN986 Pegasus chipset, USB10TA, USB10TX, USB100TX, USB100H1</li> <li>MELCO LUA-TX, LUA2-TX</li> <li>Netgear FA101</li> <li>Planex UE-200TX</li> <li>Sandberg USB to Network Link (model number 133-06)</li> <li>Siemens Speedstream</li> <li>SmartBridges smartNIC</li> <li>SMC 2202USB</li> <li>SOHOware NUB100</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>aue%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, however the device failed to acknowledge the transmission before a timeout expired.</dd> 
<dt>aue%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>ADMtek AN986 data sheet, <a href="http://www.admtek.com.tw">http://www.admtek.com.tw</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>aue</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>aue</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ee.columbia.edu">wpaul@ee.columbia.edu</a>&gt;.</p>
