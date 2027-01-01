---
title: "rte_crypto_op(3)"
name: "rte_crypto_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_op/"
description: "rte_crypto_op"
---

<p>rte_crypto_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto.h&gt;</code></pre><h3>Data Fields</h3><pre><code>struct rte_mempool * mempool
rte_iova_t phys_addr
union {
struct rte_crypto_sym_op sym [0]
struct rte_crypto_asym_op asym [0]
};</code></pre><h2>Detailed Description</h2>
<p>Cryptographic Operation.</p>

<p>This structure contains data relating to performing cryptographic operations. This operation structure is used to contain any operation which is supported by the cryptodev API, PMDs should check the type parameter to verify that the operation is a support function of the device. Crypto operations are enqueued and dequeued in crypto PMDs using the <b>rte_cryptodev_enqueue_burst()</b> / <b>rte_cryptodev_dequeue_burst()</b> .</p>
<p>Definition at line <b>91</b> of file <b>rte_crypto.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>operation type</p>
<p>Definition at line <b>97</b> of file <b>rte_crypto.h</b>.</p> <h3>uint8_t status</h3>
<p>operation status - this is reset to RTE_CRYPTO_OP_STATUS_NOT_PROCESSED on allocation from mempool and will be set to RTE_CRYPTO_OP_STATUS_SUCCESS after crypto operation is successfully processed by a crypto PMD</p>
<p>Definition at line <b>99</b> of file <b>rte_crypto.h</b>.</p> <h3>uint8_t sess_type</h3>
<p>operation session type</p>
<p>Definition at line <b>107</b> of file <b>rte_crypto.h</b>.</p> <h3>uint8_t aux_flags</h3>
<p>Operation specific auxiliary/additional flags. These flags carry additional information from/to the operation. Processing of the same is optional.</p>

<p>The flags are defined as RTE_CRYPTO_OP_AUX_FLAGS_* and would be set by PMD for application consumption when the status is RTE_CRYPTO_OP_STATUS_SUCCESS. In case of errors, the value of this field is undefined.</p>

<p>With TLS record offload (RTE_SECURITY_PROTOCOL_TLS_RECORD), application may provide the extra padding required for the plaintext provided. This field can be used for passing the same in units of 8B. The value would be set by application for PMD consumption.</p>

<p><b>See also</b></p>
<p>struct <b>rte_security_tls_record_sess_options</b></p>
<p>Definition at line <b>109</b> of file <b>rte_crypto.h</b>.</p> <h3>uint8_t content_type</h3>
<p>Content type. The field can act both as input and output.</p>

<p>As input, for passing message type in case of record write (encrypt) operation. Applicable for,</p>
<dl> 
<dt>1.</dt> 
<dd>TLS 1.2</dd> 
<dt>2.</dt> 
<dd>TLS 1.3</dd> 
<dt>3.</dt> 
<dd>DTLS 1.2</dd>
</dl>
<p>As output, for returning message type in case of record read (decrypt) operation. Applicable for,</p>
<dl> 
<dt>1.</dt> 
<dd>TLS 1.3</dd>
</dl>
<p>Message types are listed as RTE_TLS_TYPE_* and RTE_DTLS_TYPE_*.</p>
<p>Definition at line <b>128</b> of file <b>rte_crypto.h</b>.</p> <h3>struct { ... } tls_record</h3>
<p>TLS record</p> <h3>union { ... } param1</h3>
<p>Additional per operation parameter 1.</p> <h3>uint8_t reserved[1]</h3>
<p>Reserved bytes to fill 64 bits for future additions</p>
<p>Definition at line <b>149</b> of file <b>rte_crypto.h</b>.</p> <h3>uint16_t private_data_offset</h3>
<p>Offset to indicate start of private data (if any). The offset is counted from the start of the <b>rte_crypto_op</b> including IV. The private data may be used by the application to store information which should remain untouched in the library/driver</p>
<p>Definition at line <b>153</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_mempool</b>* mempool</h3>
<p>crypto operation mempool which operation is allocated from</p>
<p>Definition at line <b>163</b> of file <b>rte_crypto.h</b>.</p> <h3><b>rte_iova_t</b> phys_addr</h3>
<p>physical address of crypto operation</p>
<p>Definition at line <b>166</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_crypto_sym_op</b> sym[0]</h3>
<p>Symmetric operation parameters</p>
<p>Definition at line <b>178</b> of file <b>rte_crypto.h</b>.</p> <h3>struct <b>rte_crypto_asym_op</b> asym[0]</h3>
<p>Asymmetric operation parameters</p>
<p>Definition at line <b>181</b> of file <b>rte_crypto.h</b>.</p> <h3>__extension__ union { ... }</h3>
<p>operation specific parameters</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
