---
title: "uvisor(4)"
name: "uvisor"
section: "4"
letter: "u"
url: "/docs/linux/man/4-uvisor/"
description: "uvisor – USB support for the PalmOS based PDAs"
---

<p><code>uvisor</code> – USB support for the PalmOS based PDAs</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device uvisor</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>uvisor_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>uvisor</code> driver provides support for USB based PalmOS PDAs, like Handspring Visor, Palm Mxxx series, and Sony Clie.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4). The device has several ports for different purposes, each of them gets its own ucom(4) device. The attach message describes the purpose of each port.</p>
<p>The usual Pilot tools can be used to access the attached device on the HotSync port.</p> <h2>HARDWARE</h2>
<p>The <code>uvisor</code> driver supports the following devices:</p>

<ul> <li>Aceeca Mez1000 RDA</li> <li>Handspring Treo</li> <li>Handspring Treo 600</li> <li>Handspring Visor</li> <li>Palm I705</li> <li>Palm M125</li> <li>Palm M130</li> <li>Palm M500</li> <li>Palm M505</li> <li>Palm M515</li> <li>Palm Tungsten T</li> <li>Palm Tungsten Z</li> <li>Palm Zire</li> <li>Palm Zire 31</li> <li>Sony Clie 4.0</li> <li>Sony Clie 4.1</li> <li>Sony Clie 5.0</li> <li>Sony Clie PEG-S500C</li> <li>Sony Clie NX60</li> <li>Sony Clie S360</li> <li>Sony Clie TJ37</li>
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
<p>The <code>uvisor</code> driver was adopted from NetBSD 1.5 in August 2002. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; at that time.</p> <h2>BUGS</h2>
<p>The code to provide multiple ucom(4) instances has not yet been ported from NetBSD. It is unclear whether this driver works in its current state.</p>
