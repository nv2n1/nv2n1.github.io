---
title: "ex(4)"
name: "ex"
section: "4"
letter: "e"
url: "/docs/linux/man/4-ex/"
description: "ex – Ethernet device driver for the Intel EtherExpress Pro/10 and Pro/10+"
---

<p><code>ex</code> – Ethernet device driver for the Intel EtherExpress Pro/10 and Pro/10+</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ex</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ex_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>ex</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>ex</code> driver provides support for Ethernet adapters based on the Intel i82595 chip.</p>
<p>On the ISA bus, the card will be searched for in the I/O address range 0x200 - 0x3a0. The IRQ will be read from the EEPROM on the card. For correct operation Plug-N-Play support should be disabled.</p>
<p>On the PC Card bus, the card will be automatically recognized and configured.</p> <h2>HARDWARE</h2>
<p>The <code>ex</code> driver supports the following Ethernet adapters:</p>

<ul> <li>Intel EtherExpress Pro/10 ISA</li> <li>Intel EtherExpress Pro/10+ ISA</li> <li>Olicom OC2220 Ethernet PC Card</li> <li>Olicom OC2232 Ethernet/Modem PC Card</li> <li>Silicom Ethernet LAN PC Card</li> <li>Silicom EtherSerial LAN PC Card</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>ex%d: Intel EtherExpress Pro/10, address %6D, connector %s</dt> 
<dd>The device probe found an installed card, and was able to correctly install the device driver.</dd> 
<dt>ex%d: WARNING: board's EEPROM is configured for IRQ %d, using %d</dt> 
<dd>The device probe detected that the board is configured for a different interrupt than the one specified in the kernel configuration file.</dd> 
<dt>ex%d: invalid IRQ.</dt> 
<dd>The device probe detected an invalid IRQ setting.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>ex</code> device driver first appeared in FreeBSD 2.2.</p> <h2>AUTHORS</h2>
<p>The <code>ex</code> device driver was written by Javier Martín Rueda. The PC Card attachment was written by Mitsuru ISAWAKI and Warner Losh. This manual page was written by David E. O'Brien.</p> <h2>BUGS</h2>
<p>Currently the driver does not support multicast.</p>
<p>The Silicom EtherSerial card's serial port does not currently work. The Olicom OC2232 PC Card should work with the <code>ex</code> driver, but is currently completely broken.</p>
