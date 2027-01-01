---
title: "if_ed(4)"
name: "if_ed"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ed/"
description: "ed – NE-2000 and WD-80x3 Ethernet driver"
---

<p><code>ed</code> – NE-2000 and WD-80x3 Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device ed</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ed_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>ed</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>ed</code> driver provides support for 8 and 16bit Ethernet cards that are based on the National Semiconductor DS8390 and similar NICs manufactured by other companies. The <code>ed</code> driver also supports many PC Card chips which interface via MII to a PHY. Axiom's AX88790, AX88190 and AX88190A; DLink's DL10019 and DL10022; and Tamarack's TC5299J chips all support internal or external MII/PHY combinations. Realtek's PCI and ISA RTL80x9-based cards are also supported. For these chipsets, autonegotiation and status reporting are supported.</p>
<p>In addition to the standard port and IRQ specifications, the <code>ed</code> driver also supports a number of <code>flags</code> which can force 8/16bit mode, enable/disable multi-buffering, and select the default interface type (AUI/BNC, and for cards with twisted pair, AUI/10BaseT).</p>
<p>The <code>flags</code> are a bit field, and are summarized as follows:</p>
<dl> 
<dt><code>0x01</code></dt> 
<dd>Disable transceiver. On those cards which support it, this flag causes the transceiver to be disabled and the AUI connection to be used by default.</dd> 
<dt><code>0x02</code></dt> 
<dd>Force 8bit mode. This flag forces the card to 8bit mode regardless of how the card identifies itself. This may be needed for some clones which incorrectly identify themselves as 16bit, even though they only have an 8bit interface. This flag takes precedence over force 16bit mode.</dd> 
<dt><code>0x04</code></dt> 
<dd>Force 16bit mode. This flag forces the card to 16bit mode regardless of how the card identifies itself. This may be needed for some clones which incorrectly identify themselves as 8bit, even though they have a 16bit ISA interface.</dd> 
<dt><code>0x08</code></dt> 
<dd>Disable transmitter multi-buffering. This flag disables the use of multiple transmit buffers and may be necessary in rare cases where packets are sent out faster than a machine on the other end can handle (as evidenced by severe packet lossage). Some (non-FreeBSD :-)) machines have terrible Ethernet performance and simply cannot cope with 1100K+ data rates. Use of this flag also provides one more packet worth of receiver buffering, and on 8bit cards, this may help reduce receiver lossage.</dd>
</dl>
<p>When using a 3c503 card, the AUI connection may be selected by specifying the <code>link2</code> option to <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) (BNC is the default).</p> <h2>HARDWARE</h2>
<p>The <code>ed</code> driver supports the following Ethernet NICs:</p>

<ul> <li>3Com 3c503 Etherlink II (<code>options ED_3C503</code>)</li> <li>AR-P500 Ethernet</li> <li>Accton EN1644 (old model), EN1646 (old model), EN2203 (old model) (110pin) (flags 0xd00000)</li> <li>Accton EN2212/EN2216/UE2216</li> <li>Allied Telesis CentreCOM LA100-PCM_V2</li> <li>AmbiCom 10BaseT card (8002, 8002T, 8010 and 8610)</li> <li>Bay Networks NETGEAR FA410TXC Fast Ethernet</li> <li>Belkin F5D5020 PC Card Fast Ethernet</li> <li>Billionton LM5LT-10B Ethernet/Modem PC Card</li> <li>Billionton LNT-10TB, LNT-10TN Ethernet PC Card</li> <li>Bromax iPort 10/100 Ethernet PC Card</li> <li>Bromax iPort 10 Ethernet PC Card</li> <li>Buffalo LPC2-CLT, LPC3-CLT, LPC3-CLX, LPC4-TX, LPC-CTX PC Card</li> <li>Buffalo LPC-CF-CLT CF Card</li> <li>CNet BC40 adapter</li> <li>Compex Net-A adapter</li> <li>Compex RL2000</li> <li>Corega Ether PCC-T/EtherII PCC-T/FEther PCC-TXF/PCC-TXD PCC-T/Fether II TXD</li> <li>Corega LAPCCTXD (TC5299J)</li> <li>CyQ've ELA-010</li> <li>DEC EtherWorks DE305</li> <li>Danpex EN-6200P2</li> <li>D-Link DE-660, DE-660+</li> <li>D-Link IC-CARD/IC-CARD+ Ethernet</li> <li>ELECOM Laneed LD-CDL/TX, LD-CDF, LD-CDS, LD-10/100CD, LD-CDWA (DP83902A)</li> <li>Hawking PN652TX PC Card (AX88790)</li> <li>HP PC Lan+ 27247B and 27252A (<code>options ED_HPP</code>)</li> <li>IBM Creditcard Ethernet I/II</li> <li>I-O DATA ET2/T-PCI</li> <li>I-O DATA PCLATE</li> <li>Kingston KNE-PC2, CIO10T, KNE-PCM/x Ethernet</li> <li>KTI ET32P2 PCI</li> <li>Linksys EC2T/PCMPC100/PCM100, PCMLM56</li> <li>Linksys EtherFast 10/100 PC Card, Combo PCMCIA Ethernet Card (PCMPC100 V2)</li> <li>MACNICA Ethernet ME1 for JEIDA</li> <li>MELCO LGY-PCI-TR</li> <li>MELCO LPC-T/LPC2-T/LPC2-CLT/LPC2-TX/LPC3-TX/LPC3-CLX</li> <li>NDC Ethernet Instant-Link</li> <li>National Semiconductor InfoMover NE4100</li> <li>NetGear FA-410TX</li> <li>NetVin NV5000SC</li> <li>Network Everywhere Ethernet 10BaseT PC Card</li> <li>New Media LANSurfer 10+56 Ethernet/Modem</li> <li>New Media LANSurfer</li> <li>Novell NE1000/NE2000/NE2100</li> <li>PLANEX ENW-8300-T</li> <li>PLANEX FNW-3600-T</li> <li>Psion 10/100 LANGLOBAL Combine iT</li> <li>RealTek 8019</li> <li>RealTek 8029</li> <li>Relia Combo-L/M-56k PC Card</li> <li>SMC Elite 16 WD8013</li> <li>SMC Elite Ultra</li> <li>SMC WD8003E/WD8003EBT/WD8003S/WD8003SBT/WD8003W/WD8013EBT/WD8013W and clones</li> <li>SMC EZCard PC Card, 8040-TX, 8041-TX (AX88x90), 8041-TX V.2 (TC5299J)</li> <li>Socket LP-E, ES-1000 Ethernet/Serial, LP-E CF, LP-FE CF</li> <li>Surecom EtherPerfect EP-427</li> <li>Surecom NE-34</li> <li>TDK 3000/3400/5670 Fast Ethernet/Modem</li> <li>TDK LAK-CD031, Grey Cell GCS2000 Ethernet Card</li> <li>TDK DFL5610WS Ethernet/Modem PC Card</li> <li>Telecom Device SuperSocket RE450T</li> <li>Toshiba LANCT00A PC Card</li> <li>VIA VT86C926</li> <li>Winbond W89C940</li> <li>Winbond W89C940F</li>
</ul>
<p>ISA, PCI and PC Card devices are supported.</p>
<p>The <code>ed</code> driver does not support the following Ethernet NICs:</p>

<ul> <li>Mitsubishi LAN Adapter B8895</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ed%d: failed to clear shared memory at %x - check configuration.</dt> 
<dd>When the card was probed at system boot time, the <code>ed</code> driver found that it could not clear the card's shared memory. This is most commonly caused by a BIOS extension ROM being configured in the same address space as the Ethernet card's shared memory. Either find the offending card and change its BIOS ROM to be at an address that does not conflict, or change the settings in device.hints(5) that the card's shared memory is mapped at a non-conflicting address.</dd> 
<dt>ed%d: Invalid irq configuration (%d) must be 2-5 for 3c503.</dt> 
<dd>The IRQ number that was specified in the device.hints(5) file is not valid for the 3Com 3c503 card. The 3c503 can only be assigned to IRQs 2 through 5.</dd> 
<dt>ed%d: Cannot find start of RAM.</dt> 
 
<dt>ed%d: Cannot find any RAM, start : %d, x = %d.</dt> 
<dd>The probe of a Gateway card was unsuccessful in configuring the card's packet memory. This likely indicates that the card was improperly recognized as a Gateway or that the card is defective.</dd> 
<dt>ed: packets buffered, but transmitter idle.</dt> 
<dd>Indicates a logic problem in the driver. Should never happen.</dd> 
<dt>ed%d: device timeout</dt> 
<dd>Indicates that an expected transmitter interrupt did not occur. Usually caused by an interrupt conflict with another card on the ISA bus. This condition could also be caused if the kernel is configured for a different IRQ channel than the one the card is actually using. If that is the case, you will have to either reconfigure the card using a DOS utility or set the jumpers on the card appropriately.</dd> 
<dt>ed%d: NIC memory corrupt - invalid packet length %d.</dt> 
<dd>Indicates that a packet was received with a packet length that was either larger than the maximum size or smaller than the minimum size allowed by the IEEE 802.3 standard. Usually caused by a conflict with another card on the ISA bus, but in some cases may also indicate faulty cabling.</dd> 
<dt>ed%d: remote transmit DMA failed to complete.</dt> 
<dd>This indicates that a programmed I/O transfer to an NE1000 or NE2000 style card has failed to properly complete. Usually caused by the ISA bus speed being set too fast.</dd> 
<dt>ed%d: Invalid irq configuration (%ld) must be %s for %s</dt> 
<dd>Indicates the device has a different IRQ than supported or expected.</dd> 
<dt>ed%d: Cannot locate my ports!</dt> 
<dd>The device is using a different I/O port than the driver knows about.</dd> 
<dt>ed%d: Cannot extract MAC address</dt> 
<dd>Attempts to get the MAC address failed.</dd> 
<dt>ed%d: Missing mii!</dt> 
<dd>Probing for an MII bus has failed. This indicates a coding error in the PC Card attachment, because a PHY is required for the chips that generate this error message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), device.hints(5), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ed</code> device driver first appeared in FreeBSD 1.0.</p> <h2>AUTHORS</h2>
<p>The <code>ed</code> device driver and this manual page were written by David Greenman.</p> <h2>CAVEATS</h2>
<p>Early revision DS8390 chips have problems. They lock up whenever the receive ring-buffer overflows. They occasionally switch the byte order of the length field in the packet ring header (several different causes of this related to an off-by-one byte alignment) - resulting in &quot;<code>NIC memory corrupt - invalid packet length</code>&quot; messages. The card is reset whenever these problems occur, but otherwise there is no problem with recovering from these conditions.</p>
<p>The NIC memory access to 3Com and Novell cards is much slower than it is on WD/SMC cards; it is less than 1MB/second on 8bit boards and less than 2MB/second on the 16bit cards. This can lead to ring-buffer overruns resulting in dropped packets during heavy network traffic.</p>
<p>The Mitsubishi B8895 PC Card uses a DP83902, but its ASIC part is undocumented. Neither the NE2000 nor the WD83x0 drivers work with this card.</p> <h2>BUGS</h2>
<p>The <code>ed</code> driver is a bit too aggressive about resetting the card whenever any bad packets are received. As a result, it may throw out some good packets which have been received but not yet transferred from the card to main memory.</p>
<p>The <code>ed</code> driver is slow by today's standards.</p>
<p>PC Card attachment supports the D-Link DMF650TX LAN/Modem card's Ethernet port only at this time.</p>
<p>Some devices supported by <code>ed</code> do not generate the link state change events used by devd(8) to start <a href="/docs/linux/man/8-dhclient/">dhclient</a>(8). If you have problems with <a href="/docs/linux/man/8-dhclient/">dhclient</a>(8) not starting and the device is always attached to the network it may be possible to work around this by changing “<code>DHCP</code>” to “<code>SYNCDHCP</code>” in the <var>ifconfig_ed0</var> entry in /etc/rc.conf.</p>
