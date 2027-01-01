---
title: "ctau(4)"
name: "ctau"
section: "4"
letter: "c"
url: "/docs/linux/man/4-ctau/"
description: "ctau – driver for synchronous Cronyx Tau WAN adapters"
---

<p><code>ctau</code> – driver for synchronous Cronyx Tau WAN adapters</p> <h2>SYNOPSIS</h2>
<p>device ctau</p><p>Additional options: device sppp options NETGRAPH options NETGRAPH_CRONYX</p><p>In /boot/device.hints: hint.ctau.0.at="isa" hint.ctau.0.port="0x240" hint.ctau.0.irq="15" hint.ctau.0.drq="7"</p><h2>DEPRECATION NOTICE</h2>
<p>The <code>ctau</code> driver is not present in FreeBSD 13.0 and later.</p> <h2>DESCRIPTION</h2>
<p>The <code>ctau</code> driver needs either sppp(4) or netgraph(4). Which one to use is determined by the <code>NETGRAPH_CRONYX</code> option. If this option is present in your kernel configuration file, the <code>ctau</code> driver will be compiled with netgraph(4) support. Otherwise, it will be compiled with sppp(4) support.</p>
<p>The base I/O port address specified in /boot/device.hints must match the port address set by the jumpers on the board. The DMA I/O channel and interrupt request numbers are configured by software at adapter initialization. Legal values are:</p>

<dl> 
<dt>Port:</dt> 
<dd>0x200, 0x220, 0x240, 0x260, 0x280, 0x2a0, 0x2c0, 0x2e0, 0x300, 0x320, 0x340, 0x360, 0x380, 0x3a0, 0x3c0, 0x3e0</dd> 
<dt>IRQ:</dt> 
<dd>3, 5, 7, 10, 11, 12, 15</dd> 
<dt>DMA:</dt> 
<dd>5, 6, 7</dd>
</dl>
<p>The <code>ctau</code> driver supports autodetection. As for all non-PNP hardware, using autodetection could lead to some potential problems with other devices during the hardware detection process. It is always better to specify hardware resources manually.</p>
<p>Refer to sconfig(8) for information about the <code>ctau</code> adapter configuration.</p> <h2>HARDWARE</h2>
<p>The <code>ctau</code> driver supports the following cards:</p>

<ul> <li>Cronyx Tau (RS-232/V.35)</li> <li>Cronyx Tau/R (RS-530/RS-449)</li> <li>Cronyx Tau/E1 (fractional E1)</li> <li>Cronyx Tau/G703 (unframed E1)</li>
</ul> <h2>SEE ALSO</h2>
<p>cp(4), cx(4), sppp(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), sconfig(8), spppcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>ctau</code> driver was added in FreeBSD 5.3 and FreeBSD 4.10. The <code>ctau</code> driver for previous versions of FreeBSD is available from http://www.cronyx.ru/.</p>
