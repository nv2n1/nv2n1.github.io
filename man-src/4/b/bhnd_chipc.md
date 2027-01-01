---
title: "bhnd_chipc(4)"
name: "bhnd_chipc"
section: "4"
letter: "b"
url: "/docs/linux/man/4-bhnd_chipc/"
description: "bhnd_chipc – Broadcom Home Networking Division ChipCommon Driver"
---

<p><code>bhnd_chipc</code> – Broadcom Home Networking Division ChipCommon Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add this line to the kernel configuration file:</p><p>device bhnd</p><p>To compile driver support for all additional devices found in embedded systems, add the following additional lines to the kernel configuration file:</p><p>device cfi device gpio device spibus device uart</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>bhnd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bhnd_chipc</code> driver supports the ChipCommon core found in Broadcom Home Networking Division network chipsets and embedded systems.</p>
<p>The ChipCommon core provides an interface to common hardware facilities, including device identification, UARTs, CFI and SPI flash, One-time Programmable (OTP) Memory, and GPIO.</p> <h2>SEE ALSO</h2>
<p>bhnd(4), <a href="/docs/linux/man/4-intro/">intro</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>bhnd_chipc</code> device driver first appeared in FreeBSD 11.0.</p> <h2>AUTHORS</h2>
<p>The <code>bhnd_chipc</code> driver was written by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;, and Michael Zhilin &lt;<a href="mailto:mizhka@FreeBSD.org">mizhka@FreeBSD.org</a>&gt;.</p>
