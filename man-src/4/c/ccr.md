---
title: "ccr(4)"
name: "ccr"
section: "4"
letter: "c"
url: "/docs/linux/man/4-ccr/"
description: "ccr – Chelsio T6 crypto accelerator driver"
---

<p><code>ccr</code> – Chelsio T6 crypto accelerator driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device ccr device cxgbe</p><p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>ccr_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ccr</code> driver provides support for the crypto accelerator engine included on PCI Express Ethernet adapters based on the Chelsio Terminator 6 ASIC (T6). The driver accelerates AES-CBC, AES-CCM, AES-CTR, AES-GCM, AES-XTS, SHA1, SHA2-224, SHA2-256, SHA2-384, SHA2-512, SHA1-HMAC, SHA2-224-HMAC, SHA2-256-HMAC, SHA2-384-HMAC, and SHA2-512-HMAC operations for crypto(4) and ipsec(4). The driver also supports chaining one of AES-CBC, AES-CTR, or AES-XTS with SHA1-HMAC, SHA2-224-HMAC, SHA2-256-HMAC, SHA2-384-HMAC, or SHA2-512-HMAC for encrypt-then-authenticate operations. For further hardware information and questions related to hardware requirements, see http://www.chelsio.com/.</p>
<p>The <code>ccr</code> driver attaches as a child of an existing Chelsio NIC device and thus requires that the cxgbe(4) driver be active.</p> <h2>HARDWARE</h2>
<p>The <code>ccr</code> driver supports the crypto accelerator engine included on adapters based on the T6 ASIC:</p>

<ul> <li>Chelsio T6225-CR</li> <li>Chelsio T6225-SO-CR</li> <li>Chelsio T62100-LP-CR</li> <li>Chelsio T62100-SO-CR</li> <li>Chelsio T62100-CR</li>
</ul> <h2>SUPPORT</h2>
<p>For general information and support, go to the Chelsio support website at: http://www.chelsio.com/.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to &lt;<a href="mailto:support@chelsio.com">support@chelsio.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>crypto(4), cxgbe(4), ipsec(4)</p> <h2>HISTORY</h2>
<p>The <code>ccr</code> device driver first appeared in FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>ccr</code> driver was written by John Baldwin &lt;<a href="mailto:jhb@FreeBSD.org">jhb@FreeBSD.org</a>&gt;.</p>
