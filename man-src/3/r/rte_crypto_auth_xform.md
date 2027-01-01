---
title: "rte_crypto_auth_xform(3)"
name: "rte_crypto_auth_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_auth_xform/"
description: "rte_crypto_auth_xform"
---

<p>rte_crypto_auth_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_auth_operation op enum rte_crypto_auth_algorithm algo struct { const uint8_t * data uint16_t length } key struct { uint16_t offset uint16_t length } iv uint16_t digest_length</p><h2>Detailed Description</h2>
<p>Authentication / Hash transform data.</p>

<p>This structure contains data relating to an authentication/hash crypto transforms. The fields op, algo and digest_length are common to all authentication transforms and MUST be set.</p>
<p>Definition at line <b>406</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_auth_operation</b> op</h3>
<p>Authentication operation type</p>
<p>Definition at line <b>407</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b> algo</h3>
<p>Authentication algorithm selection</p>
<p>Definition at line <b>409</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>const uint8_t* data</h3>
<p>pointer to key data</p>
<p>Definition at line <b>413</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint16_t length</h3>
<p>key length in bytes</p>

<p>Length of valid IV data.</p>

<ul> <li>For SNOW3G in UIA2 mode, for ZUC in EIA3 mode and for AES-GMAC, this is the length of the IV.</li> <li>For KASUMI in F9 mode and other authentication algorithms, this field is not used.</li> <li>For GMAC mode, this is either: 1) Number greater or equal to one, which means that IV is used and J0 will be computed internally, a minimum of 16 bytes must be allocated. 2) Zero, in which case data points to J0. In this case 16 bytes of J0 should be passed where J0 is defined by NIST SP800-38D.</li>
</ul>
<p>Definition at line <b>414</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct { ... } key</h3>
<p>Authentication key data. The authentication key length MUST be less than or equal to the block size of the algorithm. It is the callers responsibility to ensure that the key length is compliant with the standard being used (for example RFC 2104, FIPS 198a).</p> <h3>uint16_t offset</h3>
<p>Starting point for Initialisation Vector or Counter, specified as number of bytes from start of crypto operation (<b>rte_crypto_op</b>).</p>

<ul> <li>For SNOW 3G in UIA2 mode, for ZUC in EIA3 mode this is the authentication Initialisation Vector (IV) value. For AES-GMAC IV description please refer to the field <b>length</b><b> in iv struct.</b></li> <li>For KASUMI in F9 mode and other authentication algorithms, this field is not used.</li>
</ul>
<p>For optimum performance, the data pointed to SHOULD be 8-byte aligned.</p>
<p>Definition at line <b>424</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct { ... } iv</h3>
<p>Initialisation vector parameters</p> <h3>uint16_t digest_length</h3>
<p>Length of the digest to be returned. If the verify option is set, this specifies the length of the digest to be compared for the session.</p>

<p>It is the caller's responsibility to ensure that the digest length is compliant with the hash algorithm being used. If the value is less than the maximum length allowed by the hash, the result shall be truncated.</p>
<p>Definition at line <b>460</b> of file <b>rte_crypto_sym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
