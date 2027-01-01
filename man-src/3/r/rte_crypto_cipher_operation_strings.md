---
title: "rte_crypto_cipher_operation_strings(3)"
name: "rte_crypto_cipher_operation_strings"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_cipher_operation_strings/"
description: "rte_crypto_sym.h"
---

<p>rte_crypto_sym.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
#include &lt;rte_compat.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_mempool.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_crypto_vec struct rte_crypto_sgl struct rte_crypto_va_iova_ptr struct rte_crypto_sym_vec union rte_crypto_sym_ofs struct rte_crypto_cipher_xform struct rte_crypto_auth_xform struct rte_crypto_sym_xform struct rte_crypto_sym_op</p><h3>Enumerations</h3><p>enum rte_crypto_cipher_algorithm { RTE_CRYPTO_CIPHER_NULL = 1, RTE_CRYPTO_CIPHER_3DES_CBC, RTE_CRYPTO_CIPHER_3DES_CTR, RTE_CRYPTO_CIPHER_3DES_ECB, RTE_CRYPTO_CIPHER_AES_CBC, RTE_CRYPTO_CIPHER_AES_CTR, RTE_CRYPTO_CIPHER_AES_ECB, RTE_CRYPTO_CIPHER_AES_F8, RTE_CRYPTO_CIPHER_AES_XTS, RTE_CRYPTO_CIPHER_ARC4, RTE_CRYPTO_CIPHER_KASUMI_F8, RTE_CRYPTO_CIPHER_SNOW3G_UEA2, RTE_CRYPTO_CIPHER_ZUC_EEA3, RTE_CRYPTO_CIPHER_DES_CBC, RTE_CRYPTO_CIPHER_AES_DOCSISBPI, RTE_CRYPTO_CIPHER_DES_DOCSISBPI, RTE_CRYPTO_CIPHER_SM4_ECB, RTE_CRYPTO_CIPHER_SM4_CBC, RTE_CRYPTO_CIPHER_SM4_CTR, RTE_CRYPTO_CIPHER_SM4_OFB, RTE_CRYPTO_CIPHER_SM4_CFB, RTE_CRYPTO_CIPHER_SM4_XTS } enum rte_crypto_cipher_operation { RTE_CRYPTO_CIPHER_OP_ENCRYPT, RTE_CRYPTO_CIPHER_OP_DECRYPT } enum rte_crypto_auth_algorithm { RTE_CRYPTO_AUTH_NULL = 1, RTE_CRYPTO_AUTH_AES_CBC_MAC, RTE_CRYPTO_AUTH_AES_CMAC, RTE_CRYPTO_AUTH_AES_GMAC, RTE_CRYPTO_AUTH_AES_XCBC_MAC, RTE_CRYPTO_AUTH_KASUMI_F9, RTE_CRYPTO_AUTH_MD5, RTE_CRYPTO_AUTH_MD5_HMAC, RTE_CRYPTO_AUTH_SHA1, RTE_CRYPTO_AUTH_SHA1_HMAC, RTE_CRYPTO_AUTH_SHA224, RTE_CRYPTO_AUTH_SHA224_HMAC, RTE_CRYPTO_AUTH_SHA256, RTE_CRYPTO_AUTH_SHA256_HMAC, RTE_CRYPTO_AUTH_SHA384, RTE_CRYPTO_AUTH_SHA384_HMAC, RTE_CRYPTO_AUTH_SHA512, RTE_CRYPTO_AUTH_SHA512_HMAC, RTE_CRYPTO_AUTH_SNOW3G_UIA2, RTE_CRYPTO_AUTH_ZUC_EIA3, RTE_CRYPTO_AUTH_SHA3_224, RTE_CRYPTO_AUTH_SHA3_224_HMAC, RTE_CRYPTO_AUTH_SHA3_256, RTE_CRYPTO_AUTH_SHA3_256_HMAC, RTE_CRYPTO_AUTH_SHA3_384, RTE_CRYPTO_AUTH_SHA3_384_HMAC, RTE_CRYPTO_AUTH_SHA3_512, RTE_CRYPTO_AUTH_SHA3_512_HMAC, RTE_CRYPTO_AUTH_SM3, RTE_CRYPTO_AUTH_SHAKE_128, RTE_CRYPTO_AUTH_SHAKE_256, RTE_CRYPTO_AUTH_SM3_HMAC } enum rte_crypto_auth_operation { RTE_CRYPTO_AUTH_OP_VERIFY, RTE_CRYPTO_AUTH_OP_GENERATE } enum rte_crypto_aead_algorithm { RTE_CRYPTO_AEAD_AES_CCM = 1, RTE_CRYPTO_AEAD_AES_GCM, RTE_CRYPTO_AEAD_CHACHA20_POLY1305, RTE_CRYPTO_AEAD_SM4_GCM } enum rte_crypto_aead_operation { RTE_CRYPTO_AEAD_OP_ENCRYPT, RTE_CRYPTO_AEAD_OP_DECRYPT } enum rte_crypto_sym_xform_type { RTE_CRYPTO_SYM_XFORM_NOT_SPECIFIED = 0, RTE_CRYPTO_SYM_XFORM_AUTH, RTE_CRYPTO_SYM_XFORM_CIPHER, RTE_CRYPTO_SYM_XFORM_AEAD }</p><h3>Functions</h3><pre><code>static void __rte_crypto_sym_op_reset (struct rte_crypto_sym_op *op)
static struct rte_crypto_sym_xform * __rte_crypto_sym_op_sym_xforms_alloc (struct rte_crypto_sym_op *sym_op, void *priv_data, uint8_t nb_xforms)
static int __rte_crypto_sym_op_attach_sym_session (struct rte_crypto_sym_op *sym_op, void *sess)
static __rte_experimental int rte_crypto_mbuf_to_vec (const struct rte_mbuf *mb, uint32_t ofs, uint32_t len, struct rte_crypto_vec vec[], uint32_t num)</code></pre><h3>Variables</h3><p>const char * rte_crypto_cipher_operation_strings [] const char * rte_crypto_auth_operation_strings [] const char * rte_crypto_aead_operation_strings []</p><h2>Detailed Description</h2>
<p>RTE Definitions for Symmetric Cryptography</p>

<p>Defines symmetric cipher and authentication algorithms and modes, as well as supported symmetric crypto operation combinations.</p>
<p>Definition in file <b>rte_crypto_sym.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_crypto_cipher_algorithm</b></h3>
<p>Symmetric Cipher Algorithms</p>

<p>Note, to avoid ABI breakage across releases</p>
<ul> <li>LIST_END should not be added to this enum</li> <li>the order of enums should not be changed</li> <li>new algorithms should only be added to the end</li>
</ul>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_CIPHER_NULL </i></b></dt> 
<dd>NULL cipher algorithm. No mode applies to the NULL algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_3DES_CBC </i></b></dt> 
<dd>Triple DES algorithm in CBC mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_3DES_CTR </i></b></dt> 
<dd>Triple DES algorithm in CTR mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_3DES_ECB </i></b></dt> 
<dd>Triple DES algorithm in ECB mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_AES_CBC </i></b></dt> 
<dd>AES algorithm in CBC mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_AES_CTR </i></b></dt> 
<dd>AES algorithm in Counter mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_AES_ECB </i></b></dt> 
<dd>AES algorithm in ECB mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_AES_F8 </i></b></dt> 
<dd>AES algorithm in F8 mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_AES_XTS </i></b></dt> 
<dd>AES algorithm in XTS mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_ARC4 </i></b></dt> 
<dd>(A)RC4 cipher algorithm</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_KASUMI_F8 </i></b></dt> 
<dd>KASUMI algorithm in F8 mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SNOW3G_UEA2 </i></b></dt> 
<dd>SNOW 3G algorithm in UEA2 mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_ZUC_EEA3 </i></b></dt> 
<dd>ZUC algorithm in EEA3 mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_DES_CBC </i></b></dt> 
<dd>DES algorithm in CBC mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_AES_DOCSISBPI </i></b></dt> 
<dd>AES algorithm using modes required by DOCSIS Baseline Privacy Plus Spec. Chained mbufs are not supported in this mode, i.e. <b>rte_mbuf.next</b> for m_src and m_dst in the <b>rte_crypto_sym_op</b> must be NULL.</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_DES_DOCSISBPI </i></b></dt> 
<dd>DES algorithm using modes required by DOCSIS Baseline Privacy Plus Spec. Chained mbufs are not supported in this mode, i.e. <b>rte_mbuf.next</b> for m_src and m_dst in the <b>rte_crypto_sym_op</b> must be NULL.</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SM4_ECB </i></b></dt> 
<dd>ShangMi 4 (SM4) algorithm in ECB mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SM4_CBC </i></b></dt> 
<dd>ShangMi 4 (SM4) algorithm in CBC mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SM4_CTR </i></b></dt> 
<dd>ShangMi 4 (SM4) algorithm in CTR mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SM4_OFB </i></b></dt> 
<dd>ShangMi 4 (SM4) algorithm in OFB mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SM4_CFB </i></b></dt> 
<dd>ShangMi 4 (SM4) algorithm in CFB mode</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_SM4_XTS </i></b></dt> 
<dd>ShangMi 4 (SM4) algorithm in XTS mode</dd>
</dl>
<p>Definition at line <b>120</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_cipher_operation</b></h3>
<p>Symmetric Cipher Direction</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_CIPHER_OP_ENCRYPT </i></b></dt> 
<dd>Encrypt cipher operation</dd> 
<dt><b><i>RTE_CRYPTO_CIPHER_OP_DECRYPT </i></b></dt> 
<dd>Decrypt cipher operation</dd>
</dl>
<p>Definition at line <b>186</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_auth_algorithm</b></h3>
<p>Symmetric Authentication / Hash Algorithms</p>

<p>Note, to avoid ABI breakage across releases</p>
<ul> <li>LIST_END should not be added to this enum</li> <li>the order of enums should not be changed</li> <li>new algorithms should only be added to the end</li>
</ul>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_AUTH_NULL </i></b></dt> 
<dd>NULL hash algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_AES_CBC_MAC </i></b></dt> 
<dd>AES-CBC-MAC algorithm. Only 128-bit keys are supported.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_AES_CMAC </i></b></dt> 
<dd>AES CMAC algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_AES_GMAC </i></b></dt> 
<dd>AES GMAC algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_AES_XCBC_MAC </i></b></dt> 
<dd>AES XCBC algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_KASUMI_F9 </i></b></dt> 
<dd>KASUMI algorithm in F9 mode.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_MD5 </i></b></dt> 
<dd>MD5 algorithm</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_MD5_HMAC </i></b></dt> 
<dd>HMAC using MD5 algorithm</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA1 </i></b></dt> 
<dd>160 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA1_HMAC </i></b></dt> 
<dd>HMAC using 160 bit SHA algorithm. HMAC-SHA-1-96 can be generated by setting digest_length to 12 bytes in auth/aead xforms.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA224 </i></b></dt> 
<dd>224 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA224_HMAC </i></b></dt> 
<dd>HMAC using 224 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA256 </i></b></dt> 
<dd>256 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA256_HMAC </i></b></dt> 
<dd>HMAC using 256 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA384 </i></b></dt> 
<dd>384 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA384_HMAC </i></b></dt> 
<dd>HMAC using 384 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA512 </i></b></dt> 
<dd>512 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA512_HMAC </i></b></dt> 
<dd>HMAC using 512 bit SHA algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SNOW3G_UIA2 </i></b></dt> 
<dd>SNOW 3G algorithm in UIA2 mode.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_ZUC_EIA3 </i></b></dt> 
<dd>ZUC algorithm in EIA3 mode</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_224 </i></b></dt> 
<dd>224 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_224_HMAC </i></b></dt> 
<dd>HMAC using 224 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_256 </i></b></dt> 
<dd>256 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_256_HMAC </i></b></dt> 
<dd>HMAC using 256 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_384 </i></b></dt> 
<dd>384 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_384_HMAC </i></b></dt> 
<dd>HMAC using 384 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_512 </i></b></dt> 
<dd>512 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHA3_512_HMAC </i></b></dt> 
<dd>HMAC using 512 bit SHA3 algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SM3 </i></b></dt> 
<dd>ShangMi 3 (SM3) algorithm</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHAKE_128 </i></b></dt> 
<dd>128 bit SHAKE algorithm.</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_SHAKE_256 </i></b></dt> 
<dd>256 bit SHAKE algorithm.</dd>
</dl>
<p>Definition at line <b>311</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_auth_operation</b></h3>
<p>Symmetric Authentication / Hash Operations</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_AUTH_OP_VERIFY </i></b></dt> 
<dd>Verify authentication digest</dd> 
<dt><b><i>RTE_CRYPTO_AUTH_OP_GENERATE </i></b></dt> 
<dd>Generate authentication digest</dd>
</dl>
<p>Definition at line <b>390</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_aead_algorithm</b></h3>
<p>Symmetric AEAD Algorithms</p>

<p>Note, to avoid ABI breakage across releases</p>
<ul> <li>LIST_END should not be added to this enum</li> <li>the order of enums should not be changed</li> <li>new algorithms should only be added to the end</li>
</ul>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_AEAD_AES_CCM </i></b></dt> 
<dd>AES algorithm in CCM mode.</dd> 
<dt><b><i>RTE_CRYPTO_AEAD_AES_GCM </i></b></dt> 
<dd>AES algorithm in GCM mode.</dd> 
<dt><b><i>RTE_CRYPTO_AEAD_CHACHA20_POLY1305 </i></b></dt> 
<dd>Chacha20 cipher with poly1305 authenticator</dd> 
<dt><b><i>RTE_CRYPTO_AEAD_SM4_GCM </i></b></dt> 
<dd>SM4 cipher in GCM mode</dd>
</dl>
<p>Definition at line <b>480</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_aead_operation</b></h3>
<p>Symmetric AEAD Operations</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_AEAD_OP_ENCRYPT </i></b></dt> 
<dd>Encrypt and generate digest</dd> 
<dt><b><i>RTE_CRYPTO_AEAD_OP_DECRYPT </i></b></dt> 
<dd>Verify digest and decrypt</dd>
</dl>
<p>Definition at line <b>492</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_sym_xform_type</b></h3>
<p>Crypto transformation types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CRYPTO_SYM_XFORM_NOT_SPECIFIED </i></b></dt> 
<dd>No xform specified</dd> 
<dt><b><i>RTE_CRYPTO_SYM_XFORM_AUTH </i></b></dt> 
<dd>Authentication xform</dd> 
<dt><b><i>RTE_CRYPTO_SYM_XFORM_CIPHER </i></b></dt> 
<dd>Cipher xform</dd> 
<dt><b><i>RTE_CRYPTO_SYM_XFORM_AEAD </i></b></dt> 
<dd>AEAD xform</dd>
</dl>
<p>Definition at line <b>564</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Function Documentation</h2> <h3>void __rte_crypto_sym_op_reset (struct <b>rte_crypto_sym_op</b> * op) [inline], [static]</h3>
<p>Reset the fields of a symmetric operation to their default values.</p>

<p><b>Parameters</b></p>
<p><i>op</i> The crypto operation to be reset.</p>
<p>Definition at line <b>887</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_sym_xform</b> * __rte_crypto_sym_op_sym_xforms_alloc (struct <b>rte_crypto_sym_op</b> * sym_op, void * priv_data, uint8_t nb_xforms) [inline], [static]</h3>
<p>Allocate space for symmetric crypto xforms in the private data space of the crypto operation. This also defaults the crypto xform type to RTE_CRYPTO_SYM_XFORM_NOT_SPECIFIED and configures the chaining of the xforms in the crypto operation</p>

<p><b>Returns</b></p> <ul> <li>On success returns pointer to first crypto xform in crypto operations chain</li> <li>On failure returns NULL</li>
</ul> <p>Definition at line <b>904</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>int __rte_crypto_sym_op_attach_sym_session (struct <b>rte_crypto_sym_op</b> * sym_op, void * sess) [inline], [static]</h3>
<p>Attach a session to a symmetric crypto operation</p>

<p><b>Parameters</b></p>
<p><i>sym_op</i> crypto operation
<br/>
<i>sess</i> cryptodev session</p>
<p>Definition at line <b>927</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>__rte_experimental int rte_crypto_mbuf_to_vec (const struct <b>rte_mbuf</b> * mb, uint32_t ofs, uint32_t len, struct <b>rte_crypto_vec</b> vec[], uint32_t num) [inline], [static]</h3>
<p>Converts portion of mbuf data into a vector representation. Each segment will be represented as a separate entry in <i>vec</i> array. Expects that provided <i>ofs</i> + <i>len</i> not to exceed mbuf's <i>pkt_len</i>.</p>
<p><b>Parameters</b></p>
<p><i>mb</i> Pointer to the <i></i><b>rte_mbuf</b><i></i><b> object.</b>
<br/>
<i>ofs</i> Offset within mbuf data to start with.
<br/>
<i>len</i> Length of data to represent.
<br/>
<i>vec</i> Pointer to an output array of IO vectors.
<br/>
<i>num</i> Size of an output array.</p>
<p><b>Returns</b></p> <ul> <li>number of successfully filled entries in <i>vec</i> array.</li> <li>negative number of elements in <i>vec</i> array required.</li>
</ul> <p>Definition at line <b>954</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Variable Documentation</h2> <h3>const char* rte_crypto_cipher_operation_strings[] [extern]</h3>
<p>Cipher operation name strings</p> <h3>const char* rte_crypto_auth_operation_strings[] [extern]</h3>
<p>Authentication operation name strings</p> <h3>const char* rte_crypto_aead_operation_strings[] [extern]</h3>
<p>Authentication operation name strings</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
