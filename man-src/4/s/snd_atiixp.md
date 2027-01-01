---
title: "snd_atiixp(4)"
name: "snd_atiixp"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_atiixp/"
description: "snd_atiixp – ATI IXP bridge device driver"
---

<p><code>snd_atiixp</code> – ATI IXP bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_atiixp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_atiixp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_atiixp</code> bridge driver allows the generic audio driver, sound(4), to attach to ATI IXP audio devices. This driver supports 16bit playback and recording, and 32bit native playback and recording.</p> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available in addition to those available to all sound(4) devices:</p> <dl> 
<dt><var>dev.pcm.%d.polling</var></dt> 
<dd>Experimental polling mode, where the driver operates by querying the device state on each tick using callout(9). Polling is disabled by default. Do not enable it unless you are facing weird interrupt problems or if the device cannot generate interrupts at all.</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>snd_atiixp</code> driver supports the following audio chipsets:</p>

<ul> <li>ATI IXP 200</li> <li>ATI IXP 300</li> <li>ATI IXP 400</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_atiixp</code> device driver first appeared in FreeBSD 6.1.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>snd_atiixp</code> driver does not support S/PDIF, but implementing it should be fairly easy if the right hardware is available.</p>
<p>32bit native recording is broken on some hardware.</p>
