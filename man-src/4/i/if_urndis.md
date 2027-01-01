---
title: "if_urndis(4)"
name: "if_urndis"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_urndis/"
description: "urndis – USB Remote NDIS Ethernet device"
---

<p><code>urndis</code> – USB Remote NDIS Ethernet device</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ehci device uhci device ohci device xhci device usb device miibus device uether device urndis</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_urndis_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>urndis</code> driver provides Ethernet access over Remote NDIS (RNDIS), allowing mobile devices such as phones and tablets to provide network access. It is often referred to as USB tethering, and in most cases must be explicitly enabled on the device.</p>
<p><code>urndis</code> should work with any USB RNDIS devices, such as those commonly found on Android devices. It does not support different media types or options. For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>urndis</code> driver supports the &quot;tethering&quot; functionality of many Android devices.</p> <h2>SEE ALSO</h2>
<p>arp(4), cdce(4), cdceem(4), ipheth(4), netintro(4), usb(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>urndis</code> device driver first appeared in OpenBSD 4.7. The first FreeBSD release to include it was FreeBSD 9.3.</p> <h2>AUTHORS</h2>
<p>The <code>urndis</code> driver was written by Jonathan Armani &lt;<a href="mailto:armani@openbsd.org">armani@openbsd.org</a>&gt;, Michael Knudsen &lt;<a href="mailto:mk@openbsd.org">mk@openbsd.org</a>&gt;, and Fabien Romano &lt;<a href="mailto:fabien@openbsd.org">fabien@openbsd.org</a>&gt;. It was ported to FreeBSD by Hans Petter Selasky &lt;<a href="mailto:hps@FreeBSD.org">hps@FreeBSD.org</a>&gt;.</p>
