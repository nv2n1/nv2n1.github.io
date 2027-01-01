---
title: "aic(4)"
name: "aic"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aic/"
description: "aic – Adaptec AIC-6260 and AIC-6360 SCSI driver"
---

<p><code>aic</code> – Adaptec AIC-6260 and AIC-6360 SCSI driver</p> <h2>SYNOPSIS</h2>
<p>device aic</p><p>In /boot/device.hints: hint.aic.0.at="isa"</p><h2>DESCRIPTION</h2>
<p>The <code>aic</code> driver provides support for the Adaptec AIC-6260 and AIC-6360 SCSI controller chips. Many systems that use these controller chips do not have a boot ROM and therefore cannot be booted from.</p> <h2>HARDWARE</h2>
<p>The adapters supported by the <code>aic</code> driver include:</p>

<ul> <li>Adaptec AHA-1505 (ISA)</li> <li>Adaptec AHA-1510A, AHA-1510B (ISA)</li> <li>Adaptec AHA-1520A, AHA-1520B (ISA)</li> <li>Adaptec AHA-1522A, AHA-1522B (ISA)</li> <li>Adaptec AHA-1535 (ISA)</li> <li>Creative Labs SoundBlaster SCSI host adapter (ISA)</li> <li>Adaptec AHA-1460, AHA-1460B, AHA-1460C, AHA-1460D (PC Card)</li>
</ul> <h2>SEE ALSO</h2>
<p>aha(4), ahc(4), cd(4), ch(4), da(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), sa(4)</p> <h2>BUGS</h2>
<p>The driver does not work well with multiple devices on the SCSI bus. The driver works well with devices like CDROMs and Tape drives. The driver works not so well with disk drives. The PC Card version appears to work better than the ISA version, but that may be due to differing levels of testing of the devices.</p>
