---
title: "bhnd_pmu(4)"
name: "bhnd_pmu"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bhnd_pmu/"
description: "bhnd_pmu – Broadcom Home Networking Division PMU Driver"
---

<p><code>bhnd_pmu</code> – Broadcom Home Networking Division PMU Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add this line to the kernel configuration file:</p><p>device bhnd</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>bhnd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bhnd_pmu</code> driver supports the Power Management Unit (PMU) found in Broadcom Home Networking Division network chipsets and embedded systems.</p>
<p>The PMU provides a hardware interface for managing the device's clock and power topology.</p> <h2>SEE ALSO</h2>
<p>bhnd(4), <a href="/docs/linux/man/4-intro/">intro</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>bhnd_pmu</code> device driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>bhnd_pmu</code> driver was derived from Broadcom's ISC-licensed Linux PMU drivers, and was ported to FreeBSD and bhnd(4) by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p>
