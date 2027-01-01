---
title: "hpt27xx(4)"
name: "hpt27xx"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hpt27xx/"
description: "hpt27xx – HighPoint RocketRAID 27xx SAS 6Gb/s HBA card driver"
---

<p><code>hpt27xx</code> – HighPoint RocketRAID 27xx SAS 6Gb/s HBA card driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device hpt27xx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hpt27xx_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hpt27xx</code> driver provides support for HighPoint's RocketRAID 27xx based RAID controller.</p>
<p>These devices support SAS disk drives and provide RAID0 (striping), RAID1 (mirroring), and RAID5 functionality.</p> <h2>HARDWARE</h2>
<p>The <code>hpt27xx</code> driver supports the following SAS controllers:</p>

<ul> <li>HighPoint's RocketRAID 271x series</li> <li>HighPoint's RocketRAID 272x series</li> <li>HighPoint's RocketRAID 274x series</li> <li>HighPoint's RocketRAID 276x series</li> <li>HighPoint's RocketRAID 278x series</li>
</ul> <h2>NOTES</h2>
<p>The <code>hpt27xx</code> driver only works on the i386 and amd64 platforms as it requires a binary blob object from the manufacturer which they only supply for these platforms. The <code>hpt27xx</code> driver does <i>not</i> work on i386 with pae(4) enabled.</p> <h2>SEE ALSO</h2>
<p>kld(4), kldload(8), loader(8)</p> <h2>HISTORY</h2>
<p>The <code>hpt27xx</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>hpt27xx</code> device driver was written by HighPoint Technologies, Inc.. This manual page was written by Xin LI &lt;<a href="mailto:delphij@FreeBSD.org">delphij@FreeBSD.org</a>&gt; for iXsystems, Inc.</p>
