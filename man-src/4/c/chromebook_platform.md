---
title: "chromebook_platform(4)"
name: "chromebook_platform"
section: "4"
letter: "c"
url: "/docs/linux/man/4-chromebook_platform/"
description: "chromebook_platform – support driver for hardware on various Chromebook models"
---

<p><code>chromebook_platform</code> – support driver for hardware on various Chromebook models</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into the kernel configuration file:</p><p>device chromebook_platform</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>chromebook_platform_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>chromebook_platform</code> driver provides automatic configuration for devices that cannot be enumerated or safely probed. In particular, I2C peripherals are different from model to model. <code>chromebook_platform</code> has a model-specific information about the I2C peripherals, their drivers, their bus attachments and slave addresses.</p>
<p>Note that <code>chromebook_platform</code> does not load driver modules for the peripherals. Those have to be compiled into the kernel or loaded separately.</p> <h2>SEE ALSO</h2>
<p>cyapa(4), iicbus(4), isl(4)</p> <h2>AUTHORS</h2>
<p>The <code>chromebook_platform</code> driver and this manual page were written by Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;.</p>
