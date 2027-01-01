---
title: "ucycom(4)"
name: "ucycom"
section: "4"
letter: "u"
url: "/docs/linux/man/4-ucycom/"
description: "ucycom – device driver for Cypress CY7C63743 and CY7C64013 USB to RS232 bridges"
---

<p><code>ucycom</code> – device driver for Cypress CY7C63743 and CY7C64013 USB to RS232 bridges</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device usb device ucom device ucycom</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ucycom_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ucycom</code> driver provides support for the Cypress CY7C63743 and CY7C64013 bridge chips. These chips were designed to provide a low-cost transition path to USB for existing RS232 devices, and have fairly limited capabilities.</p>
<p>The <code>ucycom</code> driver behaves like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>HARDWARE</h2>
<p>The <code>ucycom</code> driver currently supports the following devices which incorporate Cypress USB to RS232 bridge chips:</p>

<ul> <li>DeLorme Earthmate USB GPS receiver</li>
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
<p>The <code>ucycom</code> driver first appeared in FreeBSD 5.3.</p> <h2>AUTHORS</h2>
<p>The <code>ucycom</code> driver and this manual page were written by Dag-Erling Smørgrav &lt;<a href="mailto:des@FreeBSD.org">des@FreeBSD.org</a>&gt;.</p>
