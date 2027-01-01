---
title: "snd_maestro3(4)"
name: "snd_maestro3"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_maestro3/"
description: "snd_maestro3 – ESS Maestro3/Allegro-1 bridge device driver"
---

<p><code>snd_maestro3</code> – ESS Maestro3/Allegro-1 bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_maestro3</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_maestro3_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_maestro3</code> driver provides support for the ESS Maestro3 and Allegro-1 sound chips under the PCM framework. These chips are mostly found in laptop computers and feature an AC97 mixer, a multi-channel sample rate converter that can mix up to four digital audio streams in hardware, recording support, and external volume control buttons.</p>
<p>The firmware for the sound processor is licensed under the GNU Public License, and thus this driver is not included in the default GENERIC kernel.</p> <h2>HARDWARE</h2>
<p>The <code>snd_maestro3</code> driver supports the following audio devices:</p>

<ul> <li>ESS Technology Allegro-1</li> <li>ESS Technology Maestro3</li>
</ul> <h2>DIAGNOSTICS</h2>
<p>The hardware volume control buttons can be connected to two different pin sets (GPIO or GD) on the chip, depending on the manufacturer. The driver has no way of determining this configuration, so a hint may be used to override the default guess. The default setting for hardware volume control assumes that GD pins are wired to control the hardware volume. For systems that have the GPIO pins wired to the hardware volume control buttons, add the line “<code>hint.pcm.0.hwvol_config=&quot;0&quot;</code>” to the file /boot/device.hints to override the default setting.</p> <h2>SEE ALSO</h2>
<p>sound(4), <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5)</p> <h2>HISTORY</h2>
<p>The <code>snd_maestro3</code> driver first appeared in FreeBSD 4.3.</p> <h2>AUTHORS</h2>
<p>Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt; <br/> Darrel Anderson &lt;<a href="mailto:anderson@cs.duke.edu">anderson@cs.duke.edu</a>&gt;</p>
