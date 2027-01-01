---
title: "siba(4)"
name: "siba"
section: "4"
letter: "s"
url: "/docs/linux/man/4-siba/"
description: "siba – Sonic Inc. Silicon Backplane driver"
---

<p><code>siba</code> – Sonic Inc. Silicon Backplane driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, add the following lines to the kernel configuration file:</p><p>device bhnd device siba</p><p>To load the driver as a module at boot, add this line to <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>siba_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>siba</code> driver provides bhnd(4) support for devices based on the Sonic Inc. Silicon Backplane, an interblock communications architecture found in earlier Broadcom Home Networking Division wireless chipsets and embedded systems.</p>
<p>A common interconnect connects all of the Silicon Backplane's functional blocks. These functional blocks, known as cores, use the Open Core Protocol (OCP) interface to communicate with agents attached to the Silicon Backplane.</p>
<p>Each core can have an initiator agent that passes read and write requests onto the system backplane and a target agent that returns responses to those requests. Not all cores contain both an initiator and a target agent. Initiator agents are present in cores that contain host interfaces (PCI, PCMCIA), embedded processors (MIPS), or DMA processors associated with communications cores.</p> <h2>SEE ALSO</h2>
<p>bcma(4), bhnd(4), <a href="/docs/linux/man/4-intro/">intro</a>(4)</p> <h2>HISTORY</h2>
<p>The <code>siba</code> device driver first appeared in FreeBSD 8.0. The driver was rewritten for FreeBSD 11.0 to support the common Broadcom bhnd(4) bus interface.</p> <h2>AUTHORS</h2>
<p>The <code>siba</code> driver was originally written by Bruce M. Simpson &lt;<a href="mailto:bms@FreeBSD.org">bms@FreeBSD.org</a>&gt; and Weongyo Jeong &lt;<a href="mailto:weongyo@FreeBSD.org">weongyo@FreeBSD.org</a>&gt;. The driver was rewritten for FreeBSD 11.0 by Landon Fuller &lt;<a href="mailto:landonf@FreeBSD.org">landonf@FreeBSD.org</a>&gt;.</p>
