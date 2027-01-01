---
title: "ichwd(4)"
name: "ichwd"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ichwd/"
description: "ichwd – device driver for the Intel ICH watchdog interrupt timer"
---

<p><code>ichwd</code> – device driver for the Intel ICH watchdog interrupt timer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ichwd</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ichwd_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ichwd</code> driver provides watchdog(4) support for the watchdog interrupt timer present on all Intel ICH motherboard chipsets.</p>
<p>The ICH WDT counts down in ticks of approximately 0.6 seconds; the exact value depends on hardware quality and environmental factors. Supported watchdog intervals range from 2 to 63 ticks.</p>
<p>Note that on some ICH-based systems, the WDT may be present but disabled, either in hardware or by the BIOS. The <code>ichwd</code> driver attempts to detect this condition and will refuse to attach if it believes the WDT is disabled.</p> <h2>SEE ALSO</h2>
<p>watchdog(4), <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8), watchdogd(8), watchdog(9)</p>
<p><cite>Using the Intel ICH Family Watchdog Timer (WDT), Intel Application Note AP-725, Document Number 292273-001.</cite></p> <h2>HISTORY</h2>
<p>The <code>ichwd</code> driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>ichwd</code> driver was written by Wm. Daryl Hawkins &lt;<a href="mailto:dhawkins@tamu.edu">dhawkins@tamu.edu</a>&gt; of Texas A&amp;M University and Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;. This manual page was written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;.</p>
