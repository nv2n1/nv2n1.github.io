---
title: "if_wb(4)"
name: "if_wb"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_wb/"
description: "wb – Winbond W89C840F Fast Ethernet device driver"
---

<p><code>wb</code> – Winbond W89C840F Fast Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device wb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_wb_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>wb</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>wb</code> driver provides support for PCI Ethernet adapters and embedded controllers based on the Winbond W89C840F Fast Ethernet controller chip. The 840F should not be confused with the 940F, which is an NE2000 clone and only supports 10Mbps speeds.</p>
<p>The Winbond controller uses bus master DMA and is designed to be a DEC 'tulip' workalike. It differs from the standard DEC design in several ways: the control and status registers are spaced 4 bytes apart instead of 8, and the receive filter is programmed through registers rather than by downloading a special setup frame via the transmit DMA engine. Using an external PHY, the Winbond chip supports both 10 and 100Mbps speeds in either full or half duplex.</p>
<p>The <code>wb</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. This is only supported if the PHY chip attached to the Winbond controller supports NWAY autonegotiation. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd>
</dl>
<p>The <code>wb</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>Note that the 100baseTX media type is only available if supported by the adapter. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>wb</code> driver supports Winbond W89C840F based Fast Ethernet adapters and embedded controllers including:</p>

<ul> <li>Trendware TE100-PCIE</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>wb%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>wb%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>wb%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>wb%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>wb%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd> 
<dt>wb%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to adapters which support power management. Some operating systems place the controller in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The controller loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform second warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>wb</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>wb</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p> <h2>BUGS</h2>
<p>The Winbond chip seems to behave strangely in some cases when the link partner switches modes. If for example both sides are set to 10Mbps half-duplex, and the other end is changed to 100Mbps full-duplex, the Winbond's receiver suddenly starts writing trash all over the RX descriptors. The <code>wb</code> driver handles this by forcing a reset of both the controller chip and attached PHY. This is drastic, but it appears to be the only way to recover properly from this condition.</p>
