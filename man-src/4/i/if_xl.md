---
title: "if_xl(4)"
name: "if_xl"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_xl/"
description: "xl – 3Com Etherlink XL and Fast Etherlink XL Ethernet device driver"
---

<p><code>xl</code> – 3Com Etherlink XL and Fast Etherlink XL Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device xl</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_xl_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>xl</code> driver provides support for PCI Ethernet adapters and embedded controllers based on the 3Com &quot;boomerang,&quot; &quot;cyclone,&quot; &quot;hurricane&quot; and &quot;tornado&quot; bus-master Etherlink XL chips.</p>
<p>The Etherlink XL chips support built-in 10baseT, 10base2 and 10base5 transceivers as well as an MII bus for externally attached PHY transceivers. The 3c905 series typically uses a National Semiconductor NS 83840A 10/100 PHY for 10/100 Mbps support in full or half-duplex. The 3c905B adapters have built-in autonegotiation logic mapped onto the MII for compatibility with previous drivers. Fast Etherlink XL adapters such as the 3c905-TX and 3c905B-TX are capable of 10 or 100Mbps data rates in either full or half duplex and can be manually configured for any supported mode or automatically negotiate the highest possible mode with a link partner.</p>
<p>The <code>xl</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. Note that this option is only available with the 3c905 and 3c905B adapters with external PHYs or built-in autonegotiation logic. For 3c900 adapters, the driver will choose the mode specified in the EEPROM. The user can change this by adding media options to the /etc/rc.conf file.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd> 
<dt>10base5/AUI</dt> 
<dd>Enable AUI transceiver (available only on COMBO cards).</dd> 
<dt>10base2/BNC</dt> 
<dd>Enable BNC coax transceiver (available only on COMBO cards).</dd>
</dl>
<p>The <code>xl</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation.</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>Note that the 100baseTX media type is only available if supported by the adapter. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>xl</code> driver supports the following hardware:</p>

<ul> <li>3Com 3c900-TPO</li> <li>3Com 3c900-COMBO</li> <li>3Com 3c905-TX</li> <li>3Com 3c905-T4</li> <li>3Com 3c900B-TPO</li> <li>3Com 3c900B-TPC</li> <li>3Com 3c900B-FL</li> <li>3Com 3c900B-COMBO</li> <li>3Com 3c905B-T4</li> <li>3Com 3c905B-TX</li> <li>3Com 3c905B-FX</li> <li>3Com 3c905B-COMBO</li> <li>3Com 3c905C-TX</li> <li>3Com 3c980, 3c980B, and 3c980C server adapters</li> <li>3Com 3cSOHO100-TX OfficeConnect adapters</li> <li>3Com 3c450 HomeConnect adapters</li> <li>3Com 3c555, 3c556 and 3c556B mini-PCI adapters</li> <li>3Com 3C3SH573BT, 3C575TX, 3CCFE575BT, 3CXFE575BT, 3CCFE575CT, 3CXFE575CT, 3CCFEM656, 3CCFEM656B, and 3CCFEM656C, 3CXFEM656, 3CXFEM656B, and 3CXFEM656C CardBus adapters</li> <li>3Com 3c905-TX, 3c905B-TX 3c905C-TX, 3c920B-EMB, and 3c920B-EMB-WNM embedded adapters</li>
</ul>
<p>Both the 3C656 family of CardBus cards and the 3C556 family of MiniPCI cards have a built-in proprietary modem. Neither the <code>xl</code> driver nor any other FreeBSD driver supports this modem.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>xl%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>xl%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>xl%d: device timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd> 
<dt>xl%d: no memory for rx list</dt> 
<dd>The driver failed to allocate an mbuf for the receiver ring.</dd> 
<dt>xl%d: no memory for tx list</dt> 
<dd>The driver failed to allocate an mbuf for the transmitter ring when allocating a pad buffer or collapsing an mbuf chain into a cluster.</dd> 
<dt>xl%d: command never completed!</dt> 
<dd>Some commands issued to the 3c90x ASIC take time to complete: the driver is supposed to wait until the 'command in progress' bit in the status register clears before continuing. In rare instances, this bit may not clear. To avoid getting caught in an infinite wait loop, the driver only polls the bit for a finite number of times before giving up, at which point it issues this message. This message may be printed during driver initialization on slower machines. If you see this message but the driver continues to function normally, the message can probably be ignored.</dd> 
<dt>xl%d: chip is in D3 power state -- setting to D0</dt> 
<dd>This message applies only to 3c905B adapters, which support power management. Some operating systems place the 3c905B in low power mode when shutting down, and some PCI BIOSes fail to bring the chip out of this state before configuring it. The 3c905B loses all of its PCI configuration in the D3 state, so if the BIOS does not set it back to full power mode in time, it will not be able to configure it correctly. The driver tries to detect this condition and bring the adapter back to the D0 (full power) state, but this may not be enough to return the driver to a fully operational condition. If you see this message at boot time and the driver fails to attach the device as a network interface, you will have to perform second warm boot to have the device properly configured. <p>Note that this condition only occurs when warm booting from another operating system. If you power down your system prior to booting FreeBSD, the card should be configured correctly.</p> </dd> 
<dt>xl%d: WARNING: no media options bits set in the media options register!</dt> 
<dd>This warning may appear when using the driver on some Dell Latitude docking stations with built-in 3c905-TX adapters. For whatever the reason, the 'MII available' bit in the media options register on this particular equipment is not set, even though it should be (the 3c905-TX always uses an external PHY transceiver). The driver will attempt to guess the proper media type based on the PCI device ID word. The driver makes a lot of noise about this condition because the author considers it a manufacturing defect.</dd> 
<dt>xl%d: transmission error: %d</dt> 
 
<dt>xl%d: tx underrun, increasing tx start threshold to %d bytes</dt> 
<dd>This message may appear while the adapter tunes its transmission buffers under various load amounts and are mostly harmless. It is probably safe to ignore them.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), cardbus(4), miibus(4), netintro(4), ng_ether(4), pccard(4), polling(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>xl</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>xl</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p>
