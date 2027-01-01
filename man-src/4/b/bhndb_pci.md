---
title: "bhndb_pci(4)"
name: "bhndb_pci"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bhndb_pci/"
description: "bhndb_pci – Broadcom Home Networking Division PCI host bridge driver"
---

<p><code>bhndb_pci</code> – Broadcom Home Networking Division PCI host bridge driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add the following lines to the kernel configuration file:</p><p>device bhnd device bhndb device bhndb_pci device pci</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>bhndb_pci_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bhndb_pci</code> driver provides bhndb(4) support for the PCI and PCIe host bridge cores found in Broadcom Home Networking Division's wireless chipsets and network adapters.</p> <h2>SEE ALSO</h2>
<p>bhnd(4), bhndb(4), bwn(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), pci(4)</p> <h2>HISTORY</h2>
<p>The <code>bhndb_pci</code> device driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>bhndb_pci</code> driver was written by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p>
