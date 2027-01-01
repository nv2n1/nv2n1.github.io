---
title: "rte_crypto_cipher_xform(3)"
name: "rte_crypto_cipher_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_cipher_xform/"
description: "rte_crypto_cipher_xform"
---

<p>rte_crypto_cipher_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_cipher_operation op enum rte_crypto_cipher_algorithm algo struct { const uint8_t * data uint16_t length } key struct { uint16_t offset uint16_t length } iv uint32_t dataunit_len</p><h2>Detailed Description</h2>
<p>Symmetric Cipher Setup Data.</p>

<p>This structure contains data relating to Cipher (Encryption and Decryption) use to create a session.</p>
<p>Definition at line <b>203</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_cipher_operation</b> op</h3>
<p>This parameter determines if the cipher operation is an encrypt or a decrypt operation. For the RC4 algorithm and the F8/CTR modes, only encrypt operations are valid.</p>
<p>Definition at line <b>204</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_cipher_algorithm</b> algo</h3>
<p>Cipher algorithm</p>
<p>Definition at line <b>209</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>const uint8_t* data</h3>
<p>pointer to key data</p>
<p>Definition at line <b>213</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint16_t length</h3>
<p>key length in bytes</p>

<p>Length of valid IV data.</p>

<ul> <li>For block ciphers in CBC or F8 mode, or for KASUMI in F8 mode, or for SNOW 3G in UEA2 mode, this is the length of the IV (which must be the same as the block length of the cipher).</li> <li>For block ciphers in CTR mode, this is the length of the counter (which must be the same as the block length of the cipher) or a 12-byte nonce (AES only)</li> <li>For CCM mode, this is the length of the nonce, which can be in the range 7 to 13 inclusive.</li>
</ul>
<p>Definition at line <b>214</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct { ... } key</h3>
<p>Cipher key</p>

<p>In case the PMD supports RTE_CRYPTODEV_FF_CIPHER_WRAPPED_KEY, the original key data provided may be wrapped(encrypted) using key wrap algorithm such as AES key wrap (rfc3394) and hence length of the key may increase beyond the PMD advertised supported key size. PMD shall validate the key length and report EMSGSIZE error while configuring the session and application can skip checking the capability key length in such cases.</p>

<p>For the RTE_CRYPTO_CIPHER_AES_F8 mode of operation, key.data will point to a concatenation of the AES encryption key followed by a keymask. As per RFC3711, the keymask should be padded with trailing bytes to match the length of the encryption key used.</p>

<p>Cipher key length is in bytes. For AES it can be 128 bits (16 bytes), 192 bits (24 bytes) or 256 bits (32 bytes).</p>

<p>For the RTE_CRYPTO_CIPHER_AES_F8 mode of operation, key.length should be set to the combined length of the encryption key and the keymask. Since the keymask and the encryption key are the same size, key.length should be set to 2 x the AES encryption key length.</p>

<p>For the AES-XTS mode of operation:</p>
<ul> <li>Two keys must be provided and key.length refers to total length of the two keys.</li> <li>key.data must point to the two keys concatenated together (key1 || key2).</li> <li>Each key can be either 128 bits (16 bytes) or 256 bits (32 bytes).</li> <li>Both keys must have the same size.</li>
</ul> <h3>uint16_t offset</h3>
<p>Starting point for Initialisation Vector or Counter, specified as number of bytes from start of crypto operation (<b>rte_crypto_op</b>).</p>

<ul> <li>For block ciphers in CBC or F8 mode, or for KASUMI in F8 mode, or for SNOW 3G in UEA2 mode, this is the Initialisation Vector (IV) value.</li> <li>For block ciphers in CTR mode, this is the counter.</li> <li>For CCM mode, the first byte is reserved, and the nonce should be written starting at &amp;iv[1] (to allow space for the implementation to write in the flags in the first byte). Note that a full 16 bytes should be allocated, even though the length field will have a value less than this. Note that the PMDs may modify the memory reserved (the first byte and the final padding)</li> <li>For AES-XTS, this is the 128bit tweak, i, from IEEE Std 1619-2007.</li>
</ul>
<p>For optimum performance, the data pointed to SHOULD be 8-byte aligned.</p>
<p>Definition at line <b>248</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct { ... } iv</h3>
<p>Initialisation vector parameters</p> <h3>uint32_t dataunit_len</h3>
<p>When RTE_CRYPTODEV_FF_CIPHER_MULTIPLE_DATA_UNITS is enabled, this is the data-unit length of the algorithm, otherwise or when the value is 0, use the operation length. The value should be in the range defined by the dataunit_set field in the cipher capability.</p>

<dl> 
<dt>•</dt> 
<dd>For AES-XTS it is the size of data-unit, from IEEE Std 1619-2007. For-each data-unit in the operation, the tweak (IV) value is assigned consecutively starting from the operation assigned IV.</dd>
</dl>
<p>Definition at line <b>291</b> of file <b>rte_crypto_sym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
