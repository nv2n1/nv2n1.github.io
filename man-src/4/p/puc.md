---
title: "puc(4)"
name: "puc"
section: "4"
letter: "p"
url: "/docs/linux/man/4-puc/"
description: "puc – PCI “Universal” Communications driver"
---

<p><code>puc</code> – PCI “Universal” Communications driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pci
device puc
device uart
device ppc</code></pre><h2>DESCRIPTION</h2>
<p>This driver acts as a shim to connect PCI serial and parallel ports to the uart(4) and ppc(4) driver.</p>
<p>The list of supported devices is in sys/dev/puc/pucdata.c. Support for new cards should be added there.</p> <h2>DEPRECATION NOTICE</h2>
<p>The PC Card attachment of this driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>SEE ALSO</h2>
<p>ppc(4), uart(4)</p> <h2>HISTORY</h2>
<p>This driver took the idea from the NetBSD <code>puc</code> driver.</p>
