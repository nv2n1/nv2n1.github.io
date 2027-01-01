---
title: "aes(3)"
name: "aes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aes/"
description: "aes – Implementation of the AES block cipher"
---

<p>aes – Implementation of the AES block cipher</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require aes ?1.2.2?</p><p>::aes::aes ?-mode [ecb|cbc]? ?-dir [encrypt|decrypt]? -key keydata ?-iv vector? ?-hex? ?-out channel? ?-chunksize size? [ -in channel | ?--? data ]</p><p>::aes::Init mode keydata iv</p><p>::aes::Encrypt Key data</p><p>::aes::Decrypt Key data</p><p>::aes::Reset Key iv</p><p>::aes::Final Key</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation in Tcl of the Advanced Encryption Standard (AES) as published by the U.S. National Institute of Standards and Technology [1]. AES is a 128-bit block cipher with a variable key size of 128, 192 or 256 bits. This implementation supports ECB and CBC modes.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::aes::aes</b> ?<i>-mode [ecb|cbc]</i>? ?<i>-dir [encrypt|decrypt]</i>? <i>-key keydata</i> ?<i>-iv vector</i>? ?<i>-hex</i>? ?<i>-out channel</i>? ?<i>-chunksize size</i>? [ <i>-in channel</i> | ?<b>--</b>? <i>data</i> ]</dt> 
<dd>Perform the <b>aes</b> algorithm on either the data provided by the argument or on the data read from the <i>-in</i> channel. If an <i>-out</i> channel is given then the result will be written to this channel. <p>The <i>-key</i> option must be given. This parameter takes a binary string of either 16, 24 or 32 bytes in length and is used to generate the key schedule.</p> <p>The <i>-mode</i> and <i>-dir</i> options are optional and default to cbc mode and encrypt respectively. The initialization vector <i>-iv</i> takes a 16 byte binary argument which defaults to all zeros. See <b>MODES OF OPERATION</b> for more about available modes and their uses.</p> <p>AES is a 128-bit block cipher. This means that the data must be provided in units that are a multiple of 16 bytes.</p> </dd>
</dl> <h2>PROGRAMMING INTERFACE</h2>
<p>Internal state is maintained in an opaque structure that is returned from the <b>Init</b> function. In ECB mode the state is not affected by the input but for CBC mode some input dependent state is maintained and may be reset by calling the <b>Reset</b> function with a new initialization vector value.</p>
<dl> 
<dt><b>::aes::Init</b> <i>mode</i> <i>keydata</i> <i>iv</i></dt> 
<dd>Construct a new AES key schedule using the specified key data and the given initialization vector. The initialization vector is not used with ECB mode but is important for CBC mode. See <b>MODES OF OPERATION</b> for details about cipher modes.</dd> 
<dt><b>::aes::Encrypt</b> <i>Key</i> <i>data</i></dt> 
<dd>Use a prepared key acquired by calling <b>Init</b> to encrypt the provided data. The data argument should be a binary array that is a multiple of the AES block size of 16 bytes. The result is a binary array the same size as the input of encrypted data.</dd> 
<dt><b>::aes::Decrypt</b> <i>Key</i> <i>data</i></dt> 
<dd>Decipher data using the key. Note that the same key may be used to encrypt and decrypt data provided that the initialization vector is reset appropriately for CBC mode.</dd> 
<dt><b>::aes::Reset</b> <i>Key</i> <i>iv</i></dt> 
<dd>Reset the initialization vector. This permits the programmer to re-use a key and avoid the cost of re-generating the key schedule where the same key data is being used multiple times.</dd> 
<dt><b>::aes::Final</b> <i>Key</i></dt> 
<dd>This should be called to clean up resources associated with <i>Key</i>. Once this function has been called the key may not be used again.</dd>
</dl> <h2>MODES OF OPERATION</h2>
<dl> 
<dt>Electronic Code Book (ECB)</dt> 
<dd>ECB is the basic mode of all block ciphers. Each block is encrypted independently and so identical plain text will produce identical output when encrypted with the same key. Any encryption errors will only affect a single block however this is vulnerable to known plaintext attacks.</dd> 
<dt>Cipher Block Chaining (CBC)</dt> 
<dd>CBC mode uses the output of the last block encryption to affect the current block. An initialization vector of the same size as the cipher block size is used to handle the first block. The initialization vector should be chosen randomly and transmitted as the first block of the output. Errors in encryption affect the current block and the next block after which the cipher will correct itself. CBC is the most commonly used mode in software encryption. This is the default mode of operation for this module.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% set nil_block [string repeat \\0 16]
% aes::aes -hex -mode cbc -dir encrypt -key $nil_block $nil_block
66e94bd4ef8a2c3b884cfa59ca342b2e
</pre> <pre>set Key [aes::Init cbc $sixteen_bytes_key_data $sixteen_byte_iv]
append ciphertext [aes::Encrypt $Key $plaintext]
append ciphertext [aes::Encrypt $Key $additional_plaintext]
aes::Final $Key
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>&quot;Advanced Encryption Standard&quot;, Federal Information Processing Standards Publication 197, 2001 (<i>http://csrc.nist.gov/publications/fips/fips197/fips-197.pdf</i>)</dd>
</dl> <h2>AUTHORS</h2>
<p>Thorsten Schloermann, Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>aes</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>blowfish(3tcl), des(3tcl), md5(3tcl), sha1(3tcl)</p> <h2>KEYWORDS</h2>
<p>aes, block cipher, data integrity, encryption, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2005, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
Copyright (c) 2012-2014, Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
