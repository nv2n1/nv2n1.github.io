---
title: "nandsim(4)"
name: "nandsim"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nandsim/"
description: "nandsim – NAND Flash simulator driver"
---

<p><code>nandsim</code> – NAND Flash simulator driver</p> <h2>SYNOPSIS</h2>
<pre><code>device nand
device nandsim
options ALQ</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nandsim</code> is part of the FreeBSD NAND framework nand(4) and can be characterized with the following highlights:</p>
<ul> <li>plugs into the nand(4) framework APIs as if it were a hardware controller (hanging on the nexus bus) with real NAND chips connected to it</li> <li>physically part of the kernel code (either statically linked into the kernel image or built as a module)</li> <li>controlled with a user space program nandsim(8)</li>
</ul>
<p>From the user perspective, the <code>nandsim</code> allows for imitating ONFI-compliant NAND Flash devices as if they were attached to the system via a virtual controller.</p>
<p>Some <code>nandsim</code> features rely on the ability to log contents to a file, which is achieved through the alq(9) facility.</p> <h2>SEE ALSO</h2>
<p>nand(4), nandsim.conf(5), nandsim(8)</p> <h2>STANDARDS</h2>
<p>Open NAND Flash Interface Working Group (<var>ONFI</var>).</p> <h2>HISTORY</h2>
<p>The <code>nandsim</code> support first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>nandsim</code> kernel driver was developed by Grzegorz Bernacki. This manual page was written by Rafal Jaworowski.</p>
