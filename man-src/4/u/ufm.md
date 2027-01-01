---
title: "ufm(4)"
name: "ufm"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ufm/"
description: "ufm – USB driver for Cypress Semiconductor FM Radio"
---

<p><code>ufm</code> – USB driver for Cypress Semiconductor FM Radio</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ufm</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ufm_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>ufm</code> driver is not present in FreeBSD 13.0 and later.</p> <h2>DESCRIPTION</h2>
<p>The <code>ufm</code> driver provides support for the D-Link/GEMTEK FM tuner. The USB interface chip is the common Cypress 63001, and the tuner is a Philips TEA5757 radio chip that uses a serial interface to set the tuner parameters. This design is used in the D-Link DSB-R100 USB Radio.</p>
<p>The <code>ufm</code> device must be configured in the kernel, along with usb(4) and one of the uhci(4) or ohci(4) controllers.</p>
<p>Subsequently, the /dev/ufm0 device can be used by userland applications.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/ufm0</dt> 
<dd>blocking device node</dd>
</dl> <h2>SEE ALSO</h2>
<p>ohci(4), uhci(4), usb(4)</p> <h2>AUTHORS</h2>
<p>The <code>ufm</code> driver was written by M. Warner Losh &lt;<a href="mailto:imp@FreeBSD.org">imp@FreeBSD.org</a>&gt; for FreeBSD.</p>
