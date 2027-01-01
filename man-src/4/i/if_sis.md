---
title: "if_sis(4)"
name: "if_sis"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_sis/"
description: "sis – SiS 900, SiS 7016 and NS DP83815/DP83816 Fast Ethernet device driver"
---

<p><code>sis</code> – SiS 900, SiS 7016 and NS DP83815/DP83816 Fast Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device sis</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_sis_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sis</code> driver provides support for PCI Ethernet adapters and embedded controllers based on the Silicon Integrated Systems SiS 900 and SiS 7016 Fast Ethernet controller chips.</p>
<p>This driver also supports adapters based on the National Semiconductor DP83815 (MacPhyter) and DP83816 PCI Ethernet controller chip.</p>
<p>The SiS 900 is a 100Mbps Ethernet MAC and MII-compliant transceiver in a single package. It uses a bus master DMA and a scatter/gather descriptor scheme. The SiS 7016 is similar to the SiS 900 except that it has no internal PHY, requiring instead an external transceiver to be attached to its MII interface. The SiS 900 and SiS 7016 both have a 128-bit multicast hash filter and a single perfect filter entry for the station address.</p>
<p>The NS DP83815 is also a 100Mbps Ethernet MAC with integrated PHY. The NatSemi chip and the SiS 900 share many of the same features and a fairly similar programming interface, hence both chips are supported by the same driver.</p>
<p>The <code>sis</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either ‘full-duplex’ or ‘half-duplex’ modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either ‘full-duplex’ or ‘half-duplex’ modes.</dd>
</dl>
<p>The <code>sis</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>sis</code> driver supports Silicon Integrated Systems SiS 900 and SiS 7016 based Fast Ethernet adapters and embedded controllers, as well as Fast Ethernet adapters based on the National Semiconductor DP83815 (MacPhyter) and DP83816 chips. Supported adapters include:</p>

<ul> <li>@Nifty FNECHARD IFC USUP-TX</li> <li>MELCO LGY-PCI-TXC</li> <li>Netgear FA311-TX (DP83815)</li> <li>Netgear FA312-TX (DP83815)</li> <li>SiS 630, 635, and 735 motherboard chipsets</li> <li>Soekris Engineering net45xx, net48xx, lan1621, and lan1641</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variable is available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable and loader(8) tunable:</p>
<dl> 
<dt><var>dev.sis.%unit.manual_pad</var></dt> 
<dd>This variable controls how to pad short frames for DP83815/DP83816 controllers on the specified device. DP83815/DP83816 controllers are known to pad 0xFF for short frames which is violation of RFC 1042. Set this variable to a non-zero value to let driver manually pad each short frame with zeros at the cost of extra CPU cycles. The default value is 0 to let hardware perform automatic padding.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>sis%d: couldn't map ports/memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>sis%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>sis%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (e.g. a cable fault).</dd> 
<dt>sis%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>sis%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd> 
<dt>sis%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to adapters which support power management. Some operating systems place the controller in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The controller loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform a warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>SiS 900 and SiS 7016 datasheets, <a href="http://www.sis.com.tw">http://www.sis.com.tw</a>.</cite></p>
<p><cite>NatSemi DP83815 datasheet, <a href="http://www.national.com">http://www.national.com</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>sis</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>sis</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ee.columbia.edu">wpaul@ee.columbia.edu</a>&gt;.</p>
