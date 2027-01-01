---
title: "snd_envy24ht(4)"
name: "snd_envy24ht"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_envy24ht/"
description: "snd_envy24ht – VIA Envy24HT and compatible bridge device driver"
---

<p><code>snd_envy24ht</code> – VIA Envy24HT and compatible bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_envy24ht device snd_spicds</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_envy24ht_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_envy24ht</code> bridge driver allows the generic audio driver sound(4) to attach to VIA Envy24HT (ICE1724 or VT1724 chipset) and compatible audio devices.</p> <h2>HARDWARE</h2>
<p>The <code>snd_envy24ht</code> driver supports the following audio devices:</p>

<ul> <li>Audiotrak Prodigy 7.1</li> <li>Audiotrak Prodigy 7.1 LT</li> <li>Audiotrak Prodigy 7.1 XT</li> <li>Audiotrak Prodigy HD2</li> <li>ESI Juli@</li> <li>ESI Juli@ XTe</li> <li>M-Audio Audiophile 192</li> <li>M-Audio Revolution 5.1</li> <li>M-Audio Revolution 7.1</li> <li>Terratec Aureon 5.1 Sky</li> <li>Terratec Aureon 7.1 Space</li> <li>Terratec Aureon 7.1 Universe</li> <li>Terratec PHASE 22</li> <li>Terratec PHASE 28</li>
</ul><p>Only analog playback is supported. Recording and other features of these cards are not supported.</p><h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_envy24ht</code> device driver first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>snd_envy24ht</code> driver was written by Konstantin Dimitrov based upon the snd_envy24(4) driver. This manual page was written by Alexander Leidinger &lt;<a href="mailto:netchild@FreeBSD.org">netchild@FreeBSD.org</a>&gt;.</p>
