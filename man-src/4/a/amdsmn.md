---
title: "amdsmn(4)"
name: "amdsmn"
section: "4"
letter: "a"
url: "/docs/linux/man/4-amdsmn/"
description: "amdsmn – device driver for AMD processor System Management Network"
---

<p><code>amdsmn</code> – device driver for AMD processor System Management Network</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device amdsmn</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>amdsmn_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>amdsmn</code> driver provides support for resources on the System Management Network bus in AMD Family 17h processors.</p> <h2>SEE ALSO</h2>
<p>loader(8)</p> <h2>HISTORY</h2>
<p>The <code>amdsmn</code> driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>Conrad Meyer &lt;<a href="mailto:cem@FreeBSD.org">cem@FreeBSD.org</a>&gt;</p>
