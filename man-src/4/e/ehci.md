---
title: "ehci(4)"
name: "ehci"
section: "4"
letter: "e"
url: "/docs/linux/man/4-ehci/"
description: "ehci – USB Enhanced Host Controller driver"
---

<p><code>ehci</code> – USB Enhanced Host Controller driver</p> <h2>SYNOPSIS</h2>
<pre><code>device ehci</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ehci</code> driver provides support for the USB Enhanced Host Controller Interface, which is used by USB 2.0 controllers.</p>
<p>EHCI controllers are peculiar in that they can only handle the USB 2.0 protocol. This means that they normally have one or more companion controllers (i.e., ohci(4) or uhci(4)) handling USB 1.x devices. Consequently each USB connector is electrically connected to two USB controllers. The handling of this is totally automatic, but can be noticed since USB 1.x and USB 2.0 devices plugged in to the same connector appear to connect to different USB buses.</p> <h2>LOADER TUNABLES</h2>
<p>When the kernel has been compiled with <code>options USB_DEBUG</code>, some tunables become available that affect the behavior of <code>ehci</code>. These tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.usb.ehci.lostintrbug</var></dt> 
<dd>This tunable enables the lost interrupt quirk. The default value is 0 (off).</dd> 
<dt><var>hw.usb.ehci.iaadbug</var></dt> 
<dd>This tunable enables the EHCI doorbell quirk. The default value is 0 (off).</dd> 
<dt><var>hw.usb.ehci.no_hs</var></dt> 
<dd>This tunable disables USB devices to attach like HIGH-speed ones and will force all attached devices to attach to the FULL- or LOW-speed companion controller. The default value is 0 (off).</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>hw.usb.ehci.debug</var></dt> 
<dd>Debug output level, where 0 is debugging disabled and larger values increase debug message verbosity. Default is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ohci(4), uhci(4), usb(4), xhci(4)</p> <h2>HISTORY</h2>
<p>The <code>ehci</code> device driver first appeared in FreeBSD 5.1.</p>
