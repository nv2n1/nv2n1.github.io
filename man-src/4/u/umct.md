---
title: "umct(4)"
name: "umct"
section: "4"
letter: "u"
url: "/docs/linux/man/4-umct/"
description: "umct – Magic Control Technology USB-RS232 converter driver"
---

<p><code>umct</code> – Magic Control Technology USB-RS232 converter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device umct</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>umct_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>umct</code> driver provides support for USB to RS-232 converters based on the Magic Control Technology USB-232 design. These devices support most of the standard RS-232 features including baud rates ranging from 300 to 115200 bits per second. However, neither hardware nor software flow control seems to be supported.</p>
<p>Access to devices under this driver is via the ucom(4) framework and device nodes.</p> <h2>HARDWARE</h2>
<p>The <code>umct</code> driver supports the following adapters:</p>

<ul> <li>Belkin F5U109</li> <li>Belkin F5U409</li> <li>D-Link DU-H3SP USB BAY Hub</li> <li>Magic Control Technology USB-232</li> <li>Sitecom USB-232</li>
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
<p>The <code>umct</code> driver appeared in FreeBSD 5.2. It is loosely based on the ubsa(4) driver by Alexander Kabaev &lt;<a href="mailto:kan@FreeBSD.org">kan@FreeBSD.org</a>&gt; with documentation from Wolfgang Grandeggar &lt;<a href="mailto:wolfgang@cec.ch">wolfgang@cec.ch</a>&gt;.</p> <h2>AUTHORS</h2>
<p>The <code>umct</code> driver was written by Scott Long &lt;<a href="mailto:scottl@FreeBSD.org">scottl@FreeBSD.org</a>&gt;.</p>
