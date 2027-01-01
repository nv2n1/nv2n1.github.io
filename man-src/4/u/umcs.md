---
title: "umcs(4)"
name: "umcs"
section: "4"
letter: "u"
url: "/docs/linux/man/4-umcs/"
description: "umcs – USB support for serial adapters based on the MCS7820 and MCS7840 chips"
---

<p><code>umcs</code> – USB support for serial adapters based on the MCS7820 and MCS7840 chips</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device umcs</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>umcs_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>umcs</code> driver provides support for various multiport serial adapters based on the MosCom MCS7820 and MCS7840 chips. They are 2- or 4-port adapters with full-featured 16550-compatible UARTs and very flexible baud generators. Also, these chips support RS422/RS485 and IrDA operations.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p>
<p>Different ports on device are presented as sub-units, like /dev/ttyU0.1 and /dev/ttyU0.2.</p> <h2>HARDWARE</h2>
<p>The <code>umcs</code> driver was tested on the following adapters:</p>

<ul> <li>ST Lab U-360 two-port serial USB adapter</li> <li>ST Lab U-400 four-port serial USB adapter</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/ttyU*.*</dt> 
<dd>for callin ports</dd> 
<dt>/dev/ttyU*.*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/ttyU*.*.lock</dt> 
<dd>corresponding callin initial-state and lock-state devices  </dd> 
<dt>/dev/cuaU*.*</dt> 
<dd>for callout ports</dd> 
<dt>/dev/cuaU*.*.init</dt> <dd style="width: auto;"> </dd> 
<dt>/dev/cuaU*.*.lock</dt> 
<dd>corresponding callout initial-state and lock-state devices</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/4-tty/">tty</a>(4), ucom(4), usb(4)</p> <h2>HISTORY</h2>
<p>The <code>umcs</code> driver appeared in ports since December of 2010.</p> <h2>AUTHORS</h2>
<p>The <code>umcs</code> driver was written by Lev Serebryakov &lt;<a href="mailto:lev@FreeBSD.org">lev@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>This driver doesn't support access to any fine tunes of chip, like RS522/RS485 mode, non-standard baudrates, etc.</p>
