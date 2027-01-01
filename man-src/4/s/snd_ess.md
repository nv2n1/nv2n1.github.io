---
title: "snd_ess(4)"
name: "snd_ess"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_ess/"
description: "snd_ess – Ensoniq ESS ISA PnP/non-PnP bridge device driver"
---

<p><code>snd_ess</code> – Ensoniq ESS ISA PnP/non-PnP bridge device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device sound device snd_ess device snd_sbc</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>snd_ess_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_ess</code> bridge driver allows the generic audio driver sound(4) to attach to the ESS ISA sound cards.</p> <h2>HARDWARE</h2>
<p>The <code>snd_ess</code> driver supports the following sound cards:</p>

<ul> <li>Ensoniq ESS ISA PnP/non-PnP</li>
</ul> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_ess</code> device driver first appeared in FreeBSD 4.1.</p> <h2>AUTHORS</h2>
<p>Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt; <br/> Luigi Rizzo &lt;<a href="mailto:luigi@FreeBSD.org">luigi@FreeBSD.org</a>&gt;</p>
