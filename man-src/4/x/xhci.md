---
title: "xhci(4)"
name: "xhci"
section: "4"
letter: "x"
url: "/docs/linux/man/4-xhci/"
description: "xhci – USB eXtensible Host Controller driver"
---

<p><code>xhci</code> – USB eXtensible Host Controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device xhci</code></pre><h2>DESCRIPTION</h2>
<p>The <code>xhci</code> driver provides support for the USB eXtensible Host Controller Interface, which allows use of USB 1.0, 2.0 and 3.0 devices on the same USB port.</p>
<p>The XHCI controller supports USB connection speeds up to 5.0Gbps when using a USB 3.0 compliant device.</p> <h2>HARDWARE</h2>
<p>The <code>xhci</code> driver supports XHCI compatible controllers having PCI class 12 (serial bus), subclass 3 (USB) and programming interface 48 (XHCI).</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.xhci.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ehci(4), ohci(4), uhci(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>xhci</code> device driver first appeared in FreeBSD 8.2.</p>
