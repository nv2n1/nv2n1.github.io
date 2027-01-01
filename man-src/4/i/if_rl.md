---
title: "if_rl(4)"
name: "if_rl"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_rl/"
description: "rl – RealTek 8129/8139 Fast Ethernet device driver"
---

<p><code>rl</code> – RealTek 8129/8139 Fast Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device rl</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_rl_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>rl</code> driver provides support for PCI Ethernet adapters and embedded controllers based on the RealTek 8129 and 8139 Fast Ethernet controller chips.</p>
<p>The RealTek 8129/8139 series controllers use bus master DMA but do not use a descriptor-based data transfer mechanism. The receiver uses a single fixed size ring buffer from which packets must be copied into mbufs. For transmission, there are only four outbound packet address registers which require all outgoing packets to be stored as contiguous buffers. Furthermore, outbound packet buffers must be longword aligned or else transmission will fail.</p>
<p>The 8129 differs from the 8139 in that the 8139 has an internal PHY which is controlled through special direct access registers whereas the 8129 uses an external PHY via an MII bus. The 8139 supports both 10 and 100Mbps speeds in either full or half duplex. The 8129 can support the same speeds and modes given an appropriate PHY chip.</p>
<p>Note: support for the 8139C+ chip is provided by the re(4) driver.</p>
<p>The <code>rl</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. This is only supported if the PHY chip attached to the RealTek controller supports NWAY autonegotiation. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd>
</dl>
<p>The <code>rl</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>Note that the 100baseTX media type is only available if supported by the adapter. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>rl</code> driver include:</p>

<ul> <li>Accton “Cheetah” EN1207D (MPX 5030/5038; RealTek 8139 clone)</li> <li>Allied Telesyn AT2550</li> <li>Allied Telesyn AT2500TX</li> <li>Belkin F5D5000</li> <li>BUFFALO (Melco INC.) LPC-CB-CLX (CardBus)</li> <li>Compaq HNE-300</li> <li>CompUSA no-name 10/100 PCI Ethernet NIC</li> <li>Corega FEther CB-TXD</li> <li>Corega FEtherII CB-TXD</li> <li>D-Link DFE-520TX (rev. C1)</li> <li>D-Link DFE-528TX</li> <li>D-Link DFE-530TX+</li> <li>D-Link DFE-538TX</li> <li>D-Link DFE-690TXD</li> <li>Edimax EP-4103DL CardBus</li> <li>Encore ENL832-TX 10/100 M PCI</li> <li>Farallon NetLINE 10/100 PCI</li> <li>Genius GF100TXR</li> <li>GigaFast Ethernet EE100-AXP</li> <li>KTX-9130TX 10/100 Fast Ethernet</li> <li>LevelOne FPC-0106TX</li> <li>Longshine LCS-8038TX-R</li> <li>NDC Communications NE100TX-E</li> <li>Netronix Inc. EA-1210 NetEther 10/100</li> <li>Nortel Networks 10/100BaseTX</li> <li>OvisLink LEF-8129TX</li> <li>OvisLink LEF-8139TX</li> <li>Peppercon AG ROL-F</li> <li>Planex FNW-3603-TX</li> <li>Planex FNW-3800-TX</li> <li>SMC EZ Card 10/100 PCI 1211-TX</li> <li>SOHO (PRAGMATIC) UE-1211C</li>
</ul> <h2>LOADER TUNABLES</h2>
<dl> 
<dt><var>dev.rl.%unit.prefer_iomap</var></dt> 
<dd>This tunable controls which register mapping should be used on the specified device. A non-zero value enables I/O space register mapping. For controllers that have no I/O space register mapping this tunable should be set to 0 to use memory space register mapping. The default value is 1 to use I/O space register mapping.</dd> 
<dt><var>dev.rl.%unit.twister_enable</var></dt> 
<dd>Non-zero value enables the long cable tuning on the specified device. Disabled by default.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>rl%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>rl%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>rl%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>rl%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>rl%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd> 
<dt>rl%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to adapters which support power management. Some operating systems place the controller in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The controller loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform second warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite><i>The RealTek 8129, 8139 and 8139C+ datasheets</i>, <a href="http://www.realtek.com.tw">http://www.realtek.com.tw</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>rl</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>rl</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p> <h2>BUGS</h2>
<p>Since outbound packets must be longword aligned, the transmit routine has to copy an unaligned packet into an mbuf cluster buffer before transmission. The driver abuses the fact that the cluster buffer pool is allocated at system startup time in a contiguous region starting at a page boundary. Since cluster buffers are 2048 bytes, they are longword aligned by definition. The driver probably should not be depending on this characteristic.</p>
<p>The RealTek data sheets are of especially poor quality, and there is a lot of information missing particularly concerning the receiver operation. One particularly important fact that the data sheets fail to mention relates to the way in which the chip fills in the receive buffer. When an interrupt is posted to signal that a frame has been received, it is possible that another frame might be in the process of being copied into the receive buffer while the driver is busy handling the first one. If the driver manages to finish processing the first frame before the chip is done DMAing the rest of the next frame, the driver may attempt to process the next frame in the buffer before the chip has had a chance to finish DMAing all of it.</p>
<p>The driver can check for an incomplete frame by inspecting the frame length in the header preceding the actual packet data: an incomplete frame will have the magic length of 0xFFF0. When the driver encounters this value, it knows that it has finished processing all currently available packets. Neither this magic value nor its significance are documented anywhere in the RealTek data sheets.</p>
