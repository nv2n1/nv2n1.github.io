---
title: "smbios(4)"
name: "smbios"
section: "4"
letter: "s"
url: "/docs/linux/man/4-smbios/"
description: "smbios – System Management BIOS"
---

<p><code>smbios</code> – System Management BIOS</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device smbios</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>smbios_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The System Management BIOS (SMBIOS) describes hardware components.</p> <h2>SEE ALSO</h2>
<p>efi(8)</p>
<p><cite>System Management BIOS (SMBIOS) Reference Specification, DMTF DSP0134.</cite></p> <h2>HISTORY</h2>
<p>The <code>smbios</code> device driver first appeared in FreeBSD 4.8.</p> <h2>AUTHORS</h2>
<p>The <code>smbios</code> device driver was written by Matthew N. Dodd &lt;<a href="mailto:winter@jurai.net">winter@jurai.net</a>&gt;. This manual page was written by <br/> Gordon Bergling &lt;<a href="mailto:gbergling@gmail.com">gbergling@gmail.com</a>&gt;.</p>
