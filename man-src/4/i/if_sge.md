---
title: "if_sge(4)"
name: "if_sge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_sge/"
description: "sge – Silicon Integrated Systems SiS190/191 Fast/Gigabit Ethernet driver"
---

<p><code>sge</code> – Silicon Integrated Systems SiS190/191 Fast/Gigabit Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device sge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_sge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sge</code> device driver provides support for SiS190 Fast Ethernet controllers and SiS191 Fast/Gigabit Ethernet controllers.</p>
<p>All LOMs supported by the <code>sge</code> driver have TCP/UDP/IP checksum offload for transmit and receive, TCP segmentation offload (TSO), hardware VLAN tag stripping/insertion features. Due to lack of documentation Wake On Lan (WOL), Jumbo frame and an interrupt moderation mechanism are not supported yet.</p>
<p>The <code>sge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair.</dd>
</dl>
<p>The <code>sge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>sge</code> device driver provides support for the following Ethernet controllers:</p>

<ul> <li>SiS190 Fast Ethernet controller</li> <li>SiS191 Fast/Gigabit Ethernet controller</li>
</ul> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), rgephy(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>sge</code> driver was written by Alexander Pohoyda &lt;<a href="mailto:alexander.pohoyda@gmx.net">alexander.pohoyda@gmx.net</a>&gt;. And enhanced by Nikolay Denev &lt;<a href="mailto:ndenev@gmail.com">ndenev@gmail.com</a>&gt;. It first appeared in FreeBSD 8.1.</p>
