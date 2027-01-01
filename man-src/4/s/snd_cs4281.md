---
title: "snd_cs4281(4)"
name: "snd_cs4281"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_cs4281/"
description: "snd_cs4281 – Crystal Semiconductor CS4281 PCI bridge device driver"
---

<p><code>snd_cs4281</code> – Crystal Semiconductor CS4281 PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_cs4281</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_cs4281_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_cs4281</code> bridge driver allows the generic audio driver sound(4) to attach to the CS4281 sound card.</p> <h2>HARDWARE</h2>
<p>The <code>snd_cs4281</code> driver supports the following sound cards:</p>

<ul> <li>Crystal Semiconductor CS4281</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_cs4281</code> device driver first appeared in FreeBSD 4.3.</p> <h2>AUTHORS</h2>
<p>Orion Hodson &lt;<a href="mailto:O.Hodson@cs.ucl.ac.uk">O.Hodson@cs.ucl.ac.uk</a>&gt;</p>
