---
title: "bhnd(4)"
name: "bhnd"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bhnd/"
description: "bhnd – Broadcom Home Networking Division interconnect bus"
---

<p><code>bhnd</code> – Broadcom Home Networking Division interconnect bus</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add the following lines to the kernel configuration file:</p><p>device bhnd</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>bhnd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bhnd</code> driver provides a unified kernel bus interface to the on-chip interconnects used in Broadcom Home Networking Division (HND) devices.</p>
<p>The Broadcom HND device family consists of SoCs (System On a Chip) and host-connected chipsets based on a common library of Broadcom IP cores connected via an internal hardware bus architecture. Drivers for these cores are implemented against the unified <code>bhnd</code> interface.</p>
<p>The Sonic Inc. Silicon Backplane used in earlier HND devices is supported by the siba(4) BHND driver.</p>
<p>The ARM AMBA-based interconnect used in later HND devices is supported by the bcma(4) BHND driver.</p> <h2>SEE ALSO</h2>
<p>bcma(4), bhndb(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), siba(4)</p> <h2>HISTORY</h2>
<p>The <code>bhnd</code> device driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>bhnd</code> driver was written by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p>
