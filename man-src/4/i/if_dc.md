---
title: "if_dc(4)"
name: "if_dc"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_dc/"
description: "dc – DEC/Intel 21143 and clone 10/100 Ethernet driver"
---

<p><code>dc</code> – DEC/Intel 21143 and clone 10/100 Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device dc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_dc_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>dc</code> driver provides support for several PCI Fast Ethernet adapters and embedded controllers based on the DEC/Intel 21143 chipset and clones.</p>
<p>All of supported chipsets have the same general register layout, DMA descriptor format and method of operation. All of the clone chips are based on the 21143 design with various modifications. The 21143 itself has support for 10baseT, BNC, AUI, MII and symbol media attachments, 10 and 100Mbps speeds in full or half duplex, built in NWAY autonegotiation and wake on LAN. The 21143 also offers several receive filter programming options including perfect filtering, inverse perfect filtering and hash table filtering.</p>
<p>Some clone chips duplicate the 21143 fairly closely while others only maintain superficial similarities. Some support only MII media attachments. Others use different receiver filter programming mechanisms. At least one supports only chained DMA descriptors (most support both chained descriptors and contiguously allocated fixed size rings). Some chips (especially the PNIC) also have peculiar bugs. The <code>dc</code> driver does its best to provide generalized support for all of these chipsets in order to keep special case code to a minimum.</p>
<p>These chips are used by many vendors which makes it difficult to provide a complete list of all supported cards.</p>
<p>The <code>dc</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file. <p>Note: the built-in NWAY autonegotiation on the original PNIC 82c168 chip is horribly broken and is not supported by the <code>dc</code> driver at this time (see the BUGS section for details). The original 82c168 appears on very early revisions of the LinkSys LNE100TX and Matrox FastNIC.</p> </dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation. The <code>mediaopt</code> option can also be used to enable <code>full-duplex</code> operation. Not specifying <code>full-duplex</code> implies <code>half-duplex</code> mode.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <code>mediaopt</code> option can also be used to enable <code>full-duplex</code> operation. Not specifying <code>full-duplex</code> implies <code>half-duplex</code> mode.</dd>
</dl>
<p>The <code>dc</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation. The interface will operate in half duplex mode if this media option is not specified.</dd>
</dl>
<p>Note that the 100baseTX media type may not be available on certain Intel 21143 adapters which support 10Mbps media attachments only. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>dc</code> driver provides support for the following chipsets:</p>

<ul> <li>DEC/Intel 21143</li> <li>ADMtek AL981 Comet, AN985 Centaur, ADM9511 Centaur II and ADM9513 Centaur II</li> <li>ALi/ULi M5261 and M5263</li> <li>ASIX Electronics AX88140A and AX88141</li> <li>Conexant LANfinity RS7112 (miniPCI)</li> <li>Davicom DM9009, DM9100, DM9102 and DM9102A</li> <li>Lite-On 82c168 and 82c169 PNIC</li> <li>Lite-On/Macronix 82c115 PNIC II</li> <li>Macronix 98713, 98713A, 98715, 98715A, 98715AEC-C, 98725, 98727 and 98732</li> <li>Xircom X3201 (cardbus only)</li>
</ul>
<p>The following NICs are known to work with the <code>dc</code> driver at this time:</p>

<ul> <li>3Com OfficeConnect 10/100B (ADMtek AN985 Centaur-P)</li> <li>Abocom FE2500</li> <li>Accton EN1217 (98715A)</li> <li>Accton EN2242 MiniPCI</li> <li>Adico AE310TX (98715A)</li> <li>Alfa Inc GFC2204 (ASIX AX88140A)</li> <li>Built in 10Mbps only Ethernet on Compaq Presario 7900 series desktops (21143, non-MII)</li> <li>Built in Sun DMFE 10/100 Mbps Ethernet on Sun Netra X1 and Sun Fire V100 (DM9102A, MII)</li> <li>Built in Ethernet on LinkSys EtherFast 10/100 Instant GigaDrive (DM9102, MII)</li> <li>CNet Pro110B (ASIX AX88140A)</li> <li>CNet Pro120A (98715A or 98713A) and CNet Pro120B (98715)</li> <li>Compex RL100-TX (98713 or 98713A)</li> <li>D-Link DFE-570TX (21143, MII, quad port)</li> <li>Digital DE500-BA 10/100 (21143, non-MII)</li> <li>ELECOM Laneed LD-CBL/TXA (ADMtek AN985)</li> <li>Hawking CB102 CardBus</li> <li>IBM EtherJet Cardbus Adapter</li> <li>Intel PRO/100 Mobile Cardbus (versions that use the X3201 chipset)</li> <li>Jaton XpressNet (Davicom DM9102)</li> <li>Kingston KNE100TX (21143, MII)</li> <li>Kingston KNE110TX (PNIC 82c169)</li> <li>LinkSys LNE100TX (PNIC 82c168, 82c169)</li> <li>LinkSys LNE100TX v2.0 (PNIC II 82c115)</li> <li>LinkSys LNE100TX v4.0/4.1 (ADMtek AN985 Centaur-P)</li> <li>Matrox FastNIC 10/100 (PNIC 82c168, 82c169)</li> <li>Melco LGY-PCI-TXL</li> <li>Microsoft MN-120 10/100 CardBus (ADMTek Centaur-C)</li> <li>Microsoft MN-130 10/100 PCI (ADMTek Centaur-P)</li> <li>NDC SOHOware SFA110A (98713A)</li> <li>NDC SOHOware SFA110A Rev B4 (98715AEC-C)</li> <li>NetGear FA310-TX Rev. D1, D2 or D3 (PNIC 82c169)</li> <li>Netgear FA511</li> <li>PlaneX FNW-3602-T (ADMtek AN985)</li> <li>SMC EZ Card 10/100 1233A-TX (ADMtek AN985)</li> <li>SVEC PN102-TX (98713)</li> <li>Xircom Cardbus Realport</li> <li>Xircom Cardbus Ethernet 10/100</li> <li>Xircom Cardbus Ethernet II 10/100</li>
</ul> <h2>NOTES</h2>
<p>On sparc64 the <code>dc</code> driver respects the <var>local-mac-address?</var> system configuration variable for the built in Sun DMFE 10/100 Mbps Ethernet interfaces on Sun Netra X1 and Sun Fire V100. This system configuration variable can be set in the Open Firmware boot monitor using the <code>setenv</code> command or by eeprom(8). If set to “<code>false</code>” (the default), the <code>dc</code> driver will use the system's default MAC address for both of the built in devices. If set to “<code>true</code>”, the unique MAC address of each interface is used rather than the system's default MAC address.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>dc%d: couldn't map ports/memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>dc%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>dc%d: watchdog timeout</dt> 
<dd>A packet was queued for transmission and a transmit command was issued, but the device failed to acknowledge the transmission before a timeout expired. This can happen if the device is unable to deliver interrupts for some reason, of if there is a problem with the network connection (cable or network equipment) that results in a loss of link.</dd> 
<dt>dc%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>dc%d: TX underrun -- increasing TX threshold</dt> 
<dd>The device generated a transmit underrun error while attempting to DMA and transmit a packet. This happens if the host is not able to DMA the packet data into the NIC's FIFO fast enough. The driver will dynamically increase the transmit start threshold so that more data must be DMAed into the FIFO before the NIC will start transmitting it onto the wire.</dd> 
<dt>dc%d: TX underrun -- using store and forward mode</dt> 
<dd>The device continued to generate transmit underruns even after all possible transmit start threshold settings had been tried, so the driver programmed the chip for store and forward mode. In this mode, the NIC will not begin transmission until the entire packet has been transferred into its FIFO memory.</dd> 
<dt>dc%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to adapters which support power management. Some operating systems place the controller in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The controller loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform a second warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), eeprom(8), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>ADMtek AL981, AL983 and AL985 data sheets, <a href="http://www.admtek.com.tw">http://www.admtek.com.tw</a>.</cite></p>
<p><cite>ASIX Electronics AX88140A and AX88141 data sheets, <a href="http://www.asix.com.tw">http://www.asix.com.tw</a>.</cite></p>
<p><cite>Davicom DM9102 data sheet, <a href="http://www.davicom.com.tw/userfile/24247/DM9102H-DS-F01-021508.pdf">http://www.davicom.com.tw/userfile/24247/DM9102H-DS-F01-021508.pdf</a>.</cite></p>
<p><cite>Intel 21143 Hardware Reference Manual, <a href="http://developer.intel.com">http://developer.intel.com</a>.</cite></p>
<p><cite>Macronix 98713/A, 98715/A and 98725 data sheets, <a href="http://www.macronix.com">http://www.macronix.com</a>.</cite></p>
<p><cite>Macronix 98713/A and 98715/A app notes, <a href="http://www.macronix.com">http://www.macronix.com</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>dc</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>dc</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ee.columbia.edu">wpaul@ee.columbia.edu</a>&gt;.</p> <h2>BUGS</h2>
<p>The Macronix application notes claim that in order to put the chips in normal operation, the driver must write a certain magic number into the CSR16 register. The numbers are documented in the app notes, but the exact meaning of the bits is not.</p>
<p>The 98713A seems to have a problem with 10Mbps full duplex mode. The transmitter works but the receiver tends to produce many unexplained errors leading to very poor overall performance. The 98715A does not exhibit this problem. All other modes on the 98713A seem to work correctly.</p>
<p>The original 82c168 PNIC chip has built in NWAY support which is used on certain early LinkSys LNE100TX and Matrox FastNIC cards, however it is horribly broken and difficult to use reliably. Consequently, autonegotiation is not currently supported for this chipset: the driver defaults the NIC to 10baseT half duplex, and it is up to the operator to manually select a different mode if necessary. (Later cards use an external MII transceiver to implement NWAY autonegotiation and work correctly.)</p>
<p>The <code>dc</code> driver programs 82c168 and 82c169 PNIC chips to use the store and forward setting for the transmit start threshold by default. This is to work around problems with some NIC/PCI bus combinations where the PNIC can transmit corrupt frames when operating at 100Mbps, probably due to PCI DMA burst transfer errors.</p>
<p>The 82c168 and 82c169 PNIC chips also have a receiver bug that sometimes manifests during periods of heavy receive and transmit activity, where the chip will improperly DMA received frames to the host. The chips appear to upload several kilobytes of garbage data along with the received frame data, dirtying several RX buffers instead of just the expected one. The <code>dc</code> driver detects this condition and will salvage the frame; however, it incurs a serious performance penalty in the process.</p>
<p>The PNIC chips also sometimes generate a transmit underrun error when the driver attempts to download the receiver filter setup frame, which can result in the receive filter being incorrectly programmed. The <code>dc</code> driver will watch for this condition and requeue the setup frame until it is transferred successfully.</p>
<p>The ADMtek AL981 chip (and possibly the AN985 as well) has been observed to sometimes wedge on transmit: this appears to happen when the driver queues a sequence of frames which cause it to wrap from the end of the transmit descriptor ring back to the beginning. The <code>dc</code> driver attempts to avoid this condition by not queuing any frames past the end of the transmit ring during a single invocation of the <code>dc_start</code>() routine. This workaround has a negligible impact on transmit performance.</p>
