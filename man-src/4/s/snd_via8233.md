---
title: "snd_via8233(4)"
name: "snd_via8233"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_via8233/"
description: "snd_via8233 – VIA Technologies VT8233 bridge device driver"
---

<p><code>snd_via8233</code> – VIA Technologies VT8233 bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_via8233</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_via8233_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_via8233</code> bridge driver allows the generic audio driver, sound(4), to attach to the VIA VT8233 audio devices. These audio chipsets are integrated in the southbridge on many VIA based motherboards.</p> <h3>Runtime Configuration</h3>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are available in addition to those available to all sound(4) devices:</p> <dl> 
<dt><var>dev.pcm.%d.polling</var></dt> 
<dd>Experimental polling mode, where the driver operates by querying the device state on each tick using callout(9). Polling is disabled by default. Do not enable it unless you are facing weird interrupt problems or if the device cannot generate interrupts at all.</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>snd_via8233</code> driver supports the following audio chipsets:</p>

<ul> <li>VIA VT8233</li> <li>VIA VT8233A</li> <li>VIA VT8233C</li> <li>VIA VT8235</li> <li>VIA VT8237</li> <li>VIA VT8251</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_via8233</code> device driver first appeared in FreeBSD 4.7.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Joel Dahl &lt;<a href="mailto:joel@FreeBSD.org">joel@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>The <code>snd_via8233</code> driver does not support S/PDIF. There is partial support in the code, so implementing it should be fairly easy if the right hardware is available.</p>
