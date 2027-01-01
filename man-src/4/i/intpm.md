---
title: "intpm(4)"
name: "intpm"
section: "4"
letter: "i"
url: "/docs/linux/man/4-intpm/"
description: "intpm – Intel PIIX4 Power Management controller driver"
---

<p><code>intpm</code> – Intel PIIX4 Power Management controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pci
device smbus
device smb
device intpm</code></pre><h2>DESCRIPTION</h2>
<p>The <code>intpm</code> driver provides access to Intel PIIX4 compatible Power Management controllers. Currently, only smbus(4) controller function is implemented.</p> <h2>HARDWARE</h2>
<p>The <code>intpm</code> driver supports the following chipsets:</p>

<ul> <li>Intel 82371AB/82443MX</li> <li>ATI IXP400</li> <li>AMD SB600/7x0/8x0/9x0 southbridges</li> <li>AMD Axx/Hudson/Bolton FCHs</li> <li>AMD FCH integrated into Family 15h Models 60h-6Fh, 70h-7Fh Processors</li> <li>AMD FCH integrated into Family 16h Models 00h-0Fh, 30h-3Fh Processors</li>
</ul> <h2>SEE ALSO</h2>
<p>amdpm(4), amdsmb(4), ichsmb(4), smb(4), smbus(4)</p> <h2>HISTORY</h2>
<p>The <code>intpm</code> driver first appeared in FreeBSD 3.4.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Takanori Watanabe &lt;<a href="mailto:takawata@shidahara1.planet.sci.kobe-u.ac.jp">takawata@shidahara1.planet.sci.kobe-u.ac.jp</a>&gt;.</p> <h2>BUGS</h2>
<p>This device requires IRQ 9 exclusively. To use this, you should enable ACPI function in BIOS configuration, or PnP mechanism assigns conflicted IRQ for PnP ISA card. And do not use IRQ 9 for Non-PnP ISA cards.</p>
