---
title: "cx(4)"
name: "cx"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cx/"
description: "cx – driver for synchronous/asynchronous Cronyx Sigma WAN adapters"
---

<p><code>cx</code> – driver for synchronous/asynchronous Cronyx Sigma WAN adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device cx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cx_load="YES"</code></pre><p>Additional options: device sppp options NETGRAPH options NETGRAPH_CRONYX</p><p>In /boot/device.hints: hint.cx.0.at="isa" hint.cx.0.port="0x240" hint.cx.0.irq="15" hint.cx.0.drq="7"</p><h2>DEPRECATION NOTICE</h2>
<p>The <code>cx</code> driver is not present in FreeBSD 13.0 and later.</p> <h2>DESCRIPTION</h2>
<p>The <code>cx</code> driver needs either sppp(4) or netgraph(4). Which one to use is determined by the <code>NETGRAPH_CRONYX</code> option. If this option is present in your kernel configuration file, the <code>cx</code> driver will be compiled with netgraph(4) support. Otherwise, it will be compiled with sppp(4) support.</p>
<p>The base I/O port address specified in /boot/device.hints must match the port address set by the jumpers on the board. The DMA I/O channel and interrupt request numbers are configured by software at adapter initialization. Legal values are:</p>

<dl> 
<dt>Port:</dt> 
<dd>0x240, 0x260, 0x280, 0x300, 0x320, 0x380</dd> 
<dt>IRQ:</dt> 
<dd>3, 5, 7, 10, 11, 12, 15</dd> 
<dt>DMA:</dt> 
<dd>5, 6, 7</dd>
</dl>
<p>The <code>cx</code> driver supports autodetection. As for all non-PNP hardware, using autodetection could lead to some potential problems with other devices during the hardware detection process. It is always better to specify hardware resources manually.</p>
<p>Refer to sconfig(8) for information about the <code>cx</code> adapter configuration.</p> <h2>HARDWARE</h2>
<p>The <code>cx</code> driver supports the following cards:</p>

<ul> <li>Cronyx Sigma-22, Sigma-24</li> <li>Cronyx Sigma-100</li> <li>Cronyx Sigma-400, Sigma-401, Sigma-404, Sigma-410, Sigma-440</li> <li>Cronyx Sigma-500</li> <li>Cronyx Sigma-703</li> <li>Cronyx Sigma-800, Sigma-801, Sigma-810, Sigma-840</li>
</ul> <h2>SEE ALSO</h2>
<p>cp(4), ctau(4), sppp(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), sconfig(8), spppcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>cx</code> driver was updated in FreeBSD 5.2 and FreeBSD 4.10. In most of the previous versions of FreeBSD the <code>cx</code> driver is out of date. The <code>cx</code> driver for previous versions of FreeBSD is available from http://www.cronyx.ru/.</p>
