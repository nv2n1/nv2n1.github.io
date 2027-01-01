---
title: "if_txp(4)"
name: "if_txp"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_txp/"
description: "txp – 3Com 3XP Typhoon/Sidewinder (3CR990) Ethernet interface"
---

<p><code>txp</code> – 3Com 3XP Typhoon/Sidewinder (3CR990) Ethernet interface</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device txp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_txp_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>txp</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>txp</code> interface provides access to the 10Mb/s and 100Mb/s Ethernet networks via the 3Com Typhoon/Sidewinder chipset.</p>
<p>Basic Ethernet functions are provided as well as support for vlan(4) tag removal and insertion assistance, receive ip(4), tcp(4), and udp(4) checksum offloading, and transmit ip(4) checksum offloading. There is currently no support for transmit tcp(4) or udp(4) checksum offloading, tcp(4) segmentation, nor ipsec(4) acceleration.</p>
<p>When a <code>txp</code> interface is brought up, by default, it will attempt to auto-negotiate the link speed and duplex mode. The speeds, in order of attempt, are: 100Mb/s Full Duplex, 100Mb/s Half Duplex, 10 Mb/s Full Duplex, and 10 Mb/s Half Duplex.</p>
<p>The <code>txp</code> supports several media types, which are selected via the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) command. The supported media types are:</p>
<dl> 
<dt><code>media autoselect</code></dt> 
<dd>Attempt to autoselect the media type (default)</dd> 
<dt><code>media 100baseTX mediaopt full-duplex</code></dt> 
<dd>Use 100baseTX, full duplex</dd> 
<dt><code>media 100baseTX</code> [<code>mediaopt half-duplex</code>]</dt> 
<dd>Use 100baseTX, half duplex</dd> 
<dt><code>media 10baseT mediaopt full-duplex</code></dt> 
<dd>Use 10baseT, full duplex</dd> 
<dt><code>media 10baseT</code> [<code>mediaopt half-duplex</code>]</dt> 
<dd>Use 10baseT, half duplex</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>txp</code> driver supports the following cards:</p>

<ul> <li>3Com 3CR990-TX-95</li> <li>3Com 3CR990-TX-97</li> <li>3Com 3cR990B-TXM</li> <li>3Com 3CR990SVR95</li> <li>3Com 3CR990SVR97</li> <li>3Com 3cR990B-SRV</li>
</ul> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), inet(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ip(4), miibus(4), tcp(4), udp(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>txp</code> driver first appeared in OpenBSD 2.9.</p>
