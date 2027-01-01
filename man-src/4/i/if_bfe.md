---
title: "if_bfe(4)"
name: "if_bfe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bfe/"
description: "bfe – Broadcom BCM4401 Ethernet Device Driver"
---

<p><code>bfe</code> – Broadcom BCM4401 Ethernet Device Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device bfe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bfe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bfe</code> driver provides support for Broadcom BCM4401 based Fast Ethernet adapters.</p>
<p>The <code>bfe</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options.</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd>
</dl>
<p>The <code>bfe</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Set full duplex operation.</dd>
</dl>
<p>For further information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>bfe%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>bfe%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>bfe%d: failed to allocate DMA resources</dt> 
<dd>There are not enough mbufs available for allocation.</dd> 
<dt>bfe%d: watchdog timeout -- resetting</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bfe</code> device driver first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>The <code>bfe</code> device driver was written by Stuart Walsh and Duncan Barclay. This manual page was written by Stuart Walsh.</p>
