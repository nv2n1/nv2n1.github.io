---
title: "itwd(4)"
name: "itwd"
section: "4"
letter: "i"
url: "/docs/linux/man/4-itwd/"
description: "itwd – device driver for ITE Super I/O chips watchdog timer"
---

<p><code>itwd</code> – device driver for ITE Super I/O chips watchdog timer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device superio device itwd</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>itwd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>itwd</code> driver provides watchdog(4) support for the watchdog timer present on at least the following Super I/O chips:</p>
<ul> <li>IT8721F</li> <li>IT8728F</li> <li>IT8771F</li>
</ul> <h2>SEE ALSO</h2>
<p>superio(4) watchdog(4), device.hints(5), <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8), watchdogd(8), watchdog(9)</p> <h2>AUTHORS</h2>
<p>This manual page was written by Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;.</p>
