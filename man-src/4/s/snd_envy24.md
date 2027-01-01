---
title: "snd_envy24(4)"
name: "snd_envy24"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_envy24/"
description: "snd_envy24 – VIA Envy24 and compatible bridge device driver"
---

<p><code>snd_envy24</code> – VIA Envy24 and compatible bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_envy24 device snd_spicds</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_envy24_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_envy24</code> bridge driver allows the generic audio driver sound(4) to attach to VIA Envy24 (ICE1724 or VT1724 chipset) and compatible audio devices.</p> <h2>HARDWARE</h2>
<p>The <code>snd_envy24</code> driver supports the following audio devices:</p>

<ul> <li>M-Audio Audiophile 2496</li> <li>M-Audio Delta Dio 2496</li> <li>Terratec DMX 6fire</li>
</ul><p>Only analog playback is supported. Recording and other features of these cards are not supported.</p><h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_envy24</code> device driver first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>snd_envy24</code> driver was written by Katsurajima Naoto. This manual page was written by Alexander Leidinger &lt;<a href="mailto:netchild@FreeBSD.org">netchild@FreeBSD.org</a>&gt;.</p>
