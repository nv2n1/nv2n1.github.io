---
title: "snd_ds1(4)"
name: "snd_ds1"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_ds1/"
description: "snd_ds1 – Yamaha DS-1 PCI bridge device driver"
---

<p><code>snd_ds1</code> – Yamaha DS-1 PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_ds1</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_ds1_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_ds1</code> bridge driver allows the generic audio driver sound(4) to attach to the Yamaha DS-1 sound card.</p> <h2>HARDWARE</h2>
<p>The <code>snd_ds1</code> driver supports the following sound cards:</p>

<ul> <li>Yamaha DS-1</li> <li>Yamaha DS-1E</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_ds1</code> device driver first appeared in FreeBSD 4.1.</p>
<p>This driver will be removed in a future version of the FreeBSD base system. Users who require it may have better luck with the audio/oss port or package.</p> <h2>AUTHORS</h2>
<p>Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt;</p>
