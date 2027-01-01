---
title: "safexcel(4)"
name: "safexcel"
section: "4"
letter: "s"
url: "/docs/linux/man/4-safexcel/"
description: "safexcel – Inside Secure SafeXcel-IP-97 security packet engine"
---

<p><code>safexcel</code> – Inside Secure SafeXcel-IP-97 security packet engine</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device crypto device cryptodev device safexcel</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>safexcel_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>safexcel</code> driver implements crypto(4) support for the cryptographic acceleration functions of the EIP-97 device found on some Marvell systems-on-chip. The driver can accelerate the following AES modes:</p>

<ul> <li>AES-CBC</li> <li>AES-CTR</li> <li>AES-XTS</li> <li>AES-GCM</li> <li>AES-CCM</li>
</ul>
<p><code>safexcel</code> also implements SHA1 and SHA2 transforms, and can combine AES-CBC and AES-CTR with SHA1-HMAC and SHA2-HMAC for encrypt-then-authenticate operations.</p> <h2>SEE ALSO</h2>
<p>crypto(4), ipsec(4), <a href="/docs/linux/man/4-random/">random</a>(4), geli(8), crypto(9)</p> <h2>HISTORY</h2>
<p>The <code>safexcel</code> driver first appeared in FreeBSD 13.0.</p>
