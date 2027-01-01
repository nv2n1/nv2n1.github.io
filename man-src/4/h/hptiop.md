---
title: "hptiop(4)"
name: "hptiop"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hptiop/"
description: "hptiop – HighPoint RocketRAID 3xxx/4xxx device driver"
---

<p><code>hptiop</code> – HighPoint RocketRAID 3xxx/4xxx device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device hptiop device scbus device da</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hptiop_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hptiop</code> driver provides support for the HighPoint RocketRAID 3xxx/4xxx series of SAS and SATA RAID controllers.</p> <h2>HARDWARE</h2>
<p>The <code>hptiop</code> driver supports the following SAS and SATA RAID controllers:</p>

<ul> <li>HighPoint RocketRAID 4522</li> <li>HighPoint RocketRAID 4521</li> <li>HighPoint RocketRAID 4520</li> <li>HighPoint RocketRAID 4322</li> <li>HighPoint RocketRAID 4321</li> <li>HighPoint RocketRAID 4320</li> <li>HighPoint RocketRAID 4311</li> <li>HighPoint RocketRAID 4310</li> <li>HighPoint RocketRAID 3640</li> <li>HighPoint RocketRAID 3622</li> <li>HighPoint RocketRAID 3620</li>
</ul>
<p>The <code>hptiop</code> driver also supports the following SAS and SATA RAID controllers that are already End-of-Life:</p>

<ul> <li>HighPoint RocketRAID 4211</li> <li>HighPoint RocketRAID 4210</li> <li>HighPoint RocketRAID 3560</li> <li>HighPoint RocketRAID 3540</li> <li>HighPoint RocketRAID 3530</li> <li>HighPoint RocketRAID 3522</li> <li>HighPoint RocketRAID 3521</li> <li>HighPoint RocketRAID 3520</li> <li>HighPoint RocketRAID 3511</li> <li>HighPoint RocketRAID 3510</li> <li>HighPoint RocketRAID 3410</li> <li>HighPoint RocketRAID 3320</li> <li>HighPoint RocketRAID 3220</li> <li>HighPoint RocketRAID 3122</li> <li>HighPoint RocketRAID 3120</li> <li>HighPoint RocketRAID 3020</li>
</ul> <h2>NOTES</h2>
<p>The <code>hptiop</code> driver has only been tested on the i386 and amd64 platforms.</p> <h2>SEE ALSO</h2>
<p>cam(4), hptmv(4)</p> <h2>HISTORY</h2>
<p>The <code>hptiop</code> device driver first appeared in FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>hptiop</code> driver was written by HighPoint Technologies, Inc.</p>
