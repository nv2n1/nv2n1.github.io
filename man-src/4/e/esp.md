---
title: "esp(4)"
name: "esp"
section: "4"
letter: "e"
url: "/docs/linux/man/4-esp/"
description: "esp – Emulex ESP, NCR 53C9x and QLogic FAS families based SCSI controllers"
---

<p><code>esp</code> – Emulex ESP, NCR 53C9x and QLogic FAS families based SCSI controllers</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device esp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_esp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>esp</code> driver provides support for the AMD Am53C974, the Emulex ESP100, ESP100A, ESP200 and ESP406, the NCR 53C90, 53C94 and 53C96 as well as the QLogic FAS100A, FAS216, FAS366 and FAS408 SCSI controller chips found in a wide variety of systems and peripheral boards.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>esp</code> driver include:</p>

<ul> <li>Sun ESP family</li> <li>Sun FAS family</li> <li>Tekram DC390</li> <li>Tekram DC390T</li>
</ul> <h2>SEE ALSO</h2>
<p>cd(4), ch(4), da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), pci(4), sa(4), sbus(4), scsi(4), camcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>esp</code> driver first appeared in NetBSD 1.3. The first FreeBSD version to include it was FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>esp</code> driver was ported to FreeBSD by Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt; and later on considerably improved by Marius Strobl &lt;<a href="mailto:marius@FreeBSD.org">marius@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>esp</code> driver should read the EEPROM settings of Tekram controllers.</p>
