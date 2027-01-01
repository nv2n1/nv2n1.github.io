---
title: "mdio(4)"
name: "mdio"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mdio/"
description: "mdio – IEEE 802.3 Management Data Input/Output interface"
---

<p><code>mdio</code> – IEEE 802.3 Management Data Input/Output interface</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device mdio</p><h2>DESCRIPTION</h2>
<p>The <code>mdio</code> driver provides an interconnection between the Media Access Control (MAC) sublayer and Physical Layer (PHY) entities' control and status registers, as defined by the IEEE 802.3 Standard.</p>
<p>The <code>mdio</code> layer allows device drivers to share common support code for various external PHY devices.</p>
<p>MDIO is one of two signal interfaces that comprise the Media Independent Interface (MII) defined by the IEEE 802.3 Standard. The miibus(4) driver provides support for devices that require full MII support.</p> <h2>SEE ALSO</h2>
<p>miibus(4)</p> <h2>STANDARDS</h2>
<p>More information on MDIO can be found in the IEEE 802.3 Standard.</p> <h2>HISTORY</h2>
<p>The <code>mdio</code> driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The driver was written by Stefan Bethke &lt;<a href="mailto:stb@lassitu.de">stb@lassitu.de</a>&gt;.</p>
