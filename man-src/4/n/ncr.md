---
title: "ncr(4)"
name: "ncr"
section: "4"
letter: "n"
url: "/docs/linux/man/4-ncr/"
description: "ncr – NCR 53C8xx SCSI driver"
---

<p><code>ncr</code> – NCR 53C8xx SCSI driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device pci device scbus device ncr</p><h2>HARDWARE</h2>
<p>The <code>ncr</code> driver provides support for the following NCR/Symbios SCSI controller chips:</p>

<ul> <li>53C810</li> <li>53C810A</li> <li>53C815</li> <li>53C820</li> <li>53C825A</li> <li>53C860</li> <li>53C875</li> <li>53C875J</li> <li>53C885</li> <li>53C895</li> <li>53C895A</li> <li>53C896</li> <li>53C1510D</li>
</ul> <h2>SEE ALSO</h2>
<p>cd(4), ch(4), da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), sa(4), scsi(4), sym(4)</p>
