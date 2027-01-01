---
title: "mpt(4)"
name: "mpt"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mpt/"
description: "mpt – LSI Fusion-MPT SCSI/Fibre Channel driver"
---

<p><code>mpt</code> – LSI Fusion-MPT SCSI/Fibre Channel driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device mpt</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mpt_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mpt</code> driver provides support for the LSI Logic Fusion-MPT family of SCSI, Fibre Channel and SAS controllers.</p> <h2>HARDWARE</h2>
<p>The following controllers are supported by the <code>mpt</code> driver:</p>

<ul> <li>LSI Logic 53c1030, LSI Logic LSI2x320-X (Single and Dual Ultra320 SCSI)</li> <li>LSI Logic AS1064, LSI Logic AS1068 (SAS/SATA)</li> <li>LSI Logic FC909 (1Gb/s Fibre Channel)</li> <li>LSI Logic FC909A (Dual 1Gb/s Fibre Channel)</li> <li>LSI Logic FC919, LSI Logic 7102XP-LC (Single 2Gb/s Fibre Channel)</li> <li>LSI Logic FC929, LSI Logic FC929X, LSI Logic 7202XP-LC (Dual 2Gb/s Fibre Channel)</li> <li>LSI Logic FC949X (Dual 4Gb/s Fibre Channel)</li> <li>LSI Logic FC949E, LSI Logic FC949ES (Dual 4Gb/s Fibre Channel PCI-Express)</li>
</ul>
<p>The Ultra 320 SCSI controller chips supported by the <code>mpt</code> driver can be found onboard on many systems including:</p>

<ul> <li>Dell PowerEdge 1750 thru 2850</li> <li>IBM eServer xSeries 335</li>
</ul>
<p>These systems also contain Integrated RAID Mirroring and Integrated RAID Mirroring Enhanced which this driver also supports.</p>
<p>The SAS controller chips are also present on many new AMD/Opteron based systems, like the Sun 4100. Note that this controller can drive both SAS and SATA drives or a mix of them at the same time. The Integrated RAID Mirroring available for these controllers is poorly supported at best.</p>
<p>The Fibre Channel controller chipset are supported by a broad variety of speeds and systems. The Apple Fibre Channel HBA is in fact the FC949ES card.</p>
<p>This driver also supports target mode for Fibre Channel cards. This support may be enabled by setting the desired role of the core via the LSI Logic firmware utility that establishes what roles the card can take on - no separate compilation is required.</p> <h2>SEE ALSO</h2>
<p>cd(4), ch(4), da(4), mps(4), pci(4), sa(4), scsi(4), targ(4), gmultipath(8), mptutil(8)</p>
<p><cite>LSI Logic Website, <a href="http://www.lsi.com/">http://www.lsi.com/</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>mpt</code> driver first appeared in FreeBSD 4.6.</p> <h2>AUTHORS</h2>
<p>The <code>mpt</code> driver was originally written for FreeBSD by Greg Ansley and marginally improved upon by Matt Jacob &lt;<a href="mailto:mjacob@FreeBSD.org">mjacob@FreeBSD.org</a>&gt;.</p>
<p>Justin Gibbs &lt;<a href="mailto:gibbs@FreeBSD.org">gibbs@FreeBSD.org</a>&gt; and Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt; have made more substantial improvements.</p>
