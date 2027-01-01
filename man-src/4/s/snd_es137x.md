---
title: "snd_es137x(4)"
name: "snd_es137x"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_es137x/"
description: "snd_es137x – Ensoniq AudioPCI ES137x bridge device driver"
---

<p><code>snd_es137x</code> – Ensoniq AudioPCI ES137x bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_es137x</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_es137x_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_es137x</code> bridge driver allows the generic audio driver sound(4) to attach to the Ensoniq 137x audio cards.</p> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available in addition to those available to all sound(4) devices:</p> <dl> 
<dt><var>hw.snd.pcm%d.latency_timer</var></dt> 
<dd>Controls the PCI latency timer setting. Increasing this value will solve most popping and crackling issues (especially on VIA motherboards).</dd> 
<dt><var>hw.snd.pcm%d.spdif_enabled</var></dt> 
<dd>Enables S/PDIF output on the primary playback channel. This <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable is available only if the device is known to support S/PDIF output.</dd> 
<dt><var>dev.pcm.%d.polling</var></dt> 
<dd>Experimental polling mode, where the driver operates by querying the device state on each tick using callout(9). Polling is disabled by default. Do not enable it unless you are facing weird interrupt problems or if the device cannot generate interrupts at all.</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>snd_es137x</code> driver supports the following sound cards:</p>

<ul> <li>Creative CT5880-A</li> <li>Creative CT5880-C</li> <li>Creative CT5880-D</li> <li>Creative CT5880-E</li> <li>Creative SB AudioPCI CT4730</li> <li>Ensoniq AudioPCI ES1370</li> <li>Ensoniq AudioPCI ES1371-A</li> <li>Ensoniq AudioPCI ES1371-B</li> <li>Ensoniq AudioPCI ES1373-A</li> <li>Ensoniq AudioPCI ES1373-B</li> <li>Ensoniq AudioPCI ES1373-8</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_es137x</code> device driver first appeared in FreeBSD 4.0.</p> <h2>AUTHORS</h2>
<p>Russell Cattelan &lt;<a href="mailto:cattelan@thebarn.com">cattelan@thebarn.com</a>&gt; <br/> Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt; <br/> Joachim Kuebart <br/> Jonathan Noack &lt;<a href="mailto:noackjr@alumni.rice.edu">noackjr@alumni.rice.edu</a>&gt;</p>
