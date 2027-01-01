---
title: "fdtbus(4)"
name: "fdtbus"
section: "4"
letter: "f"
url: "/docs/linux/man/4-fdtbus/"
description: "fdtbus – Flattened Device Tree bus driver"
---

<p><code>fdtbus</code> – Flattened Device Tree bus driver</p> <h2>SYNOPSIS</h2>
<pre><code>options FDT</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fdtbus</code> abstract bus driver is the primary connection and translation layer between fdt(4) hardware resources description and FreeBSD native newbus device drivers framework. For an embedded system <code>fdtbus</code> represents peripherals typically found on a highly integrated chip (system-on-chip).</p>
<p>The <code>fdtbus</code> driver provides generic, common infrastructure for all fdt(4) oriented device drivers, and its main responsibilities are the following:</p>
<ul> <li>Creating newbus children that reflect fdt(4) nodes in the flattened device tree.</li> <li>Managing SYS_RES_IRQ resources.</li> <li>Managing SYS_RES_MEMORY, SYS_RES_IOPORT resources.</li>
</ul> <h2>SEE ALSO</h2>
<p>fdt(4), openfirm(4), simplebus(4)</p> <h2>STANDARDS</h2>
<p>IEEE Std 1275: IEEE Standard for Boot (Initialization Configuration) Firmware: Core Requirements and Practices (<var>Open Firmware</var>).</p>
<p>Power.org Standard for Embedded Power Architecture Platform Requirements (<var>ePAPR</var>).</p> <h2>HISTORY</h2>
<p>The <code>fdtbus</code> support first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>The <code>fdtbus</code> support was developed by Semihalf under sponsorship from the FreeBSD Foundation. This manual page was written by Rafal Jaworowski.</p>
