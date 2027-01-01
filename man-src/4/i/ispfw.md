---
title: "ispfw(4)"
name: "ispfw"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ispfw/"
description: "ispfw – Firmware for Qlogic based SPI and FibreChannel SCSI Host Adapters"
---

<p><code>ispfw</code> – Firmware for Qlogic based SPI and FibreChannel SCSI Host Adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ispfw</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ispfw_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This trivial driver provides access to firmware sets for the Qlogic based SPI and FibreChannel SCSI Host Adapters. It may either be statically linked into the kernel, or loaded as a module. In either case, the isp(4) driver will notice that firmware is available to be downloaded onto Qlogic cards (to replace the usually out of date firmware on the cards). This will kick the f/w into getting unstuck.</p> <h2>SEE ALSO</h2>
<p>isp(4)</p> <h2>AUTHORS</h2>
<p>This driver was written by Matthew Jacob.</p>
