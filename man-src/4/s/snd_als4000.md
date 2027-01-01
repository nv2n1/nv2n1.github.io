---
title: "snd_als4000(4)"
name: "snd_als4000"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_als4000/"
description: "snd_als4000 – Avance Logic ALS4000 PCI bridge device driver"
---

<p><code>snd_als4000</code> – Avance Logic ALS4000 PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_als4000</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_als4000_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_als4000</code> bridge driver allows the generic audio driver sound(4) to attach to the ALS4000 sound card.</p> <h2>HARDWARE</h2>
<p>The <code>snd_als4000</code> driver supports the following sound cards:</p>

<ul> <li>Avance Logic ALS4000</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_als4000</code> device driver first appeared in FreeBSD 4.4.</p> <h2>AUTHORS</h2>
<p>Orion Hodson &lt;<a href="mailto:oho@acm.org">oho@acm.org</a>&gt;</p>
