---
title: "rte_crypto_rsa_padding(3)"
name: "rte_crypto_rsa_padding"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_rsa_padding/"
description: "rte_crypto_rsa_padding"
---

<p>rte_crypto_rsa_padding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_rsa_padding_type type enum rte_crypto_auth_algorithm hash enum rte_crypto_auth_algorithm mgf1hash uint16_t pss_saltlen rte_crypto_param oaep_label</p><h2>Detailed Description</h2>
<p>RSA padding type</p>
<p>Definition at line <b>287</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_rsa_padding_type</b> type</h3>
<p>RSA padding scheme to be used for transform</p>
<p>Definition at line <b>288</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b> hash</h3>
<p>RSA padding hash algorithm Valid hash algorithms are: MD5, SHA1, SHA224, SHA256, SHA384, SHA512</p>

<p>When a specific padding type is selected, the following rules apply:</p>
<ul> <li>RTE_CRYPTO_RSA_PADDING_NONE: This field is ignored by the PMD</li> <li>RTE_CRYPTO_RSA_PADDING_PKCS1_5: When signing an operation this field is used to determine value of the DigestInfo structure, therefore specifying which algorithm was used to create the message digest. When doing encryption/decryption this field is ignored for this padding type.</li> <li>RTE_CRYPTO_RSA_PADDING_OAEP This field shall be set with the hash algorithm used in the padding scheme</li> <li>RTE_CRYPTO_RSA_PADDING_PSS This field shall be set with the hash algorithm used in the padding scheme (and to create the input message digest)</li>
</ul>
<p>Definition at line <b>290</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b> mgf1hash</h3>
<p>Hash algorithm to be used for mask generation if the padding scheme is either OAEP or PSS. If the padding scheme is unspecified a data hash algorithm is used for mask generation. Valid hash algorithms are: MD5, SHA1, SHA224, SHA256, SHA384, SHA512</p>
<p>Definition at line <b>315</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>uint16_t pss_saltlen</h3>
<p>RSA PSS padding salt length</p>

<p>Used only when RTE_CRYPTO_RSA_PADDING_PSS padding is selected, otherwise ignored.</p>
<p>Definition at line <b>323</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> oaep_label</h3>
<p>RSA OAEP padding optional label</p>

<p>Used only when RTE_CRYPTO_RSA_PADDING_OAEP padding is selected, otherwise ignored. If label.data == NULL, a default label (empty string) is used.</p>
<p>Definition at line <b>330</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
