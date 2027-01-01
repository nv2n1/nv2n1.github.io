---
title: "pst(4)"
name: "pst"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pst/"
description: "pst – device driver for Promise Supertrak SX6000"
---

<p><code>pst</code> – device driver for Promise Supertrak SX6000</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device pst</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>pst_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>This driver is for the Promise Supertrak SX6000 ATA hardware RAID controller. It supports (in hardware) RAID levels 0, 1, 0+1, 3, 5 and JBOD on up to 6 ATA disk drives, including automatic rebuild and hotswap, and supports signalling disk status on LEDs on Promise Superswap disk enclosures. The Supertrak line of controllers does not support non-disk devices.</p> <h2>HARDWARE</h2>
<p>The <code>pst</code> driver supports the Promise Supertrak SX6000 ATA hardware RAID controller.</p> <h2>NOTES</h2>
<p>The <code>pst</code> driver does not support manipulating the RAID from the OS, RAIDs need to be set up from the onboard BIOS. However, hot swap, hot spare, and automatic rebuilds are supported without a reboot.</p> <h2>HISTORY</h2>
<p>The <code>pst</code> driver first appeared in FreeBSD 4.7.</p> <h2>AUTHORS</h2>
<p>The <code>pst</code> driver and man page was written by Søren Schmidt &lt;<a href="mailto:sos@FreeBSD.org">sos@FreeBSD.org</a>&gt;.</p>
