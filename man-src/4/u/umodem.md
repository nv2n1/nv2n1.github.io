---
title: "umodem(4)"
name: "umodem"
section: "4"
letter: "u"
url: "/docs/linux/man/4-umodem/"
description: "umodem – USB Communication Device Class serial (CDC ACM) driver"
---

<p><code>umodem</code> – USB Communication Device Class serial (CDC ACM) driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device usb device ucom device umodem</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>umodem_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>umodem</code> driver provides support for USB modems and serial devices that implement the Communication Device Class Abstract Control Model (CDC ACM). It also provides device-side CDC ACM support. Supported modems are basically standard serial line modems, but they are accessed via USB instead. They support a regular AT command set. The commands can either be multiplexed with the data stream or handled through separate pipes. In the latter case the AT commands have to be given on a device separate from the data device.</p>
<p>The device is accessed through the ucom(4) driver which makes it behave like a <a href="/docs/linux/man/4-tty/">tty</a>(4).</p> <h2>HARDWARE</h2>
<p>Devices supported by the <code>umodem</code> driver include:</p>

<ul> <li>3Com 5605</li> <li>Curitel PC5740 Wireless Modem</li> <li>Kyocera AH-K3001V Mobile Phone(WILLCOM)</li> <li>Kyocera WX320K Mobile Phone(WILLCOM)</li> <li>Metricom Ricochet GS USB wireless modem</li> <li>Sierra MC5720 Wireless Modem</li> <li>Yamaha Broadband Wireless Router RTW65b</li> <li>ELSA MicroLink 56k USB modem</li> <li>Sony Ericsson W810i phone</li> <li>Sonim XP5300 Force</li>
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
<p>The <code>umodem</code> driver appeared in NetBSD 1.5. This manual page was adopted from NetBSD by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt; in April 2002.</p> <h2>BUGS</h2>
<p>Only modems with multiplexed commands and data are supported at the moment.</p>
