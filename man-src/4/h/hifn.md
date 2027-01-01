---
title: "hifn(4)"
name: "hifn"
section: "4"
letter: "h"
url: "/docs/linux/man/4-hifn/"
description: "hifn – Hifn 7751/7951/7811/7955/7956 crypto accelerator"
---

<p><code>hifn</code> – Hifn 7751/7951/7811/7955/7956 crypto accelerator</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device cryptodev device hifn</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hifn_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>hifn</code> driver supports various cards containing the Hifn 7751, 7951, 7811, 7955, and 7956 chipsets.</p>
<p>The <code>hifn</code> driver registers itself to accelerate DES, Triple-DES, AES (7955 and 7956 only), ARC4, MD5, MD5-HMAC, SHA1, and SHA1-HMAC operations for ipsec(4) and crypto(4).</p>
<p>The Hifn 7951, 7811, 7955, and 7956 will also supply data to the kernel <a href="/docs/linux/man/4-random/">random</a>(4) subsystem.</p> <h2>HARDWARE</h2>
<p>The <code>hifn</code> driver supports various cards containing the Hifn 7751, 7951, 7811, 7955, and 7956 chipsets, such as:</p> <dl> 
<dt>Invertex AEON</dt> 
<dd>No longer being made. Came as 128KB SRAM model, or 2MB DRAM model.</dd> 
<dt>Hifn 7751</dt> 
<dd>Reference board with 512KB SRAM.</dd> 
<dt>PowerCrypt</dt> 
<dd>Comes with 512KB SRAM.</dd> 
<dt>XL-Crypt</dt> 
<dd>Only board based on 7811 (which is faster than 7751 and has a random number generator).</dd> 
<dt>NetSec 7751</dt> 
<dd>Supports the most IPsec sessions, with 1MB SRAM.</dd> 
<dt>Soekris Engineering vpn1201 and vpn1211</dt> 
<dd>See http://www.soekris.com/. Contains a 7951 and supports symmetric and random number operations.</dd> 
<dt>Soekris Engineering vpn1401 and vpn1411</dt> 
<dd>See http://www.soekris.com/. Contains a 7955 and supports symmetric and random number operations.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), crypto(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipsec(4), <a href="/docs/linux/man/4-random/">random</a>(4), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>hifn</code> device driver appeared in OpenBSD 2.7. The <code>hifn</code> device driver was imported to FreeBSD 5.0.</p> <h2>CAVEATS</h2>
<p>The Hifn 9751 shares the same PCI ID. This chip is basically a 7751, but with the cryptographic functions missing. Instead, the 9751 is only capable of doing compression. Since we do not currently attempt to use any of these chips to do compression, the 9751-based cards are not useful.</p>
<p>Support for the 7955 and 7956 is incomplete; the asymmetric crypto facilities are to be added and the performance is suboptimal.</p> <h2>BUGS</h2>
<p>The 7751 chip starts out at initialization by only supporting compression. A proprietary algorithm, which has been reverse engineered, is required to unlock the cryptographic functionality of the chip. It is possible for vendors to make boards which have a lock ID not known to the driver, but all vendors currently just use the obvious ID which is 13 bytes of 0.</p>
