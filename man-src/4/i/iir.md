---
title: "iir(4)"
name: "iir"
section: "4"
letter: "i"
url: "/docs/linux/man/4-iir/"
description: "iir – Intel Integrated RAID controller and ICP Vortex driver"
---

<p><code>iir</code> – Intel Integrated RAID controller and ICP Vortex driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device iir</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>iir_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>iir</code> driver claims to interface with the Intel integrated RAID controller cards, and all versions of the ICP Vortex controllers (including FC).</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>iir</code> driver include:</p>

<ul> <li>Intel RAID Controller SRCMR</li> <li>Intel Server RAID Controller U3-l (SRCU31a)</li> <li>Intel Server RAID Controller U3-1L (SRCU31La)</li> <li>Intel Server RAID Controller U3-2 (SRCU32)</li> <li>All past and future releases of Intel and ICP RAID Controllers.</li>
</ul>

<ul> <li>Intel RAID Controller SRCU21 (discontinued)</li> <li>Intel RAID Controller SRCU31 (older revision, not compatible)</li> <li>Intel RAID Controller SRCU31L (older revision, not compatible)</li>
</ul>
<p>The SRCU31 and SRCU31L can be updated via a firmware update available from Intel.</p> <h2>SEE ALSO</h2>
<p>cam(4), pass(4), xpt(4), camcontrol(8)</p> <h2>AUTHORS</h2>
<p>The <code>iir</code> driver is supported and maintained by Achim Leubner &lt;<a href="mailto:Achim_Leubner@adaptec.com">Achim_Leubner@adaptec.com</a>&gt;.</p>
<p>This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; and is based on information supplied by the driver authors and the website of Mike Smith &lt;<a href="mailto:msmith@FreeBSD.org">msmith@FreeBSD.org</a>&gt;.</p>
