---
title: "umoscom(4)"
name: "umoscom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-umoscom/"
description: "umoscom – USB support for serial adapters based on chips made by MOSCHIP"
---

<p><code>umoscom</code> – USB support for serial adapters based on chips made by MOSCHIP</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device umoscom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>umoscom_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>umoscom</code> driver provides support for various serial adapters based on chips from MOSCHIP.</p>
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
<p>The <code>umoscom</code> driver appeared in OpenBSD and was ported to FreeBSD.</p>
