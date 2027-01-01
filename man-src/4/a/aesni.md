---
title: "aesni(4)"
name: "aesni"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aesni/"
description: "aesni – driver for the AES and SHA accelerator on x86 CPUs"
---

<p><code>aesni</code> – driver for the AES and SHA accelerator on x86 CPUs</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device cryptodev device aesni</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>aesni_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>Starting with Intel Westmere and AMD Bulldozer, some x86 processors implement a new set of instructions called AESNI. The set of six instructions accelerates the calculation of the key schedule for key lengths of 128, 192, and 256 of the Advanced Encryption Standard (AES) symmetric cipher, and provides a hardware implementation of the regular and the last encryption and decryption rounds.</p>
<p>The processor capability is reported as AESNI in the Features2 line at boot.</p>
<p>Starting with the Intel Goldmont and AMD Ryzen microarchitectures, some x86 processors implement a new set of SHA instructions. The set of seven instructions accelerates the calculation of SHA1 and SHA256 hashes.</p>
<p>The processor capability is reported as SHA in the Structured Extended Features line at boot.</p>
<p>The <code>aesni</code> driver does not attach on systems that lack both CPU capabilities. On systems that support only one of AESNI or SHA extensions, the driver will attach and support that one function.</p>
<p>The <code>aesni</code> driver registers itself to accelerate AES and SHA operations for crypto(4). Besides speed, the advantage of using the <code>aesni</code> driver is that the AESNI operation is data-independent, thus eliminating some attack vectors based on measuring cache use and timings typically present in table-driven implementations.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-crypt/">crypt</a>(3), crypto(4), <a href="/docs/linux/man/4-intro/">intro</a>(4), ipsec(4), padlock(4), <a href="/docs/linux/man/4-random/">random</a>(4), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>aesni</code> driver first appeared in FreeBSD 9.0. SHA support was added in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>aesni</code> driver was written by Konstantin Belousov &lt;<a href="mailto:kib@FreeBSD.org">kib@FreeBSD.org</a>&gt; and Conrad Meyer &lt;<a href="mailto:cem@FreeBSD.org">cem@FreeBSD.org</a>&gt;. The key schedule calculation code was adopted from the sample provided by Intel and used in the analogous OpenBSD driver. The hash step intrinsics implementations were supplied by Intel.</p>
