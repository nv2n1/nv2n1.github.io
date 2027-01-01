---
title: "ichsmb(4)"
name: "ichsmb"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ichsmb/"
description: "ichsmb – Intel ICH SMBus controller driver"
---

<p><code>ichsmb</code> – Intel ICH SMBus controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pci
device smbus
device smb
device ichsmb</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ichsmb</code> driver provides smbus(4) support for the SMBus controller logical device contained in all Intel motherboard chipsets starting from 82801AA (ICH).</p> <h2>SEE ALSO</h2>
<p>intpm(4), ismt(4), smb(4), smbus(4)</p> <h2>AUTHORS</h2>
<p>Archie L. Cobbs &lt;<a href="mailto:archie@FreeBSD.org">archie@FreeBSD.org</a>&gt;</p>
