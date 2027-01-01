---
title: "altera_atse(4)"
name: "altera_atse"
section: "4"
letter: "a"
url: "/docs/linux/man/4-altera_atse/"
description: "atse – driver for the Altera Triple-Speed Ethernet MegaCore"
---

<p><code>atse</code> – driver for the Altera Triple-Speed Ethernet MegaCore</p> <h2>SYNOPSIS</h2>
<p>device atse options ATSE_CFI_HACK</p><p>In /boot/device.hints: hint.atse.0.at="nexus0" hint.atse.0.maddr=0x7f007000 hint.atse.0.msize=0x540 hint.atse.0.rc_irq=1 hint.atse.0.rx_maddr=0x7f007500 hint.atse.0.rx_msize=0x8 hint.atse.0.rxc_maddr=0x7f007520 hint.atse.0.rxc_msize=0x20 hint.atse.0.tx_irq=2 hint.atse.0.tx_maddr=0x7f007400 hint.atse.0.tx_msize=0x8 hint.atse.0.txc_maddr=0x7f007420 hint.atse.0.txc_msize=0x20 hint.e1000phy.0.at="miibus0" hint.e1000phy.0.phyno=0</p><h2>DESCRIPTION</h2>
<p>The <code>atse</code> device driver provides support for the Altera Triple-Speed Ethernet MegaCore.</p> <h2>HARDWARE</h2>
<p>The current version of the <code>atse</code> driver supports the Ethernet MegaCore as described in version 11.1 of Altera's documentation when the device is configured with internal FIFOs.</p> <h2>MAC SELECTION</h2>
<p>The default MAC address for each <code>atse</code> interface is derived from a value stored in cfi(4) flash. The value is managed by the atsectl(8) utility.</p>
<p>Only a single MAC address may be stored in flash. If the address begins with the Altera prefix 00:07:ed and ends in 00 then up to 16 addresses will be derived from it by adding the unit number of the interface to the stored address. For other prefixes, the address will be assigned to atse0 and random addresses will be used for other interfaces. If the stored address is invalid, for example all zero's, multicast, or the default address shipped on all DE4 boards (00:07:ed:ff:ed:15) then a random address is generated when the device is attached.</p> <h2>SEE ALSO</h2>
<p>miibus(4), netintro(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>Triple-Speed Ethernet MegaCore Function User Guide, <i>Altera Corporation</i>, November 2011.</cite></p> <h2>HISTORY</h2>
<p>The <code>atse</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>atse</code> device driver and this manual page were developed by SRI International and the University of Cambridge Computer Laboratory under DARPA/AFRL contract (FA8750-10-C-0237) (“CTSRD”), as part of the DARPA CRASH research programme. This device driver was written by Bjoern A. Zeeb.</p> <h2>BUGS</h2>
<p>The <code>atse</code> driver only supports a single configuration of the MegaCore as installed on the Terasic Technologies Altera DE4 Development and Education Board.</p>
<p>Only gigabit Ethernet speeds are currently supported.</p>
