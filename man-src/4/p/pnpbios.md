---
title: "pnpbios(4)"
name: "pnpbios"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pnpbios/"
description: "pnpbios – support for embedded devices on the motherboard"
---

<p><code>pnpbios</code> – support for embedded devices on the motherboard</p> <h2>DESCRIPTION</h2>
<p>The <code>pnpbios</code> driver enumerates embedded ISA devices on the motherboard whose BIOS supports “Plug and Play BIOS Specification”. It assigns ISA bus resources (interrupt line, DMA channel, I/O ports, and memory region) to each device and activates it.</p>
<p>If it cannot assign necessary resources to a device without causing conflict with other devices in the system, the device will not be activated and will be unavailable to programs.</p> <h2>SEE ALSO</h2>
<p>pnp(4)</p> <h2>STANDARDS</h2>
<p><cite>Compaq, Phenix, and Intel, Plug and Play BIOS Specification Version 1.0A, May 5, 1994.</cite></p>
<p><cite>Compaq, Phenix, and Intel, Plug and Play BIOS CLARIFICATION Paper for Plug and Play BIOS Specification Version 1.0A, October 6, 1994.</cite></p> <h2>HISTORY</h2>
<p>The <code>pnpbios</code> driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>The <code>pnpbios</code> driver was written by Mike Smith.</p> <h2>CAVEATS</h2>
<p>There is no explicit way to disable individual embedded devices. The <code>pnpbios</code> driver will find all devices reported by the “Plug and Play (PnP)” BIOS and try to activate them all.</p>
<p>There is no way to explicitly assign particular resource to a device. The resource assignment is fully automatic and there is no provision for manual override.</p>
