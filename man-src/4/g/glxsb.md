---
title: "glxsb(4)"
name: "glxsb"
section: "4"
letter: "g"
url: "/docs/linux/man/4-glxsb/"
description: "glxsb – Geode LX Security Block crypto accelerator"
---

<p><code>glxsb</code> – Geode LX Security Block crypto accelerator</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device glxsb</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>glxsb_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>glxsb</code> driver supports the security block of the Geode LX series processors. The Geode LX is a member of the AMD Geode family of integrated x86 system chips.</p>
<p>Driven by periodic checks for available data from the generator, <code>glxsb</code> supplies entropy to the <a href="/docs/linux/man/4-random/">random</a>(4) driver for common usage.</p>
<p><code>glxsb</code> also supports acceleration of AES-128-CBC operations for crypto(4). It also registers itself to accelerate other HMAC algorithms, although there is no hardware acceleration for those algorithms. This is only needed so <code>glxsb</code> can work with ipsec(4).</p> <h2>CAVEAT</h2>
<p>The crypto(9) framework will fail to open the crypto session on the device if the AES key's length is != 128 bits. This prevents the use of the <code>glxsb</code> device driver with AES keys of length != 128 bits.</p> <h2>SEE ALSO</h2>
<p>crypto(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipsec(4), pci(4), <a href="/docs/linux/man/4-random/">random</a>(4), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>glxsb</code> device driver first appeared in OpenBSD 4.1. The <code>glxsb</code> device driver was imported into FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>The <code>glxsb</code> device driver was written for OpenBSD by Tom Cosgrove. It was ported to FreeBSD by Patrick Lamaiziere &lt;<a href="mailto:patfbsd@davenulle.org">patfbsd@davenulle.org</a>&gt;.</p>
