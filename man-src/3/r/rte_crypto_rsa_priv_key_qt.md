---
title: "rte_crypto_rsa_priv_key_qt(3)"
name: "rte_crypto_rsa_priv_key_qt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_rsa_priv_key_qt/"
description: "rte_crypto_rsa_priv_key_qt"
---

<p>rte_crypto_rsa_priv_key_qt</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>rte_crypto_uint p rte_crypto_uint q rte_crypto_uint dP rte_crypto_uint dQ rte_crypto_uint qInv</p><h2>Detailed Description</h2>
<p>Structure describing RSA private key in quintuple format. See PKCS V1.5 RSA Cryptography Standard.</p>
<p>Definition at line <b>271</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_crypto_uint</b> p</h3>
<p>the first factor</p>
<p>Definition at line <b>272</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> q</h3>
<p>the second factor</p>
<p>Definition at line <b>274</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> dP</h3>
<p>the first factor's CRT exponent</p>
<p>Definition at line <b>276</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> dQ</h3>
<p>the second's factor's CRT exponent</p>
<p>Definition at line <b>278</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_uint</b> qInv</h3>
<p>the CRT coefficient</p>
<p>Definition at line <b>280</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
