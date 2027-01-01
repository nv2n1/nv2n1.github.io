---
title: "rte_crypto_rsa_op_param(3)"
name: "rte_crypto_rsa_op_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_rsa_op_param/"
description: "rte_crypto_rsa_op_param"
---

<p>rte_crypto_rsa_op_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_asym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_asym_op_type op_type rte_crypto_param message rte_crypto_param cipher rte_crypto_param sign</p><h2>Detailed Description</h2>
<p>RSA operation params</p>
<p>Definition at line <b>444</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_asym_op_type</b> op_type</h3>
<p>Type of RSA operation for transform</p>
<p>Definition at line <b>445</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> message</h3>
<p>Pointer to input data</p>
<ul> <li>to be encrypted for RSA public encrypt.</li> <li>to be signed for RSA sign generation.</li> <li>to be authenticated for RSA sign verification.</li>
</ul>
<p>Pointer to output data</p>
<dl> 
<dt>•</dt> 
<dd>for RSA private decrypt. In this case the underlying array should have been allocated with enough memory to hold plaintext output (i.e. must be at least RSA key size). The message.length field could be either 0 or minimal length expected from PMD. This could be validated and overwritten by the PMD with the decrypted length.</dd>
</dl>
<p>Definition at line <b>448</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> cipher</h3>
<p>Pointer to input data</p>
<dl> 
<dt>•</dt> 
<dd>to be decrypted for RSA private decrypt.</dd>
</dl>
<p>Pointer to output data</p>
<dl> 
<dt>•</dt> 
<dd>for RSA public encrypt. In this case the underlying array should have been allocated with enough memory to hold ciphertext output (i.e. must be at least RSA key size). The cipher.length field could be either 0 or minimal length expected from PMD. This could be validated and overwritten by the PMD with the encrypted length.</dd>
</dl>
<p>When RTE_CRYPTO_RSA_PADDING_NONE and RTE_CRYPTO_ASYM_OP_VERIFY selected, this is an output of decrypted signature.</p>
<p>Definition at line <b>465</b> of file <b>rte_crypto_asym.h</b>.</p> <h3><b>rte_crypto_param</b> sign</h3>
<p>Pointer to input data</p>
<dl> 
<dt>•</dt> 
<dd>to be verified for RSA public decrypt.</dd>
</dl>
<p>Pointer to output data</p>
<dl> 
<dt>•</dt> 
<dd>for RSA private encrypt. In this case the underlying array should have been allocated with enough memory to hold signature output (i.e. must be at least RSA key size). The sign.length field could be either 0 or minimal length expected from PMD. This could be validated and overwritten by the PMD with the signature length.</dd>
</dl>
<p>Definition at line <b>483</b> of file <b>rte_crypto_asym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
