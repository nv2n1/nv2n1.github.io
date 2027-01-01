---
title: "if_sbni(4)"
name: "if_sbni"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_sbni/"
description: "sbni – Granch SBNI12 leased line modem driver"
---

<p><code>sbni</code> – Granch SBNI12 leased line modem driver</p> <h2>SYNOPSIS</h2>
<pre><code>device sbni</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sbni</code> driver provides support for leased line modems of following models:</p>

<ul> <li>SBNI12-02, SBNI12D-02</li> <li>SBNI12-04, SBNI12D-04</li> <li>SBNI12-05, SBNI12D-05, ISA and PCI</li> <li>SBNI12-10, SBNI12D-10, ISA and PCI</li>
</ul>
<p>and a kit for data link over a voice band:</p>
<ul> <li>SBNI12-11, SBNI12D-11, ISA and PCI.</li>
</ul>
<p>In addition to the standard port and IRQ specifications, the <code>sbni</code> driver also supports a number of <var>flags</var> which can set baud rate, receive level, and low three bytes of Ethernet MAC-address (high three are always <code>00:ff:01</code>), because Granch modems are presented to the system as Ethernet-like network cards.</p>
<p>The high byte of the <var>flags</var> is a bit field, it is used to specify SBNI adapter receive level/baud rate:</p> <dl> 
<dt>Bits 0-3:</dt> 
<dd>receive level (0x00..0x0f)</dd> 
<dt>Bits 4-5:</dt> 
<dd>baud rate number:  <dl> 
<dt>00 -</dt> 
<dd>0 baud rate (2Mb in fast mode/500kb in slow)</dd> 
<dt>01 -</dt> 
<dd>1 baud rate (1Mb/250kb)</dd> 
<dt>10 -</dt> 
<dd>2 baud rate (500kb/125kb)</dd> 
<dt>11 -</dt> 
<dd>3 baud rate (250kb/62.5kb)</dd> </dl> </dd> 
<dt>Bit 6:</dt> 
<dd>use fixed receive level <p>if bit 6 is set then receive level will be set according to bits 0-3 value, otherwise receive level will be autodetected</p> </dd> 
<dt>Bit 7:</dt> 
<dd>use fixed baud rate <p>if bit 7 is set then baud rate will be set according to bits 4-5 value, otherwise baud rate is set to 2Mb</p> </dd>
</dl> <h2>FILES</h2>
<p>The sources for the driver reside in:</p>

<dl> 
<dt>/sys/dev/sbni/if_sbni.c</dt> <dd style="width: auto;"> </dd> 
<dt>/sys/dev/sbni/if_sbnireg.h</dt> <dd style="width: auto;"> </dd> 
<dt>/sys/dev/sbni/if_sbnivar.h</dt> <dd style="width: auto;"> </dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>sbni</code> device driver first appeared in FreeBSD 4.6.</p> <h2>AUTHORS</h2>
<p>The <code>sbni</code> device driver for FreeBSD 4.x was written by Denis I. Timofeev, partially based on David Greenman's ed(4) driver. Earlier versions (available on ftp.granch.com) were written by Alexey V. Zverev.</p>
<p>SBNI12 hardware was designed by Alexey V. Chirkov.</p>
