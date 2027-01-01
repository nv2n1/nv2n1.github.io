---
title: "mmc(4)"
name: "mmc"
section: "4"
letter: "m"
url: "/docs/linux/man/4-mmc/"
description: "mmc – MultiMediaCard and SD Card bus driver"
---

<p><code>mmc</code> – MultiMediaCard and SD Card bus driver</p> <h2>SYNOPSIS</h2>
<pre><code>device mmc</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mmc</code> driver implements the MMC and SD Card bus. The <code>mmc</code> driver supports all MMC and SD bridges in the system. All SD or MMC cards in the system attach to an instance of <code>mmc</code>. The <code>mmc</code> bus typically has only one slot, and only memory cards. MultiMediaCards exist only in memory. SD Cards exist as memory, I/O, or combination cards.</p> <h2>SEE ALSO</h2>
<p>at91_mci(4), mmcsd(4), sdhci(4)</p>
<p><cite>SD Specifications, Part 1, Physical Layer, Simplified Specification.</cite></p>
<p><cite>The MultiMediaCard System Specification.</cite></p> <h2>BUGS</h2>
<p>SDIO cards currently do not work.</p>
