---
title: "if_sk(4)"
name: "if_sk"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_sk/"
description: "sk – SysKonnect SK-984x and SK-982x PCI Gigabit Ethernet adapter driver"
---

<p><code>sk</code> – SysKonnect SK-984x and SK-982x PCI Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device sk</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_sk_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sk</code> driver provides support for the SysKonnect SK-984x and SK-982x series PCI Gigabit Ethernet adapters.</p>
<p>The SysKonnect adapters consist of two main components: the XaQti Corp. XMAC II gigabit MAC and the SysKonnect GEnesis controller ASIC. The XMAC provides the gigabit MAC and PHY support while the GEnesis provides an interface to the PCI bus, DMA support, packet buffering and arbitration. The GEnesis can control up to two XMACs simultaneously, allowing dual-port NIC configurations.</p>
<p>The SK-982x 1000baseT adapters also include a Broadcom BCM5400 1000baseTX PHY which is used in place of the XMAC's internal PHY. The Broadcom PHY is connected to the XMAC via its GMII port.</p>
<p>The <code>sk</code> driver configures dual port SysKonnect adapters such that each XMAC is treated as a separate logical network interface. Both ports can operate independently of each other and can be connected to separate networks. The SysKonnect driver software currently only uses the second port on dual port adapters for failover purposes: if the link on the primary port fails, the SysKonnect driver will automatically switch traffic onto the second port.</p>
<p>Also supported is the Marvell Semiconductor 88E100* gigabit PHY.</p>
<p>The XaQti XMAC II supports full and half duplex operation with autonegotiation. The XMAC also supports unlimited frame sizes. Support for jumbo frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit jumbo frames. Using jumbo frames can greatly improve performance for certain tasks, such as file transfers and data streaming.</p>
<p>The <code>sk</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt>1000baseTX</dt> 
<dd>Set 1000baseTX operation over twisted pair. This is only available for SK-982x series adapters with 1000baseT ports. Both <var>full-duplex</var> and <var>half-duplex</var> modes are supported.</dd> 
<dt>1000baseSX</dt> 
<dd>Set 1000Mbps (Gigabit Ethernet) operation. Both <var>full-duplex</var> and <var>half-duplex</var> modes are supported.</dd>
</dl>
<p>The <code>sk</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>sk</code> driver include:</p>

<ul> <li>3Com 3C940 single port, 1000baseT adapter</li> <li>3Com 3C2000-T single port, 1000baseT adapter</li> <li>Belkin F5D5005 single port, 1000baseT adapter</li> <li>D-Link DGE-530T single port, 1000baseT adapter</li> <li>Linksys (revision 2) single port, 1000baseT adapter</li> <li>SK-9521 SK-NET GE-T single port, 1000baseT adapter</li> <li>SK-9821 SK-NET GE-T single port, 1000baseT adapter</li> <li>SK-9822 SK-NET GE-T dual port, 1000baseT adapter</li> <li>SK-9841 SK-NET GE-LX single port, single mode fiber adapter</li> <li>SK-9842 SK-NET GE-LX dual port, single mode fiber adapter</li> <li>SK-9843 SK-NET GE-SX single port, multimode fiber adapter</li> <li>SK-9844 SK-NET GE-SX dual port, multimode fiber adapter</li> <li>SMC 9452TX single port, 1000baseT adapter</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.skc.jumbo_disable</var></dt> 
<dd>Disable jumbo frame support. Systems with less memory can set it to a non-zero value to save memory. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variable is available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable and loader(8) tunable:</p>
<dl> 
<dt><var>dev.skc.%d.int_mod</var></dt> 
<dd>This variable controls interrupt moderation. The accepted range is 10 to 10000. The default value is 100 microseconds. The interface has to be brought down and up again before a change takes effect.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>sk%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>sk%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>sk%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>sk%d: no memory for softc struct!</dt> 
<dd>The driver failed to allocate memory for per-device instance information during initialization.</dd> 
<dt>sk%d: failed to enable memory mapping!</dt> 
<dd>The driver failed to initialize PCI shared memory mapping. This might happen if the card is not in a bus-master slot.</dd> 
<dt>sk%d: no memory for jumbo buffers!</dt> 
<dd>The driver failed to allocate memory for jumbo frames during initialization.</dd> 
<dt>sk%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>XaQti XMAC II datasheet, <a href="http://people.freebsd.org/~wpaul/SysKonnect/xmacii_datasheet_rev_c_9-29.pdf">http://people.freebsd.org/~wpaul/SysKonnect/xmacii_datasheet_rev_c_9-29.pdf</a>.</cite></p>
<p><cite>SysKonnect GEnesis programming manual, <a href="http://www.syskonnect.com">http://www.syskonnect.com</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>sk</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>sk</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p>
