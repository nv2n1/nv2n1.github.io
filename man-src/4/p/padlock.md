---
title: "padlock(4)"
name: "padlock"
section: "4"
letter: "p"
url: "/docs/linux/man/4-padlock/"
description: "padlock – driver for the cryptographic functions and RNG in VIA C3, C7 and Eden processors"
---

<p><code>padlock</code> – driver for the cryptographic functions and RNG in VIA C3, C7 and Eden processors</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device padlock</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>padlock_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The C3 and Eden processor series from VIA include hardware acceleration for AES. The C7 series includes hardware acceleration for AES, SHA1, SHA256 and RSA. All of the above processor series include a hardware random number generator.</p>
<p>The <code>padlock</code> driver registers itself to accelerate AES operations and, if available, HMAC/SHA1 and HMAC/SHA256 for crypto(4). It also registers itself to accelerate other HMAC algorithms, although there is no hardware acceleration for those algorithms. This is only needed so <code>padlock</code> can work with ipsec(4).</p>
<p>The hardware random number generator supplies data for the kernel <a href="/docs/linux/man/4-random/">random</a>(4) subsystem.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), crypto(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipsec(4), <a href="/docs/linux/man/4-random/">random</a>(4), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>padlock</code> driver first appeared in OpenBSD. The first FreeBSD release to include it was FreeBSD 6.0.</p> <h2>AUTHORS</h2>
<p>The <code>padlock</code> driver with AES encryption support was written by Jason Wright &lt;<a href="mailto:jason@OpenBSD.org">jason@OpenBSD.org</a>&gt;. It was ported to FreeBSD and then extended to support SHA1 and SHA256 by Pawel Jakub Dawidek &lt;<a href="mailto:pjd@FreeBSD.org">pjd@FreeBSD.org</a>&gt;. This manual page was written by Christian Brueffer &lt;<a href="mailto:brueffer@FreeBSD.org">brueffer@FreeBSD.org</a>&gt;.</p>
