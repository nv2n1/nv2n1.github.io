---
title: "snd_maestro(4)"
name: "snd_maestro"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_maestro/"
description: "snd_maestro – ESS Maestro bridge device driver"
---

<p><code>snd_maestro</code> – ESS Maestro bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_maestro</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_maestro_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_maestro</code> bridge driver allows the generic audio driver sound(4) to attach to ESS Maestro based sound chips. This chipset is very popular in notebook computers, but it is also very used in a wide selection of cheap OEM sound cards.</p> <h2>HARDWARE</h2>
<p>The <code>snd_maestro</code> driver supports the following PCI sound cards:</p>

<ul> <li>ESS Technology Maestro-1</li> <li>ESS Technology Maestro-2</li> <li>ESS Technology Maestro-2E</li>
</ul> <h2>SEE ALSO</h2>
<p>snd_maestro3(4), sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_maestro</code> device driver first appeared in FreeBSD 4.2.</p>
<p>This driver will be removed in a future version of the FreeBSD base system.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Jorge Mario G. Mazo &lt;<a href="mailto:jgutie11@eafit.edu.co">jgutie11@eafit.edu.co</a>&gt;.</p>
