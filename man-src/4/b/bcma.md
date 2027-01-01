---
title: "bcma(4)"
name: "bcma"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bcma/"
description: "bcma – Broadcom AMBA Backplane driver"
---

<p><code>bcma</code> – Broadcom AMBA Backplane driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add the following lines to the kernel configuration file:</p><p>device bhnd device bcma</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>bcma_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bcma</code> driver provides bhnd(4) support for devices using the ARM AMBA-based backplane architecture found in later Broadcom Home Networking Division's network chipsets and embedded systems.</p>
<p>A common interconnect connects all of the backplane's functional blocks. These functional blocks, known as cores, use the ARM AMBA AXI or APB interface to communicate with devices attached to the interconnect.</p>
<p>The IP cores used in siba(4) devices were adapted by Broadcom for compatibility with the new interconnect.</p> <h2>SEE ALSO</h2>
<p>bhnd(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), siba(4)</p> <h2>HISTORY</h2>
<p>The <code>bcma</code> device driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>bcma</code> driver was written by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p>
