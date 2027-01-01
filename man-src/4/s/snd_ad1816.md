---
title: "snd_ad1816(4)"
name: "snd_ad1816"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_ad1816/"
description: "snd_ad1816 – Analog Devices AD1816 ISA bridge device driver"
---

<p><code>snd_ad1816</code> – Analog Devices AD1816 ISA bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_ad1816</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_ad1816_load="YES"</code></pre><p>Non-PnP cards require the following lines in device.hints(5):</p><pre><code>hint.pcm.0.at="isa"
hint.pcm.0.irq="10"
hint.pcm.0.drq="1"
hint.pcm.0.flags="0x0"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_ad1816</code> bridge driver allows the generic audio driver sound(4) to attach to the AD1816 sound card.</p> <h2>HARDWARE</h2>
<p>The <code>snd_ad1816</code> driver supports the following sound cards:</p>

<ul> <li>Analog Devices AD1816</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_ad1816</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt; <br/> Luigi Rizzo &lt;<a href="mailto:luigi@FreeBSD.org">luigi@FreeBSD.org</a>&gt; <br/> Hannu Savolainen</p>
