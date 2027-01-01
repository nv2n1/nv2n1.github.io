---
title: "sdhci(4)"
name: "sdhci"
section: "4"
letter: "s"
url: "/docs/linux/man/4-sdhci/"
description: "sdhci – PCI SD Host Controller bridge driver"
---

<p><code>sdhci</code> – PCI SD Host Controller bridge driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device mmc device mmcsd device sdhci</p><p>Alternatively, to load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>mmc_load="YES"
mmcsd_load="YES"
sdhci_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sdhci</code> driver supports PCI devices with class 8 and subclass 5 according to SD Host Controller Specification. Driver supports up to six high speed 4bit MMC/SD slots per controller. Driver attaches mmc bus to the respective slot on card insertion and detaches it on card removing.</p> <h2>HARDWARE</h2>
<p>The <code>sdhci</code> driver supports different specification compatible chips. The following chips have been verified to work:</p>

<ul> <li>ENE CB712</li> <li>ENE CB714</li> <li>RICOH R5C822</li> <li>RICOH R5CE823</li> <li>TI PCIXX21/XX11/XX12</li>
</ul> <h2>SEE ALSO</h2>
<p>mmc(4), mmcsd(4)</p>
<p><cite>SD Specifications, Part 2, SD Host Controller, Simplified Specification.</cite></p> <h2>AUTHORS</h2>
<p>Alexander Motin &lt;<a href="mailto:mav@FreeBSD.org">mav@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>Many of existing SD controller chips have some nonstandard requirements, proprietary registers and hardware bugs, requiring additional handling. ENE chips are handled to work fine, while some revisions of RICOH and TI controllers still do not see cards without some additional initialization.</p>
