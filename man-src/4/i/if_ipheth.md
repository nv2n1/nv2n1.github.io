---
title: "if_ipheth(4)"
name: "if_ipheth"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ipheth/"
description: "ipheth – USB Apple iPhone/iPad tethered Ethernet driver"
---

<p><code>ipheth</code> – USB Apple iPhone/iPad tethered Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ipheth_load="YES"</code></pre><p>Alternatively, to compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device uhci device ohci device usb device miibus device uether device ipheth</p><h2>DESCRIPTION</h2>
<p>The <code>ipheth</code> driver provides support for network access through Apple iPhone and iPad devices, often referred to as USB tethering.</p>
<p><code>ipheth</code> should work with any Apple iPhone or iPad device. In most cases this must be explicitly enabled on the device first.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). The device does not support different media types or options.</p> <h2>HARDWARE</h2>
<p>The following devices are supported by the <code>ipheth</code> driver:</p>

<ul> <li>Apple iPhone tethering (all models)</li> <li>Apple iPad tethering (all models)</li>
</ul> <h2>SEE ALSO</h2>
<p>arp(4), cdce(4), cdceem(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), netintro(4), urndis(4), usb(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), usbconfig(8)</p> <h2>HISTORY</h2>
<p>The <code>ipheth</code> device driver first appeared in FreeBSD 8.2.</p> <h2>AUTHORS</h2>
<p>The <code>ipheth</code> driver was written by Hans Petter Selasky &lt;<a href="mailto:hselasky@FreeBSD.org">hselasky@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Some devices may need to be manually configured to use an alternative configuration with the usbconfig(8) utility. A command similar to</p>
<p><code>usbconfig -u 1 -a 2 set_config 3</code></p><p>may be required if the device is not recognised automatically by <code>ipheth</code> after it is connected.</p>
