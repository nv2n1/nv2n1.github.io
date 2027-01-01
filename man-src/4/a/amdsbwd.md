---
title: "amdsbwd(4)"
name: "amdsbwd"
section: "4"
letter: "a"
url: "/docs/linux/man/4-amdsbwd/"
description: "amdsbwd – device driver for the AMD southbridge watchdog timers"
---

<p><code>amdsbwd</code> – device driver for the AMD southbridge watchdog timers</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device amdsbwd</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>amdsbwd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>amdsbwd</code> driver provides watchdog(4) support for the watchdog timers present on the supported chipsets.</p> <h2>HARDWARE</h2>
<p>The <code>amdsbwd</code> driver supports the following chipsets:</p>

<ul> <li>AMD SB600/7x0/8x0/9x0 southbridges</li> <li>AMD Axx/Hudson/Bolton FCHs</li> <li>AMD FCHs integrated into Family 15h Models 60h-6Fh, 70h-7Fh Processors</li> <li>AMD FCHs integrated into Family 16h Models 00h-0Fh, 30h-3Fh Processors</li>
</ul> <h2>SEE ALSO</h2>
<p>watchdog(4), <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8), watchdogd(8), watchdog(9)</p> <h2>HISTORY</h2>
<p>The <code>amdsbwd</code> driver first appeared in FreeBSD 7.3 and FreeBSD 8.1.</p> <h2>AUTHORS</h2>
<p>The <code>amdsbwd</code> driver was written by Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;. This manual page was written by Andriy Gapon &lt;<a href="mailto:avg@FreeBSD.org">avg@FreeBSD.org</a>&gt;.</p>
