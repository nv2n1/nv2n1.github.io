---
title: "snd_emu10k1(4)"
name: "snd_emu10k1"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_emu10k1/"
description: "snd_emu10k1 – SoundBlaster Live! and Audigy PCI bridge device driver"
---

<p><code>snd_emu10k1</code> – SoundBlaster Live! and Audigy PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_emu10k1</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_emu10k1_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_emu10k1</code> bridge driver allows the generic audio driver sound(4) to attach to the SoundBlaster Live! and Audigy audio cards.</p>
<p>Digital output is supported by default.</p> <h2>HARDWARE</h2>
<p>The <code>snd_emu10k1</code> driver supports the following sound cards:</p>

<ul> <li>Creative SoundBlaster Live! (EMU10K1 Chipset)</li> <li>Creative SoundBlaster Audigy (EMU10K2 Chipset)</li> <li>Creative SoundBlaster Audigy 2 (EMU10K2 Chipset)</li> <li>Creative SoundBlaster Audigy 2 (EMU10K3 Chipset)</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_emu10k1</code> device driver first appeared in FreeBSD 4.1.</p> <h2>AUTHORS</h2>
<p>David O'Brien &lt;<a href="mailto:obrien@FreeBSD.org">obrien@FreeBSD.org</a>&gt; <br/> Orlando Bassotto &lt;<a href="mailto:orlando.bassotto@ieo-research.it">orlando.bassotto@ieo-research.it</a>&gt; <br/> Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>Fancy features like DD5.1 output are not supported.</p>
