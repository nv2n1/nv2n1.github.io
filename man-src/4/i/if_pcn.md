---
title: "if_pcn(4)"
name: "if_pcn"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_pcn/"
description: "pcn – AMD PCnet/PCI Fast Ethernet device driver"
---

<p><code>pcn</code> – AMD PCnet/PCI Fast Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device pcn</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_pcn_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>pcn</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>pcn</code> driver provides support for PCI Ethernet adapters and embedded controllers based on the AMD PCnet/FAST, PCnet/FAST+, PCnet/FAST III, PCnet/PRO and PCnet/Home Ethernet controller chips. Supported NIC's include the Allied Telesyn AT-2700 family.</p>
<p>The PCnet/PCI chips include a 100Mbps Ethernet MAC and support both a serial and MII-compliant transceiver interface. They use a bus master DMA and a scatter/gather descriptor scheme. The AMD chips provide a mechanism for zero-copy receive, providing good performance in server environments. Receive address filtering is provided using a single perfect filter entry for the station address and a 64-bit multicast hash table.</p>
<p>The <code>pcn</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either ‘full-duplex’ or ‘half-duplex’ modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) <code>mediaopt</code> option can also be used to select either ‘full-duplex’ or ‘half-duplex’ modes.</dd>
</dl>
<p>The <code>pcn</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>pcn</code> driver supports adapters and embedded controllers based on the AMD PCnet/FAST, PCnet/FAST+, PCnet/FAST III, PCnet/PRO and PCnet/Home Fast Ethernet chips:</p>

<ul> <li>AMD Am79C971 PCnet-FAST</li> <li>AMD Am79C972 PCnet-FAST+</li> <li>AMD Am79C973/Am79C975 PCnet-FAST III</li> <li>AMD Am79C976 PCnet-PRO</li> <li>AMD Am79C978 PCnet-Home</li> <li>Allied-Telesis LA-PCI</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>pcn%d: couldn't map ports/memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>pcn%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>pcn%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (e.g. a cable fault).</dd> 
<dt>pcn%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>pcn%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd> 
<dt>pcn%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to adapters which support power management. Some operating systems place the controller in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The controller loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform a warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>AMD PCnet/FAST, PCnet/FAST+ and PCnet/Home datasheets, <a href="http://www.amd.com">http://www.amd.com</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>pcn</code> device driver first appeared in FreeBSD 4.3.</p> <h2>AUTHORS</h2>
<p>The <code>pcn</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@osd.bsdi.com">wpaul@osd.bsdi.com</a>&gt;.</p>
