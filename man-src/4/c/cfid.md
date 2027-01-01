---
title: "cfid(4)"
name: "cfid"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cfid/"
description: "cfi, cfid – driver for Common Flash Interface (CFI) NOR flash"
---

<p><code>cfi</code>, <code>cfid</code> – driver for Common Flash Interface (CFI) NOR flash</p> <h2>SYNOPSIS</h2>
<p>device cfi device cfid options CFI_SUPPORT_STRATAFLASH options CFI_ARMEDANDDANGEROUS</p><p>In /boot/device.hints: hint.cfi.0.at="nexus0" hint.cfi.0.maddr=0x74000000 hint.cfi.0.msize=0x4000000</p><pre><code>In DTS file:
flash@74000000 {
compatible = "cfi-flash";
reg = &lt;0x74000000 0x4000000&gt;;
};</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cfi</code> device driver provides a management interface to NOR flash devices supporting the Common Flash Interface (CFI) specification. Its companion device <code>cfid</code> provides a geom(4) disk interface to the device.</p>
<p>Special support for features of the Intel StrataFlash line are available with the <code>CFI_SUPPORT_STRATAFLASH</code> kernel option. Additional support for write-once bits to switch part of Intel StrataFlash devices to read-only can be enabled by the <code>CFI_ARMEDANDDANGEROUS</code> kernel option.</p> <h2>SEE ALSO</h2>
<p>led(4)</p> <h2>HISTORY</h2>
<p>The <code>cfi</code> device driver first appeared in FreeBSD 8.0.</p> <h2>AUTHORS</h2>
<p>The <code>cfi</code> driver was written by Juniper Networks with StrataFlash support by <br/> Sam Leffler. This manual page was written by SRI International and the University of Cambridge Computer Laboratory under DARPA/AFRL contract (FA8750-10-C-0237) (“CTSRD”), as part of the DARPA CRASH research programme.</p>
