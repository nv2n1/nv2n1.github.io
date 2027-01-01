---
title: "wbwd(4)"
name: "wbwd"
section: "4"
letter: "w"
url: "/docs/linux/man/4-wbwd/"
description: "wbwd – device driver for Winbond/Nuvoton Super I/O chips watchdog timer"
---

<p><code>wbwd</code> – device driver for Winbond/Nuvoton Super I/O chips watchdog timer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device superio device wbwd</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>wbwd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>wbwd</code> driver provides watchdog(4) support for the watchdog interrupt timer present on at least the following Super I/O chips:</p>
<ul> <li>Winbond 83627HF/F/HG/G</li> <li>Winbond 83627S</li> <li>Winbond 83697HF</li> <li>Winbond 83697UG</li> <li>Winbond 83637HF</li> <li>Winbond 83627THF</li> <li>Winbond 83687THF</li> <li>Winbond 83627EHF</li> <li>Winbond 83627DHG</li> <li>Winbond 83627UHG</li> <li>Winbond 83667HG</li> <li>Winbond 83627DHG-P</li> <li>Winbond 83667HG-B</li> <li>Nuvoton NCT6775</li> <li>Nuvoton NCT6776</li> <li>Nuvoton NCT6102</li> <li>Nuvoton NCT6779</li> <li>Nuvoton NCT6791</li> <li>Nuvoton NCT6792</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The <code>wbwd</code> driver provides the following options as <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables.</p>
<dl> 
<dt><var>dev.wbwd.0.timeout_override</var></dt> 
<dd>This variable allows to program the timer to a value independent on the one provided by the watchdog(4) framework while still relying on the regular updates from e.g. watchdogd(8). This is particularly useful if your system provides multiple watchdogs and you want them to fire in a special sequence to trigger an NMI after a shorter period than the reset timeout for example. The value set must not be lower than the sleep time of watchdogd(8). A value of 0 disables this feature and the timeout value provided by watchdog(4) will be used.</dd> 
<dt><var>dev.wbwd.0.debug_verbose</var></dt> 
<dd>If set this sysctl will tell the driver to log its current state before and after the timer reset on each invocation from watchdog(9) to the kernel message buffer for debugging.</dd> 
<dt><var>dev.wbwd.0.debug</var></dt> 
<dd>This read-only value gives the state of some registers on last update.</dd>
</dl>
<p>The <code>wbwd</code> driver also provides further sysctl options that are hidden by default. See the source code for more information.</p> <h2>SEE ALSO</h2>
<p>superio(4) watchdog(4), device.hints(5), <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8), watchdogd(8), watchdog(9)</p> <h2>HISTORY</h2>
<p>The <code>wbwd</code> driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>This manual page was written by Bjoern A. Zeeb &lt;<a href="mailto:bz@FreeBSD.org">bz@FreeBSD.org</a>&gt;.</p>
