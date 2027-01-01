---
title: "pnp(4)"
name: "pnp"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pnp/"
description: "pnp – support for “Plug and Play” (PnP) ISA devices"
---

<p><code>pnp</code> – support for “Plug and Play” (PnP) ISA devices</p> <h2>DESCRIPTION</h2>
<p>The <code>pnp</code> driver enumerates ISA devices which support “Plug and Play ISA Specification” in the system. It assigns ISA bus resources (interrupt line, DMA channel, I/O ports, and memory region) to each device and activates it.</p>
<p>If it cannot assign necessary resources to a PnP ISA device without causing conflict with other devices in the system, the device will not be activated and will be unavailable to programs.</p> <h2>SEE ALSO</h2>
<p>pnpbios(4)</p> <h2>STANDARDS</h2>
<p><cite>Intel and Microsoft, Plug and Play ISA Specification, Version 1.0a, May 5, 1994.</cite></p>
<p><cite>Clarifications to the Plug and Play ISA Specification, Version 1.0a, December 10, 1994.</cite></p> <h2>HISTORY</h2>
<p>The <code>pnp</code> driver first appeared in FreeBSD 2.2.5. It has been substantially updated in subsequent versions.</p> <h2>AUTHORS</h2>
<p>PnP support was originally written for FreeBSD 2.2.5 by Luigi Rizzo, based on initial work done by Sujal Patel.</p> <h2>CAVEATS</h2>
<p>It is not possible to disable individual PnP ISA devices. The <code>pnp</code> driver will find all devices conforming the PnP ISA specification and try to activate them all.</p>
<p>There is no way to explicitly assign particular resource to the PnP ISA device. The resource assignment is fully automatic and there is no provision for manual override.</p>
