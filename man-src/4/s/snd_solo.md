---
title: "snd_solo(4)"
name: "snd_solo"
section: "4"
letter: "s"
url: "/docs/linux/man/4-snd_solo/"
description: "snd_solo – ESS Solo-1/1E PCI bridge device driver"
---

<p><code>snd_solo</code> – ESS Solo-1/1E PCI bridge device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device sound
device snd_solo</code></pre><h2>DESCRIPTION</h2>
<p>The <code>snd_solo</code> bridge driver allows the generic audio driver sound(4) to attach to the ESS Solo-1x PCI cards.</p> <h2>HARDWARE</h2>
<p>The <code>snd_solo</code> driver supports the following sound cards:</p>

<ul> <li>ESS Solo-1 (ES1938 Chipset)</li> <li>ESS Solo-1E (ES1946 Chipset)</li>
</ul>
<p>Note that older ESS ISA cards with ES18xx chipset are supported via snd_ess(4) and/or snd_sbc(4).</p> <h2>SEE ALSO</h2>
<p>sound(4)</p> <h2>HISTORY</h2>
<p>The <code>snd_solo</code> device driver first appeared in FreeBSD 4.1.</p> <h2>AUTHORS</h2>
<p>Cameron Grant &lt;<a href="mailto:cg@FreeBSD.org">cg@FreeBSD.org</a>&gt;</p>
