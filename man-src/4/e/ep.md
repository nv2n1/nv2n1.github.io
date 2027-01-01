---
title: "ep(4)"
name: "ep"
section: "4"
letter: "e"
url: "/docs/linux/man/4-ep/"
description: "ep – Ethernet driver for 3Com Etherlink III (3c5x9) interfaces"
---

<p><code>ep</code> – Ethernet driver for 3Com Etherlink III (3c5x9) interfaces</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ep</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ep_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>ep</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>ep</code> device driver supports network adapters based on the 3Com 3C5x9 Etherlink III Parallel Tasking chipset.</p>
<p>Various models of these cards come with a different assortment of connectors:</p>
<dl> 
<dt>AUI/DIX</dt> 
<dd>Standard 15 pin connector, also known as 10base5 (thick-net)</dd> 
<dt>10Base2</dt> 
<dd>BNC, also known as thin-net</dd> 
<dt>10BaseT</dt> 
<dd>UTP, also known as twisted pair</dd>
</dl>
<p>The default port to use is the port that has been selected with the setup utility. To override this, use the following media options with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) or in your /etc/rc.conf file.</p>
<dl> 
<dt>10base5/AUI</dt> 
<dd>Use the AUI port.</dd> 
<dt>10base2/BNC</dt> 
<dd>Use the BNC port.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Use the UTP port.</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>ep</code> driver supports Ethernet adapters based on the 3Com 3C5x9 Etherlink III Parallel Tasking chipset, including:</p>

<ul> <li>3Com 3C1 CF</li> <li>3Com 3C509-TP, 3C509-BNC, 3C509-Combo, 3C509-TPO, 3C509-TPC ISA</li> <li>3Com 3C509B-TP, 3C509B-BNC, 3C509B-Combo, 3C509B-TPO, 3C509B-TPC ISA</li> <li>3Com 3C562/3C563 PCMCIA</li> <li>3Com 3C574, 3C574TX, 3C574-TX, 3CCFE574BT, 3CXFE574BT, 3C3FE574BT PCMCIA</li> <li>3Com 3C589, 3C589B, 3C589C, 3C589D, 3CXE589DT PCMCIA</li> <li>3Com 3CCFEM556B, 3CCFEM556BI PCMCIA</li> <li>3Com 3CXE589EC, 3CCE589EC, 3CXE589ET, 3CCE589ET PCMCIA</li> <li>3Com Megahertz 3CCEM556, 3CXEM556, 3CCEM556B, 3CXEM556B, 3C3FEM556C PCMCIA</li> <li>3Com OfficeConnect 3CXSH572BT, 3CCSH572BT PCMCIA</li> <li>Farallon EtherWave and EtherMac PC Card (P/n 595/895 with BLUE arrow)</li>
</ul> <h2>NOTES</h2>
<p>The 3c509 card has no jumpers to set the address. 3Com supplies software to set the address of the card in software. To find the card on the ISA bus, the kernel performs a complex scan operation at IO address 0x110. Beware! Avoid placing other cards at that address!</p>
<p>Furthermore, the 3c509 should not be configured in EISA mode.</p>
<p>Cards in PnP mode may conflict with other resources in the system. Ensure your BIOS is configured correctly to exclude resources used by the 3c509, especially IRQs, to avoid unpredictable behavior.</p>
<p>Many different companies sold the 3Com PC Cards under their own private label. These cards also work.</p>
<p>The Farallon EtherWave and EtherMac card came in two varieties. The <code>ep</code> driver supports the 595 and 895 cards. These cards have the blue arrow on the front along with a 3Com logo. The Farallon 595a cards, which have a red arrow on the front, are also called EtherWave and EtherMac. They are supported by the sn(4) driver.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ep0: reset (status: %x)</dt> 
<dd>The driver has encountered a FIFO underrun or overrun. The driver will reset the card and the packet will be lost. This is not fatal.</dd> 
<dt>ep0: eeprom failed to come ready</dt> 
<dd>The eeprom failed to come ready. This probably means the card is wedged.</dd> 
<dt>ep0: 3c509 in test mode. Erase pencil mark!</dt> 
<dd>This means that someone has scribbled with pencil in the test area on the card. Erase the pencil mark and reboot. (This is not a joke).</dd> 
<dt>ep0: No I/O space?!</dt> 
<dd>The driver was unable to allocate the I/O space that it thinks should be there. Look for conflicts with other devices.</dd> 
<dt>ep0: No irq?!</dt> 
<dd>The driver could not allocate the interrupt it wanted. Look for conflicts, although sharing interrupts for PC Card is normal.</dd> 
<dt>ep0: No connectors!</dt> 
<dd>The driver queried the hardware for what ethernet attachment were present, but the hardware reported none that the driver recognized.</dd> 
<dt>ep0: Unable to get Ethernet address!</dt> 
<dd>The driver was unable to read the ethernet address from the EEPROM. This is likely the result of the card being wedged.</dd> 
<dt>ep0: if_alloc() failed</dt> 
<dd>The driver was unable to allocate a ifnet structure. This may happen in extremely low memory conditions.</dd> 
<dt>ep0: strange connector type in EEPROM: assuming AUI</dt> 
<dd>The driver does not know what to do with the information the EEPROM has about connectors, so it is assuming the worst.</dd> 
<dt>ep0: unknown ID 0xXXXXXXXX</dt> 
<dd>The driver has found an ID that it believes it supports, but does not have a specific identification string to present to the user.</dd> 
<dt>ep0: &lt;%s&gt; at port 0x%03x in EISA mode, ignored.</dt> 
<dd>The 3C509 ISA card is in EISA mode. The card will be ignored until it is taken out of EISA mode.</dd> 
<dt>ep0: &lt;%s&gt; at x0%03x in PnP mode</dt> 
<dd>This card appears to be in Plug and Play mode. It should be probed as part of the plug and play phase of the ISA probes.</dd> 
<dt>ep0: Invalid EEPROM checksum!</dt> 
<dd>The EEPROM has a bad checksum, so the driver is ignoring the card.</dd> 
<dt>ep0: bus_setup_intr() failed!</dt> 
<dd>The driver was unable to setup the interrupt handler. This should never happen.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), ed(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ng_ether(4), sn(4), vx(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>STANDARDS</h2>
<p>are great. There is so many to choose from.</p>
