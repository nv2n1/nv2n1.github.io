---
title: "uhci(4)"
name: "uhci"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uhci/"
description: "uhci – UHCI USB Host Controller driver"
---

<p><code>uhci</code> – UHCI USB Host Controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device uhci</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uhci</code> driver provides support for UHCI-type PCI based USB controllers.</p> <h2>HARDWARE</h2>
<p>The <code>uhci</code> driver supports all UHCI v1.1 compliant controllers including:</p>

<ul> <li>Intel 82371AB/EB (PIIX4)</li> <li>Intel 82371SB (PIIX3)</li> <li>VIA 83C572</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.uhci.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ehci(4), ohci(4), xhci(4)</p> <h2>HISTORY</h2>
<p>The <code>uhci</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>uhci</code> driver was written by Lennart Augustsson &lt;<a href="mailto:augustss@carlstedt.se">augustss@carlstedt.se</a>&gt; for the NetBSD project.</p>
