---
title: "rte_crypto_sym_op(3)"
name: "rte_crypto_sym_op"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_sym_op/"
description: "rte_crypto_sym_op"
---

<p>rte_crypto_sym_op</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mbuf * m_src struct rte_mbuf * m_dst</p><h2>Detailed Description</h2>
<p>Symmetric Cryptographic Operation.</p>

<p>This structure contains data relating to performing symmetric cryptographic processing on a referenced mbuf data buffer.</p>

<p>When a symmetric crypto operation is enqueued with the device for processing it must have a valid <i></i><b>rte_mbuf</b><i></i><b> structure attached, via m_src parameter, which contains the source data which the crypto operation is to be performed on. While the mbuf is in use by a crypto operation no part of the mbuf should be changed by the application as the device may read or write to any part of the mbuf. In the case of hardware crypto devices some or all of the mbuf may be DMAed in and out of the device, so writing over the original data, though only the part specified by the </b><b>rte_crypto_sym_op</b><b> for transformation will be changed. Out-of-place (OOP) operation, where the source mbuf is different to the destination mbuf, is a special case. Data will be copied from m_src to m_dst. The part copied includes all the parts of the source mbuf that will be operated on, based on the cipher.data.offset+cipher.data.length and auth.data.offset+auth.data.length values in the </b><b>rte_crypto_sym_op</b><b>. The part indicated by the cipher parameters will be transformed, any extra data around this indicated by the auth parameters will be copied unchanged from source to destination mbuf. Also in OOP operation the cipher.data.offset and auth.data.offset apply to both source and destination mbufs. As these offsets are relative to the data_off parameter in each mbuf this can result in the data written to the destination buffer being at a different alignment, relative to buffer start, to the data in the source buffer.</b></p>
<p>Definition at line <b>628</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mbuf</b>* m_src</h3>
<p>source mbuf</p>
<p>Definition at line <b>629</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_mbuf</b>* m_dst</h3>
<p>destination mbuf</p>
<p>Definition at line <b>630</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>void* session</h3>
<p>Handle for the initialised crypto/security session context</p>
<p>Definition at line <b>633</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_sym_xform</b>* xform</h3>
<p>Session-less API crypto operation parameters</p>
<p>Definition at line <b>635</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint32_t offset</h3>
<p>Starting point for AEAD processing, specified as number of bytes from start of packet in source buffer.</p>

<p>Starting point for cipher processing, specified as number of bytes from start of data in the source buffer. The result of the cipher operation will be written back into the output buffer starting at this location.</p>

<p><b>Note</b></p>
<p>For SNOW 3G @ RTE_CRYPTO_CIPHER_SNOW3G_UEA2, KASUMI @ RTE_CRYPTO_CIPHER_KASUMI_F8 and ZUC @ RTE_CRYPTO_CIPHER_ZUC_EEA3, this field should be in bits. For digest-encrypted cases this must be an 8-bit multiple.</p>
<p>Starting point for hash processing, specified as number of bytes from start of packet in source buffer.</p>

<p><b>Note</b></p>
<p>For SNOW 3G @ RTE_CRYPTO_AUTH_SNOW3G_UIA2, KASUMI @ RTE_CRYPTO_AUTH_KASUMI_F9 and ZUC @ RTE_CRYPTO_AUTH_ZUC_EIA3, this field should be in bits. For digest-encrypted cases this must be an 8-bit multiple.</p>
<p>For KASUMI @ RTE_CRYPTO_AUTH_KASUMI_F9, this offset should be such that data to authenticate starts at COUNT.</p>

<p>For DOCSIS security protocol, this offset is the DOCSIS header length and, therefore, also the CRC offset i.e. the number of bytes into the packet at which CRC calculation should begin.</p> <p>Definition at line <b>642</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint32_t length</h3>
<p>The message length, in bytes, of the source buffer on which the cryptographic operation will be computed.</p>

<p>The message length, in bytes, of the source buffer on which the cryptographic operation will be computed. This is also the same as the result length. For block ciphers, this must be a multiple of the block size, or for the AES-XTS a multiple of the data-unit length as described in xform.</p>

<p><b>Note</b></p>
<p>For SNOW 3G @ RTE_CRYPTO_AUTH_SNOW3G_UEA2, KASUMI @ RTE_CRYPTO_CIPHER_KASUMI_F8 and ZUC @ RTE_CRYPTO_CIPHER_ZUC_EEA3, this field should be in bits. For digest-encrypted cases this must be an 8-bit multiple.</p>
<p>The message length, in bytes, of the source buffer that the hash will be computed on.</p>

<p><b>Note</b></p>
<p>For SNOW 3G @ RTE_CRYPTO_AUTH_SNOW3G_UIA2, KASUMI @ RTE_CRYPTO_AUTH_KASUMI_F9 and ZUC @ RTE_CRYPTO_AUTH_ZUC_EIA3, this field should be in bits. For digest-encrypted cases this must be an 8-bit multiple.</p>
<p>For KASUMI @ RTE_CRYPTO_AUTH_KASUMI_F9, the length should include the COUNT, FRESH, message, direction bit and padding (to be multiple of 8 bits).</p>

<p>For DOCSIS security protocol, this is the CRC length i.e. the number of bytes in the packet over which the CRC should be calculated</p> <p>Definition at line <b>647</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct { ... } data</h3>
<p>Data offsets and length for AEAD</p> <h3>uint8_t* data</h3>
<p>This points to the location where the digest result should be inserted (in the case of digest generation) or where the purported digest exists (in the case of digest verification).</p>

<p>At session creation time, the client specified the digest result length with the digest_length member of the <b>rte_crypto_auth_xform</b> structure. For physical crypto devices the caller must allocate at least digest_length of physically contiguous memory at this location.</p>

<p>For digest generation, the digest result will overwrite any data at this location.</p>

<p><b>Note</b></p>
<p>For GCM (<b>RTE_CRYPTO_AEAD_AES_GCM</b>), for &quot;digest result&quot; read &quot;authentication tag T&quot;.</p>
<p>Pointer to Additional Authenticated Data (AAD) needed for authenticated cipher mechanisms (CCM and GCM)</p>

<p>Specifically for CCM (<b>RTE_CRYPTO_AEAD_AES_CCM</b>), the caller should setup this field as follows:</p>

<ul> <li>the additional authentication data itself should be written starting at an offset of 18 bytes into the array, leaving room for the first block (16 bytes) and the length encoding in the first two bytes of the second block.</li> <li>Note that PMDs may modify the memory reserved (first 18 bytes and the final padding).</li>
</ul>
<p>Finally, for GCM (<b>RTE_CRYPTO_AEAD_AES_GCM</b>), the caller should setup this field as follows:</p>

<p>This points to the location where the digest result should be inserted (in the case of digest generation) or where the purported digest exists (in the case of digest verification).</p>

<p>At session creation time, the client specified the digest result length with the digest_length member of the <b>rte_crypto_auth_xform</b> structure. For physical crypto devices the caller must allocate at least digest_length of physically contiguous memory at this location.</p>

<p>For digest generation, the digest result will overwrite any data at this location.</p>

<p><b>Note</b></p>
<p>Digest-encrypted case. Digest can be generated, appended to the end of raw data and encrypted together using chained digest generation (<b>RTE_CRYPTO_AUTH_OP_GENERATE</b>) and encryption (<b>RTE_CRYPTO_CIPHER_OP_ENCRYPT</b>) xforms. Similarly, authentication of the raw data against appended, decrypted digest, can be performed using decryption (<b>RTE_CRYPTO_CIPHER_OP_DECRYPT</b>) and digest verification (<b>RTE_CRYPTO_AUTH_OP_VERIFY</b>) chained xforms. To perform those operations, a few additional conditions must be met:</p><ul> <li>caller must allocate at least digest_length of memory at the end of source and (in case of out-of-place operations) destination buffer; those buffers can be linear or split using scatter-gather lists,</li> <li>digest data pointer must point to the end of source or (in case of out-of-place operations) destination data, which is pointer to the data buffer + auth.data.offset + auth.data.length,</li> <li>cipher.data.offset + cipher.data.length must be greater than auth.data.offset + auth.data.length and is typically equal to auth.data.offset + auth.data.length + digest_length.</li> <li>for wireless algorithms, i.e. SNOW 3G, KASUMI and ZUC, as the cipher.data.length, cipher.data.offset, auth.data.length and auth.data.offset are in bits, they must be 8-bit multiples.</li>
</ul> <p>Note, that for security reasons, it is PMDs' responsibility to not leave an unencrypted digest in any buffer after performing auth-cipher operations.</p>
<p>Definition at line <b>654</b> of file <b>rte_crypto_sym.h</b>.</p> <h3><b>rte_iova_t</b> phys_addr</h3>
<p>Physical address of digest</p>

<p>physical address</p>
<p>Definition at line <b>674</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct { ... } digest</h3>
<p>Digest parameters</p> <h3>struct { ... } aad</h3>
<p>Additional authentication parameters</p> <h3>struct { ... } data</h3>
<p>Data offsets and length for ciphering</p> <h3>struct { ... } data</h3>
<p>Data offsets and length for authentication</p> <h3>struct { ... } digest</h3>
<p>Digest parameters</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
