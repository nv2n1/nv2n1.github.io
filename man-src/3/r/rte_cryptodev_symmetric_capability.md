---
title: "rte_cryptodev_symmetric_capability(3)"
name: "rte_cryptodev_symmetric_capability"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cryptodev_symmetric_capability/"
description: "rte_cryptodev_symmetric_capability"
---

<p>rte_cryptodev_symmetric_capability</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_cryptodev.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_sym_xform_type xform_type</p><h2>Detailed Description</h2>
<p>Symmetric Crypto Capability</p>
<p>Definition at line <b>107</b> of file <b>rte_cryptodev.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_sym_xform_type</b> xform_type</h3>
<p>Transform type : Authentication / Cipher / AEAD</p>
<p>Definition at line <b>108</b> of file <b>rte_cryptodev.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b> algo</h3>
<p>authentication algorithm</p>
<p>Definition at line <b>112</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint16_t block_size</h3>
<p>algorithm block size</p>
<p>Definition at line <b>114</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct <b>rte_crypto_param_range</b> key_size</h3>
<p>auth key size range</p>

<p>cipher key size range</p>

<p>AEAD key size range</p>
<p>Definition at line <b>116</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct <b>rte_crypto_param_range</b> digest_size</h3>
<p>digest size range</p>
<p>Definition at line <b>118</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct <b>rte_crypto_param_range</b> aad_size</h3>
<p>Additional authentication data size range</p>
<p>Definition at line <b>120</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct <b>rte_crypto_param_range</b> iv_size</h3>
<p>Initialisation vector data size range</p>
<p>Definition at line <b>122</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct { ... } auth</h3>
<p>Symmetric Authentication transform capabilities</p> <h3>enum <b>rte_crypto_cipher_algorithm</b> algo</h3>
<p>cipher algorithm</p>
<p>Definition at line <b>127</b> of file <b>rte_cryptodev.h</b>.</p> <h3>uint32_t dataunit_set</h3>
<p>Supported data-unit lengths: RTE_CRYPTO_CIPHER_DATA_UNIT_LEN_* bits or 0 for lengths defined in the algorithm standard.</p>
<p>Definition at line <b>135</b> of file <b>rte_cryptodev.h</b>.</p> <h3>struct { ... } cipher</h3>
<p>Symmetric Cipher transform capabilities</p> <h3>enum <b>rte_crypto_aead_algorithm</b> algo</h3>
<p>AEAD algorithm</p>
<p>Definition at line <b>144</b> of file <b>rte_cryptodev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
