---
title: "snd_t4dwave(4)"
name: "snd_t4dwave"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_t4dwave/"
description: "snd_t4dwave – Trident 4DWave bridge device driver"
---

<p><code>snd_t4dwave</code> – Trident 4DWave bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_t4dwave</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_t4dwave_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_t4dwave</code> bridge driver allows the generic audio driver, sound(4), to attach to Trident 4DWave audio devices.</p> <h2>HARDWARE</h2>
<p>The <code>snd_t4dwave</code> driver supports the following audio devices:</p>

<ul> <li>Acer Labs M5451</li> <li>SIS 7018</li> <li>Trident 4DWave DX</li> <li>Trident 4DWave NX</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_t4dwave</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p>
