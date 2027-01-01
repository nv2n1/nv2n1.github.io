---
title: "if_de(4)"
name: "if_de"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_de/"
description: "de – DEC DC21x4x Ethernet device driver"
---

<p><code>de</code> – DEC DC21x4x Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device de</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_de_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>de</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>de</code> driver provides support for the Ethernet adapters based on the Digital Equipment DC21x4x based self-contained Ethernet and Fast Ethernet chips.</p>
<p>The <code>de</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation on the 10baseT port</dd> 
<dt>10base2/BNC</dt> 
<dd>Set 10Mbps operation on the BNC port</dd> 
<dt>10base5/AUI</dt> 
<dd>Set 10Mbps operation on the AUI port</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation</dd> 
<dt>100baseFX</dt> 
<dd>Set 100Mbps operation</dd> 
<dt>100baseT4</dt> 
<dd>Set 100Mbps operation (4-pair cat-3 cable)</dd>
</dl>
<p>The <code>de</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Set full duplex operation</dd>
</dl>
<p>Note that the media types available depend on the particular card in use. Some cards are explicitly programmed to a particular media type by a setup utility and are not changeable.</p>
<p>Use the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) command and in particular the <code>-m</code> flag to list the supported media types for your particular card.</p>
<p>The old “ifconfig linkN” method of configuration is not supported.</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>de</code> driver include:</p>

<ul> <li>Adaptec ANA-6944/TX</li> <li>Cogent EM100FX and EM440TX</li> <li>Corega FastEther PCI-TX</li> <li>D-Link DFE-500TX</li> <li>DEC DE435, DEC DE450, and DEC DE500</li> <li>ELECOM LD-PCI2T, LD-PCITS</li> <li>I-O DATA LA2/T-PCI</li> <li>SMC Etherpower 8432, 9332 and 9334</li> <li>ZNYX ZX3xx</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>de%d: waking device from sleep/snooze mode</dt> 
<dd>The 21041 and 21140A chips support suspending the operation of the card.</dd> 
<dt>de%d: error: desired IRQ of %d does not match device's actual IRQ of %d</dt> 
<dd>The device probe detected that the board is configured for a different interrupt than the one specified in the kernel configuration file.</dd> 
<dt>de%d: not configured; limit of %d reached or exceeded</dt> 
<dd>There is a limit of 32 <code>de</code> devices allowed in a single machine.</dd> 
<dt>de%d: not configured; 21040 pass 2.0 required (%d.%d found)</dt> 
 
<dt>de%d: not configured; 21140 pass 1.1 required (%d.%d found)</dt> 
<dd>Certain revisions of the chipset are not supported by this driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>de</code> device driver was written by Matt Thomas. This manual page was written by David E. O'Brien.</p>
