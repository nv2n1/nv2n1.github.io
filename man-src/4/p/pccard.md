---
title: "pccard(4)"
name: "pccard"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pccard/"
description: "pccard – PC Card bus driver"
---

<p><code>pccard</code> – PC Card bus driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pccard</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0.</p> <h2>DESCRIPTION</h2>
<p>The <code>pccard</code> driver implements the PC Card bus. The <code>pccard</code> driver supports all PC Card bridges in the system.</p> <h2>TUNABLES</h2>
<p>The driver supports the following tunable parameters, which may be added to /boot/loader.conf or set via the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) command:</p>
<dl> 
<dt><code>hw.pccard.debug</code></dt> 
<dd>Non-zero values cause more verbose information to be printed when a 16-bit PC Card is inserted or removed.</dd> 
<dt><code>hw.pccard.cis_debug</code></dt> 
<dd>Non-zero value causes the CIS parsing of the 16-bit PC Card to be much more verbose and include a complete CIS dump.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/pccard0.cis</dt> 
<dd>This exclusive-use device will report all the CIS chains present in a PC Card, if a 16-bit PC Card is inserted in the slot. Only one user at a time may access the CIS. The CIS is presented as the relevant byte stream from the PC Card. For CIS tuples in Attribute Memory (the default), only the even locations are presented (the ODD locations are undefined per the standard). For CIS tuples in Common Memory, every byte is presented to the user. Decoding of the CIS tuples is done via a userland program. All tuples are presented to the user.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cardbus(4), pccbb(4)</p>
<p><cite>PC Card Standard, Release 8.</cite></p>
