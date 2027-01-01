---
title: "ubsa(4)"
name: "ubsa"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ubsa/"
description: "ubsa – USB support for Belkin serial adapters"
---

<p><code>ubsa</code> – USB support for Belkin serial adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device ubsa</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ubsa_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ubsa</code> driver provides support for the USB-to-RS232 Bridge chip used by a variety of serial adapters from Belkin and other vendors.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>HARDWARE</h2>
<p>The <code>ubsa</code> driver supports the following adapters:</p>

<ul> <li>AnyData ADU-500A EV-DO modem</li> <li>AnyData ADU-E100A (no EV-DO mode support)</li> <li>Belkin F5U103</li> <li>Belkin F5U120</li> <li>e-Tek Labs Kwik232</li> <li>GoHubs GoCOM232</li> <li>Peracom single port serial adapter</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyU*</dt> 
<dd>for callin ports</dd> 
<dt>/dev/ttyU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyU*.lock</dt> 
<dd>corresponding callin initial-state and lock-state devices  </dd> 
<dt>/dev/cuaU*</dt> 
<dd>for callout ports</dd> 
<dt>/dev/cuaU*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/cuaU*.lock</dt> 
<dd>corresponding callout initial-state and lock-state devices</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), ucom(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>ubsa</code> driver appeared in FreeBSD 5.0. The uplcom(4) manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002 and modified for the <code>ubsa</code> driver by Alexander Kabaev &lt;<a href="mailto:kan@FreeBSD.org">kan@FreeBSD.org</a>&gt; in October 2002.</p> <h2>AUTHORS</h2>
<p>The <code>ubsa</code> driver was written by Alexander Kabaev &lt;<a href="mailto:kan@FreeBSD.org">kan@FreeBSD.org</a>&gt;.</p>
