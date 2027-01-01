---
title: "snd_mss(4)"
name: "snd_mss"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_mss/"
description: "snd_mss – Microsoft Sound System ISA PnP/non-PnP bridge device driver"
---

<p><code>snd_mss</code> – Microsoft Sound System ISA PnP/non-PnP bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_mss</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_mss_load="YES"</code></pre><p>Non-PnP cards require the following lines in device.hints(5):</p><pre><code>hint.pcm.0.at="isa"
hint.pcm.0.irq="10"
hint.pcm.0.drq="1"
hint.pcm.0.flags="0x0"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_mss</code> bridge driver allows the generic audio driver, sound(4), to attach to the supported audio devices.</p> <h2>HARDWARE</h2>
<p>The <code>snd_mss</code> driver supports the following audio devices:</p>

<ul> <li>AD1845</li> <li>AD1848</li> <li>Aztech 2320</li> <li>CMedia CMI8330</li> <li>Crystal Semiconductor CS4231</li> <li>Crystal Semiconductor CS4232</li> <li>Crystal Semiconductor CS4234</li> <li>Crystal Semiconductor CS4235</li> <li>Crystal Semiconductor CS4236</li> <li>Crystal Semiconductor CS4237</li> <li>ENSONIQ SoundscapeVIVO ENS4081</li> <li>NeoMagic 256AV (non-AC97)</li> <li>OPTi 924</li> <li>OPTi 925</li> <li>OPTi 930</li> <li>OPTi 931</li> <li>OPTi 933</li> <li>Yamaha OPL-SA2</li> <li>Yamaha OPL-SA3</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_mss</code> device driver first appeared in FreeBSD 2.2.6.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p>
