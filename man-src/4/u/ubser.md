---
title: "ubser(4)"
name: "ubser"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ubser/"
description: "ubser – USB support for BWCT console serial adapters"
---

<p><code>ubser</code> – USB support for BWCT console serial adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device usb device ucom device ubser</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ubser_load="YES"</code></pre><h2>HARDWARE</h2>
<p>The <code>ubser</code> driver provides support for the BWCT console management serial adapters.</p> <h2>FILES</h2>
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
<p>The <code>ubser</code> driver appeared in FreeBSD 5.2.</p>
