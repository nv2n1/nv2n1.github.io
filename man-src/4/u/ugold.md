---
title: "ugold(4)"
name: "ugold"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ugold/"
description: "ugold – TEMPer gold HID thermometer"
---

<p><code>ugold</code> – TEMPer gold HID thermometer</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines into your kernel configuration file:</p><p>device usb device ugold</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ugold_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ugold</code> driver provides support for pcsensors TEMPer gold devices.</p>
<p>The driver possesses a collection of sensor values which are made available through the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) interface.</p> <h2>HARDWARE</h2>
<p>The following devices are supported by the <code>ugold</code> driver:</p>

<ul> <li>RDing TEMPer1V1.2</li>
</ul> <h2>SEE ALSO</h2>
<p>usb(4), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p>
