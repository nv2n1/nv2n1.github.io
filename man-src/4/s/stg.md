---
title: "stg(4)"
name: "stg"
section: "4"
letter: "s"
url: "/docs/linux/man/4-stg/"
description: "stg – driver for Future Domain based SCSI controllers"
---

<p><code>stg</code> – driver for Future Domain based SCSI controllers</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device stg</p><p>For one or more ISA cards: device isa</p><p>In /boot/device.hints: hint.stg.0.at="isa"</p><p>For one or more PCI cards: device pci</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>stg_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>stg</code> driver provides support for ISA, PCCARD and PCI controllers based on Future Domain SCSI controller chips including the TMC-16C30, 16C50 and 32C60.</p> <h2>HARDWARE</h2>
<p>Controllers supported by the <code>stg</code> driver include:</p>

<ul> <li>Adaptec 2920/A</li> <li>Future Domain SCSI2GO</li> <li>Future Domain TMC-18XX/3260</li> <li>IBM SCSI PCMCIA Card</li> <li>ICM PSC-2401 SCSI</li> <li>MELCO IFC-SC</li> <li>RATOC REX-5536, REX-5536AM, REX-5536M, REX-9836A</li>
</ul>
<p>Note that the Adaptec 2920C is supported by the ahc(4) driver.</p> <h2>SEE ALSO</h2>
<p>ahc(4), cd(4), ch(4), da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), sa(4), scsi(4)</p> <h2>HISTORY</h2>
<p>The <code>stg</code> device driver has been developed for NetBSD/pc98 and ported for FreeBSD. It first appeared in FreeBSD 2.2 with PAO and merged in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>The <code>stg</code> driver was written by Naofumi HONDA.</p>
