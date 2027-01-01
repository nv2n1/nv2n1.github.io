---
title: "if_my(4)"
name: "if_my"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_my/"
description: "my – Myson Technology Ethernet PCI driver"
---

<p><code>my</code> – Myson Technology Ethernet PCI driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device my</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_my_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>my</code> driver provides support for various NICs based on the Myson chipset. The Myson chipset is a variant of the DEC Tulip NIC chipset.</p>
<p>The driver will work with almost any MII-compliant PHY, thus failure to positively identify the chip is not a fatal error.</p> <h2>HARDWARE</h2>
<p>The <code>my</code> driver provides support for various NICs based on the Myson chipset. Supported models include:</p>

<ul> <li>Myson MTD800 PCI Fast Ethernet chip</li> <li>Myson MTD803 PCI Fast Ethernet chip</li> <li>Myson MTD89X PCI Gigabit Ethernet chip</li>
</ul> <h2>SEE ALSO</h2>
<p>altq(4), de(4), netintro(4), pci(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>my</code> driver first appeared in FreeBSD 4.6.</p> <h2>AUTHORS</h2>
<p>The <code>my</code> driver was written by Myson Technology Inc.</p>
<p>This manual page was written by Hiten M. Pandya &lt;<a href="mailto:hmp@FreeBSD.org">hmp@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>my</code> driver does not support Power Management Events (PME).</p>
