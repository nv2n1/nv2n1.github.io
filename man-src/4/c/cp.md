---
title: "cp(4)"
name: "cp"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cp/"
description: "cp – driver for synchronous Cronyx Tau-PCI WAN adapters"
---

<p><code>cp</code> – driver for synchronous Cronyx Tau-PCI WAN adapters</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device cp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cp_load="YES"</code></pre><p>Additional options: device sppp options NETGRAPH options NETGRAPH_CRONYX</p><h2>DESCRIPTION</h2>
<p>The <code>cp</code> driver needs either sppp(4) or netgraph(4). Which one to use is determined by the <code>NETGRAPH_CRONYX</code> option. If this option is present in your kernel configuration file, the <code>cp</code> driver will be compiled with netgraph(4) support. Otherwise, it will be compiled with sppp(4) support.</p>
<p>Refer to sconfig(8) for information about the <code>cp</code> adapter configuration.</p> <h2>HARDWARE</h2>
<p>The <code>cp</code> driver supports the following models of Tau-PCI WAN adapters:</p>

<dl> 
<dt>Cronyx Tau-PCI</dt> 
<dd>V.35 and RS-232 interfaces</dd> 
<dt>Cronyx Tau-PCI/R</dt> 
<dd>RS-530(RS-449) and X.21 interfaces</dd> 
<dt>Cronyx Tau-PCI-L</dt> 
<dd>one V.35 and RS-232 interface, low profile</dd> 
<dt>Cronyx Tau-PCI-L/R</dt> 
<dd>one RS-530(RS-449) and X.21 interface, low profile</dd> 
<dt>Cronyx Tau-PCI-E1</dt> 
<dd>fractional E1 interfaces</dd> 
<dt>Cronyx Tau-PCI-G703</dt> 
<dd>unframed E1 interfaces</dd> 
<dt>Cronyx Tau-PCI-2E1</dt> 
<dd>fractional E1 and unframed E1 interfaces</dd> 
<dt>Cronyx Tau-PCI-4E1</dt> 
<dd>fractional E1 and unframed E1 interfaces</dd> 
<dt>Cronyx Tau-PCI-E3</dt> 
<dd>E3 interface</dd> 
<dt>Cronyx Tau-PCI-T3</dt> 
<dd>T3 interface</dd> 
<dt>Cronyx Tau-PCI-STS1</dt> 
<dd>STS-1 interface</dd>
</dl> <h2>SEE ALSO</h2>
<p>ctau(4), cx(4), sppp(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), sconfig(8), spppcontrol(8)</p> <h2>HISTORY</h2>
<p>The <code>cp</code> driver was added in FreeBSD 5.3 and FreeBSD 4.11. The <code>cp</code> driver for previous versions of FreeBSD is available from http://www.cronyx.ru/.</p>
