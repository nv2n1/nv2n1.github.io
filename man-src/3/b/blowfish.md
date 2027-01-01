---
title: "blowfish(3)"
name: "blowfish"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blowfish/"
description: "blowfish – Implementation of the Blowfish block cipher"
---

<p>blowfish – Implementation of the Blowfish block cipher</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require blowfish ?1.0.6?</p><p>::blowfish::blowfish ?-mode [ecb|cbc]? ?-dir [encrypt|decrypt]? -key keydata ?-iv vector? ?-out channel? ?-chunksize size? ?-pad padchar? [ -in channel | ?--? data ]</p><p>::blowfish::Init mode keydata iv</p><p>::blowfish::Encrypt Key data</p><p>::blowfish::Decrypt Key data</p><p>::blowfish::Reset Key iv</p><p>::blowfish::Final Key</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package is an implementation in Tcl of the Blowfish algorithm developed by Bruce Schneier [1]. Blowfish is a 64-bit block cipher designed to operate quickly on 32 bit architectures and accepting a variable key length. This implementation supports ECB and CBC mode blowfish encryption.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::blowfish::blowfish</b> ?<i>-mode [ecb|cbc]</i>? ?<i>-dir [encrypt|decrypt]</i>? <i>-key keydata</i> ?<i>-iv vector</i>? ?<i>-out channel</i>? ?<i>-chunksize size</i>? ?<i>-pad padchar</i>? [ <i>-in channel</i> | ?<i>--</i>? <i>data</i> ]</dt> 
<dd>Perform the <b>blowfish</b> algorithm on either the data provided by the argument or on the data read from the <i>-in</i> channel. If an <i>-out</i> channel is given then the result will be written to this channel. <p>The <i>-key</i> option must be given. This parameter takes a binary string of variable length and is used to generate the <b>blowfish</b> key schedule. You should be aware that creating a key schedule is quite an expensive operation in blowfish so it is worth reusing the key where possible. See <b>Reset</b>.</p> <p>The <i>-mode</i> and <i>-dir</i> options are optional and default to cbc mode and encrypt respectively. The initialization vector <i>-iv</i> takes an 8 byte binary argument which defaults to 8 zeros. See <b>MODES OF OPERATION</b> for more about available modes and their uses.</p> <p>Blowfish is a 64-bit block cipher. This means that the data must be provided in units that are a multiple of 8 bytes. The <b>blowfish</b> command will by default add nul characters to pad the input data to a multiple of 8 bytes if necessary. The programming api commands will never add padding and instead will raise an error if the input is not a multiple of the block size. The <i>-pad</i> option can be used to change the padding character or to disable padding if the empty string is provided as the argument.</p> </dd>
</dl> <h2>PROGRAMMING INTERFACE</h2>
<dl> 
<dt><b>::blowfish::Init</b> <i>mode</i> <i>keydata</i> <i>iv</i></dt> 
<dd>Construct a new blowfish key schedule using the specified key data and the given initialization vector. The initialization vector is not used with ECB mode but is important for CBC mode. See <b>MODES OF OPERATION</b> for details about cipher modes.</dd> 
<dt><b>::blowfish::Encrypt</b> <i>Key</i> <i>data</i></dt> 
<dd>Use a prepared key acquired by calling <b>Init</b> to encrypt the provided data. The data argument should be a binary array that is a multiple of the block size of 8 bytes. The result is a binary array the same size as the input of encrypted data.</dd> 
<dt><b>::blowfish::Decrypt</b> <i>Key</i> <i>data</i></dt> 
<dd>Decipher data using the key. Note that the same key may be used to encrypt and decrypt data provided that the initialization vector is reset appropriately for CBC mode.</dd> 
<dt><b>::blowfish::Reset</b> <i>Key</i> <i>iv</i></dt> 
<dd>Reset the initialization vector. This permits the programmer to re-use a key and avoid the cost of re-generating the key schedule where the same key data is being used multiple times.</dd> 
<dt><b>::blowfish::Final</b> <i>Key</i></dt> 
<dd>This should be called to clean up resources associated with <i>Key</i>. Once this function has been called the key may not be used again.</dd>
</dl> <h2>MODES OF OPERATION</h2>
<dl> 
<dt>Electronic Code Book (ECB)</dt> 
<dd>ECB is the basic mode of all block ciphers. Each block is encrypted independently and so identical plain text will produce identical output when encrypted with the same key. Any encryption errors will only affect a single block however this is vulnerable to known plaintext attacks.</dd> 
<dt>Cipher Block Chaining (CBC)</dt> 
<dd>CBC mode uses the output of the last block encryption to affect the current block. An initialization vector of the same size as the cipher block size is used to handle the first block. The initialization vector should be chosen randomly and transmitted as the first block of the output. Errors in encryption affect the current block and the next block after which the cipher will correct itself. CBC is the most commonly used mode in software encryption.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% blowfish::blowfish -hex -mode ecb -dir encrypt -key secret01 &quot;hello, world!&quot;
d0d8f27e7a374b9e2dbd9938dd04195a
</pre> <pre> set Key [blowfish::Init cbc $eight_bytes_key_data $eight_byte_iv]
 append ciphertext [blowfish::Encrypt $Key $plaintext]
 append ciphertext [blowfish::Encrypt $Key $additional_plaintext]
 blowfish::Final $Key
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>Schneier, B. &quot;Applied Cryptography, 2nd edition&quot;, 1996, ISBN 0-471-11709-9, pub. John Wiley &amp; Sons.</dd>
</dl> <h2>AUTHORS</h2>
<p>Frank Pilhofer, Pat Thoyts</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>blowfish</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>3des, des, rc4</p> <h2>KEYWORDS</h2>
<p>block cipher, blowfish, cryptography, encryption, security</p> <h2>CATEGORY</h2>
<p>Hashes, checksums, and encryption</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003, Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
