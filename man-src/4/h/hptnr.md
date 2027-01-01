---
title: "hptnr(4)"
name: "hptnr"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hptnr/"
description: "hptnr – HighPoint DC Series Data Center HBA card driver"
---

<p><code>hptnr</code> – HighPoint DC Series Data Center HBA card driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device hptnr</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hptnr_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hptnr</code> driver provides support for HighPoint's DC Series Data Center HBA card.</p> <h2>HARDWARE</h2>
<p>The <code>hptnr</code> driver supports the following SATA controllers:</p>

<ul> <li>HighPoint's DC7280 series</li> <li>HighPoint's Rocket R750 series</li>
</ul> <h2>NOTES</h2>
<p>The <code>hptnr</code> driver only works on the i386 and amd64 platforms as it requires a binary blob object from the manufacturer which they only supply for these platforms. The <code>hptnr</code> driver does <i>not</i> work on i386 with pae(4) enabled.</p> <h2>SEE ALSO</h2>
<p>kld(4), kldload(8), loader(8)</p> <h2>HISTORY</h2>
<p>The <code>hptnr</code> device driver first appeared in FreeBSD 9.2.</p> <h2>AUTHORS</h2>
<p>The <code>hptnr</code> device driver was written by HighPoint Technologies, Inc.. This manual page was written by Xin LI &lt;<a href="mailto:delphij@FreeBSD.org">delphij@FreeBSD.org</a>&gt; for iXsystems, Inc.</p>
