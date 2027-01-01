---
title: "snd_cmi(4)"
name: "snd_cmi"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_cmi/"
description: "snd_cmi – CMedia CMI8338/CMI8738 PCI bridge device driver"
---

<p><code>snd_cmi</code> – CMedia CMI8338/CMI8738 PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_cmi</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_cmi_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_cmi</code> bridge driver allows the generic audio driver sound(4) to attach to the CMedia CMI8338/CMI8738 audio cards.</p> <h2>HARDWARE</h2>
<p>The <code>snd_cmi</code> driver supports the following sound cards:</p>

<ul> <li>CMedia CMI8338A</li> <li>CMedia CMI8338B</li> <li>CMedia CMI8738</li> <li>CMedia CMI8738B</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_cmi</code> device driver first appeared in FreeBSD 4.3.</p> <h2>AUTHORS</h2>
<p>Orion Hodson &lt;<a href="mailto:O.Hodson@cs.ucl.ac.uk">O.Hodson@cs.ucl.ac.uk</a>&gt;</p>
