---
title: "uipaq(4)"
name: "uipaq"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uipaq/"
description: "uipaq – USB support for iPAQ units"
---

<p><code>uipaq</code> – USB support for iPAQ units</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uipaq</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uipaq_load="YES"</code></pre><h2>HARDWARE</h2>
<p>The <code>uipaq</code> driver supports the following adapters:</p>
 <dl> 
<dt>ASUS P535 PDA</dt> <dd style="width: auto;"> </dd> 
<dt>Casio BE300 PDA</dt> <dd style="width: auto;"> </dd> 
<dt>Compaq IPaq PocketPC</dt> <dd style="width: auto;"> </dd> 
<dt>HP Jornada 568</dt> <dd style="width: auto;"> </dd> 
<dt>HP iPAQ 22xx/Jornada 548</dt> <dd style="width: auto;"> </dd> 
<dt>HTC PPC6700 Modem</dt> <dd style="width: auto;"> </dd> 
<dt>HTC Smart Phone</dt> <dd style="width: auto;"> </dd> 
<dt>HTC Winmobile</dt> <dd style="width: auto;"> </dd> 
<dt>Sharp W-ZERO3 ES Spart Phone</dt> <dd style="width: auto;"> </dd> 
<dt>Most Windows CE based phones</dt> <dd style="width: auto;"> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <code>uipaq</code> driver provides support for the USB serial emulation provided by the iPAQ devices.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>FILES</h2>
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
<p>The FreeBSD support was imported from NetBSD for FreeBSD 7.0. NetBSD added support in NetBSD 4.0 and it was imported from OpenBSD 3.8.</p>
