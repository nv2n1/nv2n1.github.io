---
title: "simplebus(4)"
name: "simplebus"
section: "4"
letter: "s"
url: "/docs/linux/man/4-simplebus/"
description: "simplebus – ePAPR simple-bus driver"
---

<p><code>simplebus</code> – ePAPR simple-bus driver</p> <h2>SYNOPSIS</h2>
<pre><code>options FDT</code></pre><h2>DESCRIPTION</h2>
<p>This bus driver is dedicated for the simple-bus node of a flattened device tree compliant with the ePAPR specification.</p>
<p>The <code>simplebus</code> entity does not represent any physical element by itself, it is rather an umbrella node grouping integrated on-chip peripherals like interrupt controller, connectivity controllers, accelerating engines and so on.</p>
<p>The driver is generic and common for all flattened device tree nodes claiming simple-bus compatibility. It iterates over direct descendants of the simple-bus node, instantiates newbus children and assigns resources to them, based on the configuration data retrieved from the nodes properties in fdt(4).</p>
<p>Note the <code>simplebus</code> does not manage device resources and passes through any requests to the fdtbus(4) layer.</p> <h2>SEE ALSO</h2>
<p>fdt(4), fdtbus(4), openfirm(4)</p> <h2>STANDARDS</h2>
<p>Power.org Standard for Embedded Power Architecture Platform Requirements (<var>ePAPR</var>).</p> <h2>HISTORY</h2>
<p>The <code>simplebus</code> support first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>The <code>simplebus</code> support was developed by Semihalf under sponsorship from the FreeBSD Foundation. This manual page was written by Rafal Jaworowski.</p>
