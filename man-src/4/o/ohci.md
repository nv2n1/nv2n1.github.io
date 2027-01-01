---
title: "ohci(4)"
name: "ohci"
section: "4"
letter: "o"
url: "/docs/linux/man/4-ohci/"
description: "ohci – OHCI USB Host Controller driver"
---

<p><code>ohci</code> – OHCI USB Host Controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device ohci</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ohci</code> driver provides support for OHCI-type PCI based USB controllers.</p> <h2>HARDWARE</h2>
<p>The <code>ohci</code> driver supports all OHCI v1.0 compliant controllers including:</p>

<ul> <li>AcerLabs M5237 (Aladdin-V)</li> <li>AMD-756</li> <li>OPTi 82C861 (FireLink)</li> <li>NEC uPD 9210</li> <li>CMD Tech 670 (USB0670)</li> <li>CMD Tech 673 (USB0673)</li> <li>NVIDIA nForce3</li> <li>Sun PCIO-2 (RIO USB)</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.ohci.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ehci(4), uhci(4), xhci(4)</p> <h2>HISTORY</h2>
<p>The <code>ohci</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>ohci</code> driver was written by Lennart Augustsson &lt;<a href="mailto:augustss@carlstedt.se">augustss@carlstedt.se</a>&gt; for the NetBSD project.</p>
