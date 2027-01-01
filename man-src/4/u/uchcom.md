---
title: "uchcom(4)"
name: "uchcom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uchcom/"
description: "uchcom – WinChipHead CH341/CH340 serial adapter driver"
---

<p><code>uchcom</code> – WinChipHead CH341/CH340 serial adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uchcom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uchcom_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uchcom</code> driver provides support for the WinChipHead CH341/CH340 USB-to-RS-232 Bridge chip.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>HARDWARE</h2>
<p>The <code>uchcom</code> driver supports the following adapters:</p>

<ul> <li>HL USB-RS232</li>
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
<p>The <code>uchcom</code> driver first appeared in NetBSD. The first FreeBSD release to include it was FreeBSD 8.0.</p> <h2>BUGS</h2>
<p>Actually, this chip seems unable to drive other than 8 data bits and 1 stop bit line.</p>
