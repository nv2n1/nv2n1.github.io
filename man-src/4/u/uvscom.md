---
title: "uvscom(4)"
name: "uvscom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uvscom/"
description: "uvscom – USB support for SUNTAC Slipper U VS-10U serial adapters driver"
---

<p><code>uvscom</code> – USB support for SUNTAC Slipper U VS-10U serial adapters driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uvscom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uvscom_load="YES"</code></pre><h2>HARDWARE</h2>
<p>The <code>uvscom</code> driver supports the following adapters:</p>

<ul> <li>DDI Pocket Air H&quot; C@rd</li> <li>DDI Pocket Air H&quot; C@rd 64</li> <li>NTT P-in</li> <li>NTT P-in m@ster</li>
</ul> <h2>DESCRIPTION</h2>
<p>The <code>uvscom</code> driver provides support for the SUNTAC Slipper U VS-10U chip. Slipper U is a PC Card to USB converter for data communication card adapters.</p>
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
<p>The <code>uvscom</code> driver first appeared in FreeBSD and later in NetBSD 1.6. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002.</p>
