---
title: "hptrr(4)"
name: "hptrr"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hptrr/"
description: "hptrr – HighPoint RocketRAID device driver"
---

<p><code>hptrr</code> – HighPoint RocketRAID device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device hptrr device scbus device da</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hptrr_load="YES"</code></pre><p>The following tunables are settable from the loader:</p><dl> 
<dt><var>hw.hptrr.attach_generic</var></dt> 
<dd>set to 1 to permit driver attach to chips with generic Marvell (non-HighPoint) PCI identification. These chips are also supported by ata(4) and mvs(4). Some vendors are using same chips, but without providing RAID BIOS.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <code>hptrr</code> driver provides support for HighPoint's RocketRAID based RAID controllers.</p>
<p>These devices support SATA/ATA disk drives and provide RAID0 (striping), RAID1 (mirroring), and RAID5 functionality.</p> <h2>HARDWARE</h2>
<p>The <code>hptrr</code> driver supports the following RAID controllers:</p>

<ul> <li>RocketRAID 172x series</li> <li>RocketRAID 174x series</li> <li>RocketRAID 2210</li> <li>RocketRAID 222x series</li> <li>RocketRAID 2240</li> <li>RocketRAID 230x series</li> <li>RocketRAID 231x series</li> <li>RocketRAID 232x series</li> <li>RocketRAID 2340</li> <li>RocketRAID 2522</li>
</ul> <h2>NOTES</h2>
<p>The <code>hptrr</code> driver only works on the i386 and amd64 platforms as it requires a binary blob object from the manufacturer which they only supply for these platforms. The <code>hptrr</code> driver does <i>not</i> work on i386 with pae(4) enabled.</p>
<p>This driver does not support the RR182x series controller. See the hptmv(4) manual page for details on support.</p>
<p>This driver supersedes the older rr232x driver.</p> <h2>SEE ALSO</h2>
<p>ata(4), cam(4), hptmv(4), mvs(4), loader(8)</p> <h2>HISTORY</h2>
<p>The <code>hptrr</code> device driver first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>hptrr</code> device driver was written by HighPoint Technologies, Inc., and ported to FreeBSD by Scott Long. This manual page was written by David E. O'Brien.</p> <h2>BUGS</h2>
<p>The <code>hptrr</code> driver does not support manipulating the RAID from the OS, RAIDs need to be set up from the on-board BIOS.</p>
