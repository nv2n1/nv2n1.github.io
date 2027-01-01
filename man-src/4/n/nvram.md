---
title: "nvram(4)"
name: "nvram"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nvram/"
description: "nvram – non-volatile RAM"
---

<p><code>nvram</code> – non-volatile RAM</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device nvram</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>nvram_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nvram</code> driver provides access to BIOS configuration NVRAM on i386 and amd64 systems.</p>
<p>PC motherboard uses a small non-volatile memory to store BIOS settings which is usually part of its clock chip and sometimes referred as “CMOS SRAM”. This driver exposes bytes 14 through 128 of the NVRAM, or a total of 114 bytes, at offset zero of the device file /dev/nvram.</p>
<p>This driver is useful for cloning machines that shares the same hardware configuration and need same BIOS setting tweaks.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The BIOS NVRAM's bytes 16 through 31 are checksummed at byte 32. This driver <i>does not</i> take care for these checksums.</p> <h2>EXAMPLES</h2>
<p>Backup existing BIOS NVRAM to nvram.bin:</p>

<p><code>dd if=/dev/nvram of=nvram.bin</code></p>
<p>Restore BIOS NVRAM from nvram.bin:</p>

<p><code>dd if=nvram.bin of=/dev/nvram</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dd/">dd</a>(1)</p> <h2>HISTORY</h2>
<p>The <code>nvram</code> device driver first appeared in FreeBSD 6.4.</p> <h2>AUTHORS</h2>
<p>The <code>nvram</code> device driver was written by Peter Wemm. This manual page was written by Xin LI.</p>
