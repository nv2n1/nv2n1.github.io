---
title: "ce(4)"
name: "ce"
section: "4"
letter: "c"
url: "/docs/linux/man/4-ce/"
description: "ce – driver for synchronous Cronyx Tau-PCI/32 WAN adapters"
---

<p><code>ce</code> – driver for synchronous Cronyx Tau-PCI/32 WAN adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device ce</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ce_load="YES"</code></pre><p>Additional options: device sppp options NETGRAPH options NETGRAPH_CRONYX</p><h2>DESCRIPTION</h2>
<p>The <code>ce</code> driver needs either sppp(4) or netgraph(4). Which one to use is determined by the <code>NETGRAPH_CRONYX</code> option. If this option is present in your kernel configuration file, the <code>ce</code> driver will be compiled with netgraph(4) support. Otherwise, it will be compiled with sppp(4) support.</p>
<p>Refer to sconfig(8) for information about the <code>ce</code> adapter configuration.</p> <h2>HARDWARE</h2>
<p>The <code>ce</code> driver supports the following models of Tau-PCI/32 WAN adapters:</p>

<dl> 
<dt>Cronyx Tau-PCI/32</dt> 
<dd>two fractional/unframed E1 interfaces, with 32 HDLC channels shared between them with total adapter throughput 2048 kbps.</dd> 
<dt>Cronyx Tau-PCI/32-Lite</dt> 
<dd>single fractional/unframed E1 interface, with 32 HDLC channels.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cp(4), ctau(4), cx(4), sppp(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), sconfig(8), spppcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>ce</code> driver was added in FreeBSD 6.2, FreeBSD 5.5 and FreeBSD 4.11. The <code>ce</code> driver for previous versions of FreeBSD is available from http://www.cronyx.ru/.</p>
