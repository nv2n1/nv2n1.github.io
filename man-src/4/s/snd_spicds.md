---
title: "snd_spicds(4)"
name: "snd_spicds"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_spicds/"
description: "snd_spicds – I2S SPI audio codec driver"
---

<p><code>snd_spicds</code> – I2S SPI audio codec driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device snd_spicds</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_spicds_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_spicds</code> I2S codec driver is used by several sound drivers for soundcards which use the supported codec chips.</p> <h2>HARDWARE</h2>
<p>The <code>snd_spicds</code> driver supports the following codecs:</p>

<ul> <li>AK4358</li> <li>AK4381</li> <li>AK4396</li> <li>AK4524</li> <li>AK4528</li> <li>WM8770</li>
</ul> <h2>SEE ALSO</h2>
<p>snd_envy24(4), snd_envy24ht(4), sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_spicds</code> device driver first appeared in FreeBSD 6.3.</p> <h2>AUTHORS</h2>
<p>The <code>snd_spicds</code> driver was written by Konstantin Dimitrov based upon the snd_envy24(4) driver. This manual page was written by Alexander Leidinger &lt;<a href="mailto:netchild@FreeBSD.org">netchild@FreeBSD.org</a>&gt;.</p>
