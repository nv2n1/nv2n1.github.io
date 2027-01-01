---
title: "RTE_CRYPTO_ASYM_FLAG_SHARED_KEY_NO_PADDING(3)"
name: "rte_crypto_asym_flag_shared_key_no_padding"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_asym_flag_shared_key_no_padding/"
description: "rte_crypto_asym.h"
---

<p>rte_crypto_asym.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
#include &lt;stdint.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;rte_common.h&gt;
#include 'rte_crypto_sym.h'</code></pre><h3>Data Structures</h3><p>struct rte_crypto_param_t struct rte_crypto_ec_point struct rte_crypto_rsa_priv_key_qt struct rte_crypto_rsa_padding struct rte_crypto_rsa_xform struct rte_crypto_modex_xform struct rte_crypto_modinv_xform struct rte_crypto_dh_xform struct rte_crypto_dsa_xform struct rte_crypto_ec_xform struct rte_crypto_mod_op_param struct rte_crypto_rsa_op_param struct rte_crypto_dh_op_param struct rte_crypto_ecdh_op_param struct rte_crypto_dsa_op_param struct rte_crypto_ecdsa_op_param struct rte_crypto_eddsa_op_param struct rte_crypto_ecpm_op_param struct rte_crypto_sm2_op_param struct rte_crypto_ml_kem_xform struct rte_crypto_ml_kem_keygen_op struct rte_crypto_ml_kem_keyver_op struct rte_crypto_ml_kem_encap_op struct rte_crypto_ml_kem_decap_op struct rte_crypto_ml_kem_op struct rte_crypto_ml_dsa_xform struct rte_crypto_ml_dsa_keygen_op struct rte_crypto_ml_dsa_siggen_op struct rte_crypto_ml_dsa_sigver_op struct rte_crypto_ml_dsa_op struct rte_crypto_asym_xform struct rte_crypto_asym_op</p><h3>Macros</h3><pre><code>#define RTE_CRYPTO_ASYM_FLAG_PUB_KEY_NO_PADDING RTE_BIT32(0)
#define RTE_CRYPTO_ASYM_FLAG_SHARED_KEY_NO_PADDING RTE_BIT32(1)
#define RTE_CRYPTO_ASYM_FLAG_PUB_KEY_COMPRESSED RTE_BIT32(2)</code></pre><h3>Typedefs</h3><pre><code>typedef struct rte_crypto_param_t rte_crypto_param
typedef rte_crypto_param rte_crypto_uint</code></pre><h3>Enumerations</h3><p>enum rte_crypto_curve_id enum rte_crypto_edward_instance enum rte_crypto_asym_xform_type { RTE_CRYPTO_ASYM_XFORM_UNSPECIFIED = 0, RTE_CRYPTO_ASYM_XFORM_NONE, RTE_CRYPTO_ASYM_XFORM_RSA, RTE_CRYPTO_ASYM_XFORM_DH, RTE_CRYPTO_ASYM_XFORM_DSA, RTE_CRYPTO_ASYM_XFORM_MODINV, RTE_CRYPTO_ASYM_XFORM_MODEX, RTE_CRYPTO_ASYM_XFORM_ECDSA, RTE_CRYPTO_ASYM_XFORM_ECDH, RTE_CRYPTO_ASYM_XFORM_ECPM, RTE_CRYPTO_ASYM_XFORM_ECFPM, RTE_CRYPTO_ASYM_XFORM_SM2, RTE_CRYPTO_ASYM_XFORM_EDDSA, RTE_CRYPTO_ASYM_XFORM_ML_KEM, RTE_CRYPTO_ASYM_XFORM_ML_DSA } enum rte_crypto_asym_op_type { RTE_CRYPTO_ASYM_OP_ENCRYPT, RTE_CRYPTO_ASYM_OP_DECRYPT, RTE_CRYPTO_ASYM_OP_SIGN, RTE_CRYPTO_ASYM_OP_VERIFY, RTE_CRYPTO_ASYM_OP_LIST_END } enum rte_crypto_asym_ke_type { RTE_CRYPTO_ASYM_KE_PRIV_KEY_GENERATE, RTE_CRYPTO_ASYM_KE_PUB_KEY_GENERATE, RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE, RTE_CRYPTO_ASYM_KE_PUB_KEY_VERIFY } enum rte_crypto_rsa_padding_type { RTE_CRYPTO_RSA_PADDING_NONE = 0, RTE_CRYPTO_RSA_PADDING_PKCS1_5, RTE_CRYPTO_RSA_PADDING_OAEP, RTE_CRYPTO_RSA_PADDING_PSS } enum rte_crypto_rsa_priv_key_type { RTE_RSA_KEY_TYPE_EXP, RTE_RSA_KEY_TYPE_QT } enum rte_crypto_sm2_op_capa { RTE_CRYPTO_SM2_RNG, RTE_CRYPTO_SM2_PH, RTE_CRYPTO_SM2_PARTIAL } enum rte_crypto_ml_kem_type enum rte_crypto_ml_kem_op_type enum rte_crypto_ml_dsa_type enum rte_crypto_ml_dsa_op_type</p><h3>Variables</h3><p>const char * rte_crypto_asym_ke_strings [] const char * rte_crypto_asym_op_strings [] const uint16_t rte_crypto_ml_kem_pubkey_size []</p><h2>Detailed Description</h2>
<p>RTE Definitions for Asymmetric Cryptography</p>

<p>Defines asymmetric algorithms and modes, as well as supported asymmetric crypto operations.</p>
<p>Definition in file <b>rte_crypto_asym.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_CRYPTO_ASYM_FLAG_PUB_KEY_NO_PADDING <b>RTE_BIT32</b>(0)</h3>
<p>Flag to denote public key will be returned without leading zero bytes and if the flag is not set, public key will be padded to the left with zeros to the size of the underlying algorithm (default)</p>
<p>Definition at line <b>58</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>#define RTE_CRYPTO_ASYM_FLAG_SHARED_KEY_NO_PADDING <b>RTE_BIT32</b>(1)</h3>
<p>Flag to denote shared secret will be returned without leading zero bytes and if the flag is not set, shared secret will be padded to the left with zeros to the size of the underlying algorithm (default)</p>
<p>Definition at line <b>64</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>#define RTE_CRYPTO_ASYM_FLAG_PUB_KEY_COMPRESSED <b>RTE_BIT32</b>(2)</h3>
<p>Flag to denote public key will be returned in compressed form</p>
<p>Definition at line <b>70</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> struct <b>rte_crypto_param_t</b> <b>rte_crypto_param</b></h3>
<p>Buffer to hold crypto params required for asym operations.</p>

<p>These buffers can be used for both input to PMD and output from PMD. When used for output from PMD, application has to ensure the buffer is large enough to hold the target data.</p>

<p>If an operation requires the PMD to generate a random number, and the device supports CSRNG, 'data' should be set to NULL. The crypto parameter in question will not be used by the PMD, as it is internally generated.</p> <h3><b>typedef</b> <b>rte_crypto_param</b> <b>rte_crypto_uint</b></h3>
<p>Unsigned big-integer in big-endian format</p>
<p>Definition at line <b>255</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_crypto_curve_id</b></h3>
<p>List of elliptic curves. This enum aligns with TLS &quot;Supported Groups&quot; registry (previously known as NamedCurve registry). FFDH groups are not, and will not be included in this list. Deprecation for selected curve in TLS does not deprecate the selected curve in Cryptodev. https://www.iana.org/assignments/tls-parameters/tls-parameters.xhtml</p>
<p>Definition at line <b>84</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_edward_instance</b></h3>
<p>List of Edwards curve instances as per RFC 8032 (Section 5).</p>
<p>Definition at line <b>98</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_asym_xform_type</b></h3>
<p>Asymmetric crypto transformation types. Each xform type maps to one asymmetric algorithm performing specific operation</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_UNSPECIFIED </i></b></dt> 
<dd>Invalid xform.</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_NONE </i></b></dt> 
<dd>Xform type None. May be supported by PMD to support passthrough op for debugging purpose. if xform_type none , op_type is disregarded.</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_RSA </i></b></dt> 
<dd>RSA. Performs Encrypt, Decrypt, Sign and Verify. Refer to <b>rte_crypto_asym_op_type</b></dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_DH </i></b></dt> 
<dd>Diffie-Hellman. Performs Key Generate and Shared Secret Compute. Refer to <b>rte_crypto_asym_op_type</b></dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_DSA </i></b></dt> 
<dd>Digital Signature Algorithm Performs Signature Generation and Verification. Refer to <b>rte_crypto_asym_op_type</b></dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_MODINV </i></b></dt> 
<dd>Modular Multiplicative Inverse Perform Modular Multiplicative Inverse b^(-1) mod n</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_MODEX </i></b></dt> 
<dd>Modular Exponentiation Perform Modular Exponentiation b^e mod n</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_ECDSA </i></b></dt> 
<dd>Elliptic Curve Digital Signature Algorithm Perform Signature Generation and Verification.</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_ECDH </i></b></dt> 
<dd>Elliptic Curve Diffie Hellman</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_ECPM </i></b></dt> 
<dd>Elliptic Curve Point Multiplication</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_ECFPM </i></b></dt> 
<dd>Elliptic Curve Fixed Point Multiplication</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_SM2 </i></b></dt> 
<dd>ShangMi 2 Performs Encrypt, Decrypt, Sign and Verify. Refer to <b>rte_crypto_asym_op_type</b>.</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_EDDSA </i></b></dt> 
<dd>Edwards Curve Digital Signature Algorithm Perform Signature Generation and Verification.</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_ML_KEM </i></b></dt> 
<dd>Module Lattice based Key Encapsulation Mechanism Performs Key Pair Generation, Encapsulation and Decapsulation.</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_XFORM_ML_DSA </i></b></dt> 
<dd>Module Lattice based Digital Signature Algorithm Performs Key Pair Generation, Signature Generation and Verification.</dd>
</dl>
<p>Definition at line <b>111</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_asym_op_type</b></h3>
<p>Asymmetric crypto operation type variants</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_ASYM_OP_ENCRYPT </i></b></dt> 
<dd>Asymmetric Encrypt operation</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_OP_DECRYPT </i></b></dt> 
<dd>Asymmetric Decrypt operation</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_OP_SIGN </i></b></dt> 
<dd>Signature Generation operation</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_OP_VERIFY </i></b></dt> 
<dd>Signature Verification operation</dd>
</dl>
<p>Definition at line <b>174</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_asym_ke_type</b></h3>
<p>Asymmetric crypto key exchange operation type</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_ASYM_KE_PRIV_KEY_GENERATE </i></b></dt> 
<dd>Private Key generation operation</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_KE_PUB_KEY_GENERATE </i></b></dt> 
<dd>Public Key generation operation</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_KE_SHARED_SECRET_COMPUTE </i></b></dt> 
<dd>Shared Secret compute operation</dd> 
<dt><b><i>RTE_CRYPTO_ASYM_KE_PUB_KEY_VERIFY </i></b></dt> 
<dd>Public Key Verification - can be used for elliptic curve point validation.</dd>
</dl>
<p>Definition at line <b>189</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_rsa_padding_type</b></h3>
<p>Padding types for RSA signature.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_RSA_PADDING_NONE </i></b></dt> 
<dd>RSA no padding scheme</dd> 
<dt><b><i>RTE_CRYPTO_RSA_PADDING_PKCS1_5 </i></b></dt> 
<dd>RSA PKCS#1 PKCS1-v1_5 padding scheme. For signatures block type 01, for encryption block type 02 are used.</dd> 
<dt><b><i>RTE_CRYPTO_RSA_PADDING_OAEP </i></b></dt> 
<dd>RSA PKCS#1 OAEP padding scheme</dd> 
<dt><b><i>RTE_CRYPTO_RSA_PADDING_PSS </i></b></dt> 
<dd>RSA PKCS#1 PSS padding scheme</dd>
</dl>
<p>Definition at line <b>205</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_rsa_priv_key_type</b></h3>
<p>RSA private key type enumeration</p>

<p>enumerates private key format required to perform RSA crypto transform.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_RSA_KEY_TYPE_EXP </i></b></dt> 
<dd>RSA private key is an exponent</dd> 
<dt><b><i>RTE_RSA_KEY_TYPE_QT </i></b></dt> 
<dd>RSA private key is in quintuple format See <b>rte_crypto_rsa_priv_key_qt</b></dd>
</dl>
<p>Definition at line <b>224</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_sm2_op_capa</b></h3>
<p>SM2 operation capabilities</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_SM2_RNG </i></b></dt> 
<dd>Random number generator supported in SM2 ops.</dd> 
<dt><b><i>RTE_CRYPTO_SM2_PH </i></b></dt> 
<dd>Prehash message before crypto op.</dd> 
<dt><b><i>RTE_CRYPTO_SM2_PARTIAL </i></b></dt> 
<dd>Calculate elliptic curve points only.</dd>
</dl>
<p>Definition at line <b>674</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_ml_kem_type</b></h3>
<p>PQC ML-KEM parameter type</p>

<p>List of ML-KEM parameter types used in PQC</p>
<p>Definition at line <b>778</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_ml_kem_op_type</b></h3>
<p>PQC ML-KEM op type</p>

<p>List of ML-KEM op types in PQC</p>
<p>Definition at line <b>790</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_ml_dsa_type</b></h3>
<p>PQC ML-DSA parameter type</p>

<p>List of ML-DSA parameter types used in PQC</p>
<p>Definition at line <b>921</b> of file <b>rte_crypto_asym.h</b>.</p> <h3>enum <b>rte_crypto_ml_dsa_op_type</b></h3>
<p>PQC ML-DSA op type</p>

<p>List of ML-DSA op types in PQC</p>
<p>Definition at line <b>933</b> of file <b>rte_crypto_asym.h</b>.</p> <h2>Variable Documentation</h2> <h3>const char* rte_crypto_asym_ke_strings[] [extern]</h3>
<p>asym key exchange operation type name strings</p> <h3>const char* rte_crypto_asym_op_strings[] [extern]</h3>
<p>asym operations type name strings</p> <h3>const uint16_t rte_crypto_ml_kem_pubkey_size[] [extern]</h3>
<p>PQC ML crypto op parameters size</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
