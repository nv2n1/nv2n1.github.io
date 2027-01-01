---
title: "trm(4)"
name: "trm"
section: "4"
letter: "t"
url: "/docs/linux/man/4-trm/"
description: "trm – Tekram TRM-S1040 ASIC based PCI SCSI host adapter driver"
---

<p><code>trm</code> – Tekram TRM-S1040 ASIC based PCI SCSI host adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device trm</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>trm_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>DESCRIPTION</h2>
<p>The <code>trm</code> driver supports PCI SCSI host adapters based on the Tekram TRM-S1040 SCSI ASIC.</p> <h2>HARDWARE</h2>
<p>SCSI controllers supported by the <code>trm</code> driver include:</p>

<ul> <li>Tekram DC-315 PCI Ultra SCSI adapter without BIOS and internal SCSI connector</li> <li>Tekram DC-315U PCI Ultra SCSI adapter without BIOS</li> <li>Tekram DC-395F PCI Ultra-Wide SCSI adapter with flash BIOS and 68-pin external SCSI connector</li> <li>Tekram DC-395U PCI Ultra SCSI adapter with flash BIOS</li> <li>Tekram DC-395UW PCI Ultra-Wide SCSI adapter with flash BIOS</li> <li>Tekram DC-395U2W PCI Ultra2-Wide SCSI adapter with flash BIOS</li>
</ul>
<p>For the Tekram DC-310/U and DC-390F/U/UW/U2B/U2W/U3W PCI SCSI host adapters, use the sym(4) driver.</p> <h2>SEE ALSO</h2>
<p>cd(4), ch(4), da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), sa(4), scsi(4), sym(4)</p>
<p>http://www.tekram.com/</p> <h2>AUTHORS</h2>
<p>The <code>trm</code> driver was originally written for FreeBSD 3.0/i386 by Erich Chen of Tekram Technology, and ported to FreeBSD 5.0 by Olivier Houchard &lt;<a href="mailto:cognet@FreeBSD.org">cognet@FreeBSD.org</a>&gt;.</p>
