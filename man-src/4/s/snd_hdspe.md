---
title: "snd_hdspe(4)"
name: "snd_hdspe"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_hdspe/"
description: "snd_hdspe – RME HDSPe bridge device driver"
---

<p><code>snd_hdspe</code> – RME HDSPe bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_hdspe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_hdspe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_hdspe</code> bridge driver allows the generic audio driver sound(4) to attach to RME HDSPe audio devices.</p> <h2>HARDWARE</h2>
<p>The <code>snd_hdspe</code> driver supports the following audio devices:</p>

<ul> <li>RME HDSPe AIO</li> <li>RME HDSPe RayDAT</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_hdspe</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>snd_hdspe</code> driver was written by Ruslan Bukin &lt;br@bsdpad.com&gt;.</p>
