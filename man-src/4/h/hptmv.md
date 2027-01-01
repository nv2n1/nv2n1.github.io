---
title: "hptmv(4)"
name: "hptmv"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hptmv/"
description: "hptmv – HighPoint RocketRAID 182x device driver"
---

<p><code>hptmv</code> – HighPoint RocketRAID 182x device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device hptmv</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hptmv_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hptmv</code> driver provides support for HighPoint's RocketRAID 182x based RAID controller.</p>
<p>These devices support ATA disk drives and provide RAID0 (striping), RAID1 (mirroring), and RAID5 functionality.</p> <h2>HARDWARE</h2>
<p>The <code>hptmv</code> driver supports the following ATA RAID controllers:</p>

<ul> <li>HighPoint's RocketRAID 182x series</li>
</ul> <h2>NOTES</h2>
<p>The <code>hptmv</code> driver only works on the i386 and amd64 platforms as it requires a binary blob object from the manufacturer which they only supply for these platforms. The <code>hptmv</code> driver does <i>not</i> work on i386 with pae(4) enabled.</p> <h2>SEE ALSO</h2>
<p>kld(4), kldload(8), loader(8)</p> <h2>HISTORY</h2>
<p>The <code>hptmv</code> device driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>hptmv</code> device driver was written by HighPoint Technologies, Inc., and ported to FreeBSD by Scott Long. This manual page was written by David E. O'Brien.</p> <h2>BUGS</h2>
<p>The <code>hptmv</code> driver does not support manipulating the RAID from the OS, RAIDs need to be set up from the on-board BIOS.</p>
