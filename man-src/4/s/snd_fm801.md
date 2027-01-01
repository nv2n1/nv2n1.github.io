---
title: "snd_fm801(4)"
name: "snd_fm801"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_fm801/"
description: "snd_fm801 – Forte Media FM801 bridge device driver"
---

<p><code>snd_fm801</code> – Forte Media FM801 bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_fm801</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_fm801_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_fm801</code> bridge driver allows the generic audio driver, sound(4), to attach audio devices based on the Forte Media FM801 chipset. This is a common chipset found in various parts used by OEM manufacturers.</p> <h2>HARDWARE</h2>
<p>The <code>snd_fm801</code> driver supports audio devices based on the following chipset:</p>

<ul> <li>Forte Media FM801</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_fm801</code> device driver first appeared in FreeBSD 4.2.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The Forte Media FM801 chipset is a sort of PCI bridge, not an actual sound controller, making it possible to have soundless support. One problem is that both chipsets, with and without sound support, use the same PCI ID. This makes it impossible to determine which one is installed.</p>
