---
title: "snd_vibes(4)"
name: "snd_vibes"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_vibes/"
description: "snd_vibes – S3 SonicVibes bridge device driver"
---

<p><code>snd_vibes</code> – S3 SonicVibes bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_vibes</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_vibes_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_vibes</code> bridge driver allows the generic audio driver, sound(4), to attach audio devices based on the S3 SonicVibes chipset.</p> <h2>HARDWARE</h2>
<p>The <code>snd_vibes</code> driver supports audio devices based on the following chipset:</p>

<ul> <li>S3 SonicVibes</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_vibes</code> device driver first appeared in FreeBSD 4.4.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p>
