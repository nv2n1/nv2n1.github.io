---
title: "if_vr(4)"
name: "if_vr"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vr/"
description: "vr – VIA Technologies Rhine I/II/III Ethernet device driver"
---

<p><code>vr</code> – VIA Technologies Rhine I/II/III Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device vr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_vr_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vr</code> driver provides support for PCI Ethernet adapters and embedded controllers based on the VIA Technologies VT3043 Rhine I, VT86C100A Rhine II, and VT6105/VT6105M Rhine III Fast Ethernet controller chips.</p>
<p>The VIA Rhine chips use bus master DMA and have a descriptor layout designed to resemble that of the DEC 21x4x “tulip” chips. The register layout is different however and the receive filter in the Rhine chips is much simpler and is programmed through registers rather than by downloading a special setup frame through the transmit DMA engine. Transmit and receive DMA buffers must be longword aligned. The Rhine chips are meant to be interfaced with external physical layer devices via an MII bus. They support both 10 and 100Mbps speeds in either full or half duplex.</p>
<p>The <code>vr</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd>
</dl>
<p>The <code>vr</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>Note that the 100baseTX media type is only available if supported by the adapter. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>vr</code> driver supports VIA Technologies Rhine I, Rhine II, and Rhine III based Fast Ethernet adapters including:</p>

<ul> <li>AOpen/Acer ALN-320</li> <li>D-Link DFE520-TX</li> <li>D-Link DFE530-TX</li> <li>Hawking Technologies PN102TX</li> <li>Soekris Engineering net5501</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables:</p>
<dl> 
<dt><var>dev.vr.%d.stats</var></dt> 
<dd>Display lots of useful MAC counters maintained in the driver.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>vr%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>vr%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>vr%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>vr%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>vr%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd> 
<dt>vr%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to adapters which support power management. Some operating systems place the controller in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The controller loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform second warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>The VIA Technologies VT86C100A data sheet, <a href="http://www.via.com.tw">http://www.via.com.tw</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>vr</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>vr</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>vr</code> driver always copies transmit mbuf chains into longword-aligned buffers prior to transmission in order to pacify the Rhine chips. If buffers are not aligned correctly, the chip will round the supplied buffer address and begin DMAing from the wrong location. This buffer copying impairs transmit performance on slower systems but cannot be avoided. On faster machines (e.g. a Pentium II), the performance impact is much less noticeable.</p>
