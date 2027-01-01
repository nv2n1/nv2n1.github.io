---
title: "tpm(4)"
name: "tpm"
section: "4"
letter: "t"
url: "/docs/linux/man/4-tpm/"
description: "tpm – Trusted Platform Module"
---

<p><code>tpm</code> – Trusted Platform Module</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device tpm</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>tpm_load="YES"</code></pre><p>In /boot/device.hints: hint.tpm.0.at="isa" hint.tpm.0.maddr="0xfed40000" hint.tpm.0.msize="0x5000" hint.tpm.1.at="isa" hint.tpm.1.maddr="0xfed40000" hint.tpm.1.msize="0x1000"</p><h2>DESCRIPTION</h2>
<p>The <code>tpm</code> driver provides support for various trusted platform modules (TPM) that can store cryptographic keys.</p>
<p>Supported modules:</p>

<ul> <li>Atmel 97SC3203</li> <li>Broadcom BCM0102</li> <li>Infineon IFX SLD 9630 TT 1.1 and IFX SLB 9635 TT 1.2</li> <li>Intel INTC0102</li> <li>Sinosun SNS SSX35</li> <li>STM ST19WP18</li> <li>Winbond WEC WPCT200</li>
</ul>
<p>The driver can be configured to use an IRQ by providing a free ISA interrupt vector in /boot/device.hints.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-intro/">intro</a>(4), device.hints(5), config(8)</p>
<p>The homepage of the BSSSD project, which developed the original <code>tpm</code> driver: <a href="http://bsssd.sourceforge.net/">http://bsssd.sourceforge.net/</a>.</p>
<p>TPM main specification can be found at: <a href="https://trustedcomputinggroup.org/resource/tpm-main-specification/">https://trustedcomputinggroup.org/resource/tpm-main-specification/</a>.</p> <h2>STANDARDS</h2>
<p>TPM Main Specification Level 2 Version 1.2:</p>
<ul> <li><cite>ISO/IEC, 11889-1:2009, Information technology -- Trusted Platform Module -- Part 1: Overview, <a href="https://www.iso.org/standard/50970.html">https://www.iso.org/standard/50970.html</a>.</cite></li> <li><cite>ISO/IEC, 11889-2:2009, Information technology -- Trusted Platform Module -- Part 2: Design principles, <a href="https://www.iso.org/standard/50971.html">https://www.iso.org/standard/50971.html</a>.</cite></li> <li><cite>ISO/IEC, 11889-3:2009, Information technology -- Trusted Platform Module -- Part 3: Structures, <a href="https://www.iso.org/standard/50972.html">https://www.iso.org/standard/50972.html</a>.</cite></li>
</ul> <h2>HISTORY</h2>
<p>The <code>tpm</code> driver first appeared in FreeBSD 8.2 and was later added to OpenBSD 6.1.</p> <h2>AUTHORS</h2>
<p>The <code>tpm</code> driver was written by Michael Shalayeff and Hans-Joerg Hoexer.</p>
