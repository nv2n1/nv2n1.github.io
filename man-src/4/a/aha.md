---
title: "aha(4)"
name: "aha"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aha/"
description: "aha – Adaptec SCSI host adapter driver"
---

<p><code>aha</code> – Adaptec SCSI host adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device aha</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>aha_load="YES"</code></pre><p>In /boot/device.hints: hint.aha.0.at="isa"</p><h2>DESCRIPTION</h2>
<p>This driver provides access to the SCSI bus connected to the Adaptec AHA-154x SCSI host adapters. x is 0 for controllers without a floppy drive and 2 for controllers that have them.</p>
<p>One device hint entry for every card to be attached by the system is required. Specific values for the port address, IRQ, and DRQ may be specified. If wildcard values are used, the driver will query the device for its current settings and use those. If the port address is a wildcard, the driver consults an internal table of possible port address locations and attaches to the first unattached card it finds. The possible port addresses for this card are 0x330, 0x334, 0x230, 0x234, 0x130, and 0x134.</p> <h2>HARDWARE</h2>
<p>The <code>aha</code> driver supports the following SCSI host adapters:</p>

<ul> <li>Adaptec AHA-154xB</li> <li>Adaptec AHA-154xC</li> <li>Adaptec AHA-154xCF</li> <li>Adaptec AHA-154xCP</li> <li>DTC 3290 SCSI controller in 1542 emulation mode</li> <li>Tekram SCSI controllers in 154x emulation mode</li>
</ul> <h2>SEE ALSO</h2>
<p>ahc(4), aic(4), cd(4), da(4), sa(4), scsi(4)</p> <h2>AUTHORS</h2>
<p>The <code>aha</code> driver was ported by M. Warner Losh from the <code>bt</code> driver written by Justin T. Gibbs.</p> <h2>BUGS</h2>
<p>The AHA-154xA card does not support residuals on data transfers. As a result, this card is no longer supported.</p>
<p>There have been some reports that the AHA-154xB does not work well under heavy load.</p>
<p>The AHA-154xCP is a plug and play controller. However, its resources are set using the on-board BIOS and cannot be moved. Failures to attached for this card are often caused when the resources set in the BIOS conflict.</p>
