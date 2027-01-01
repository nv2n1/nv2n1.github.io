---
title: "bhndb(4)"
name: "bhndb"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bhndb/"
description: "bhndb – Broadcom Home Networking Division interconnect bridge driver"
---

<p><code>bhndb</code> – Broadcom Home Networking Division interconnect bridge driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add the following lines to the kernel configuration file:</p><p>device bhnd device bhndb</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>bhndb_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bhndb</code> driver provides bhnd(4) host bridge support for Broadcom Home Networking Division's wireless chipsets and network adapters.</p>
<p>To enable use for PCI/PCIe systems, see the bhndb_pci(4) driver.</p> <h2>SEE ALSO</h2>
<p>bhnd(4), bhndb_pci(4), bwn(4), <a href="/docs/linux/man/4-intro/">intro</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>bhndb</code> device driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>bhndb</code> driver was written by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>The <code>bhndb</code> driver does not currently support PCMCIA or SDIO devices.</p>
