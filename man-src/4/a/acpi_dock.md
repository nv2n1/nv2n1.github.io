---
title: "acpi_dock(4)"
name: "acpi_dock"
section: "4"
letter: "a"
url: "/docs/linux/man/4-acpi_dock/"
description: "acpi_dock – Laptop Docking Station device driver"
---

<p><code>acpi_dock</code> – Laptop Docking Station device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device acpi_dock</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>acpi_dock_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>acpi_dock</code> driver provides support for laptop docking stations.</p> <h2>SEE ALSO</h2>
<p>acpi(4)</p> <h2>HISTORY</h2>
<p>The <code>acpi_dock</code> device driver first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>acpi_dock</code> device driver was written by Mitsuru IWASAKI &lt;<a href="mailto:iwasaki@FreeBSD.org">iwasaki@FreeBSD.org</a>&gt;.</p>
