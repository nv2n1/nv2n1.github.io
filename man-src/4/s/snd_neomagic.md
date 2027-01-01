---
title: "snd_neomagic(4)"
name: "snd_neomagic"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_neomagic/"
description: "snd_neomagic – NeoMagic 256AV/ZX bridge device driver"
---

<p><code>snd_neomagic</code> – NeoMagic 256AV/ZX bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_neomagic</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_neomagic_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_neomagic</code> bridge driver allows the generic audio driver, sound(4), to attach to the NeoMagic 256AV/ZX audio devices. These chips are mostly found in laptop computers.</p> <h2>HARDWARE</h2>
<p>The <code>snd_neomagic</code> driver supports the following audio devices:</p>

<ul> <li>NeoMagic 256AV</li> <li>NeoMagic 256ZX</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_neomagic</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p>
