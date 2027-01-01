---
title: "snd_csa(4)"
name: "snd_csa"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_csa/"
description: "snd_csa – Crystal Semiconductor CS461x/462x/4280 PCI bridge device driver"
---

<p><code>snd_csa</code> – Crystal Semiconductor CS461x/462x/4280 PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_csa</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_csa_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_csa</code> bridge driver allows the generic audio driver sound(4) to attach to Crystal Semiconductor CS461x/462x/4280 based sound cards.</p> <h2>HARDWARE</h2>
<p>The <code>snd_csa</code> driver supports the following sound cards:</p>

<ul> <li>Crystal Semiconductor CS4280</li> <li>Crystal Semiconductor CS4610</li> <li>Crystal Semiconductor CS4611</li> <li>Crystal Semiconductor CS4614</li> <li>Crystal Semiconductor CS4615</li> <li>Crystal Semiconductor CS4622</li> <li>Crystal Semiconductor CS4624</li> <li>Crystal Semiconductor CS4630</li> <li>Genius Soundmaker 128 Value</li> <li>Hercules Game Theatre XP</li> <li>Turtle Beach Santa Cruz</li>
</ul>
<p>Some onboard CS4610 chips are accompanied by the CS423x ISA codec instead of the CS4297 AC97 codec. Such configurations are not supported by the <code>snd_csa</code> driver yet.</p> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_csa</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Seigo Tanimura &lt;<a href="mailto:tanimura@r.dl.itc.u-tokyo.ac.jp">tanimura@r.dl.itc.u-tokyo.ac.jp</a>&gt;</p>
