---
title: "snd_gusc(4)"
name: "snd_gusc"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_gusc/"
description: "snd_gusc – Gravis UltraSound ISA bridge device driver"
---

<p><code>snd_gusc</code> – Gravis UltraSound ISA bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_gusc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_gusc_load="YES"</code></pre><p>Non-PnP cards require the following lines in device.hints(5):</p><pre><code>hint.gusc.0.at="isa"
hint.gusc.0.port="0x220"
hint.gusc.0.irq="5"
hint.gusc.0.drq="1"
hint.gusc.0.flags="0x13"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_gusc</code> bridge driver allows the generic audio driver sound(4) to attach to Gravis UltraSound sound cards.</p>
<p>The value of flags specifies the secondary DMA channel. If the secondary DMA channel is C, set the flags to (C | 0x10). For a sound card without the secondary DMA channel, the flags should be set to zero.</p> <h2>HARDWARE</h2>
<p>The <code>snd_gusc</code> driver supports the following sound cards:</p>

<ul> <li>Gravis UltraSound MAX</li> <li>Gravis UltraSound PnP</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>xxx: gus pcm not attached, out of memory</dt> 
<dd>There are not enough memory to drive the device.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_gusc</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Ville-Pertti Keinonen &lt;<a href="mailto:will@iki.fi">will@iki.fi</a>&gt; <br/> Seigo Tanimura &lt;<a href="mailto:tanimura@r.dl.itc.u-tokyo.ac.jp">tanimura@r.dl.itc.u-tokyo.ac.jp</a>&gt;</p> <h2>BUGS</h2>
<p>Recording pcm sound data is not supported yet.</p>
