---
title: "viawd(4)"
name: "viawd"
section: "4"
letter: "v"
url: "/docs/linux/man/4-viawd/"
description: "viawd – device driver for VIA south bridge watchdog timer"
---

<p><code>viawd</code> – device driver for VIA south bridge watchdog timer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device viawd</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>viawd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>viawd</code> driver provides watchdog(4) support for the watchdog interrupt timer present on VIA south bridge chipset (VT8251, CX700, VX800, VX855, VX900).</p>
<p>The VIA south bridge have a built-in watchdog timer, which can be enabled and disabled by user's program and set between 1 to 1023 seconds.</p>
<p>The <code>viawd</code> driver when unloaded with running watchdog will reschedule the watchdog to 5 minutes.</p> <h2>SEE ALSO</h2>
<p>watchdog(4), <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8), watchdogd(8), watchdog(9)</p> <h2>HISTORY</h2>
<p>The <code>viawd</code> driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>viawd</code> driver and this manual page were written by Fabien Thomas &lt;<a href="mailto:fabient@FreeBSD.org">fabient@FreeBSD.org</a>&gt;.</p>
