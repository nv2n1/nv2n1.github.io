---
title: "uark(4)"
name: "uark"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uark/"
description: "uark – Arkmicro Technologies ARK3116 based USB serial adapter"
---

<p><code>uark</code> – Arkmicro Technologies ARK3116 based USB serial adapter</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uark</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uark_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uark</code> driver supports Arkmicro Technologies ARK3116 based serial adapters.</p> <h2>HARDWARE</h2>
<p>The <code>uark</code> driver supports the following adapters:</p>

<ul> <li>HL USB-RS232</li> <li>HugePine USB-UART</li> <li>KQ-U8A Data Cable</li> <li>Skymaster USB to RS232</li>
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
<p>The <code>uark</code> device driver first appeared in OpenBSD 4.0. The first FreeBSD release to include it was FreeBSD 7.0.</p> <h2>AUTHORS</h2>
<p>The <code>uark</code> driver was written by Jonathan Gray &lt;<a href="mailto:jsg@openbsd.org">jsg@openbsd.org</a>&gt;.</p> <h2>CAVEATS</h2>
<p>Setting hardware flow control is not currently supported. It is not yet known how to ask the hardware to send a break.</p>
<p>Arkmicro Technologies do not reply to requests of documentation for their products.</p>
