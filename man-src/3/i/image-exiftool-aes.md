---
title: "Image::ExifTool::AES(3)"
name: "image-exiftool-aes"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-aes/"
description: "Image::ExifTool::AES – AES encryption with cipher-block chaining"
---

<p>Image::ExifTool::AES – AES encryption with cipher-block chaining</p> <h2>SYNOPSIS</h2>
<pre><code>  use Image::ExifTool::AES qw(Crypt);
  $err = Crypt(\$plaintext, $key, 1);   # encryption
  $err = Crypt(\$ciphertext, $key);     # decryption</code></pre><h2>DESCRIPTION</h2>
<p>This module contains an implementation of the AES encryption/decryption algorithms with cipher-block chaining (CBC) and RFC 2898 PKCS #5 padding. This is the AESV2 and AESV3 encryption mode used in PDF documents.</p> <h2>EXPORTS</h2>
<p>Exports nothing by default, but &quot;Crypt&quot; may be exported.</p> <h2>METHODS</h2> <h3>Crypt</h3>
<p>Implement AES encryption/decryption with cipher-block chaining.</p>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Scalar reference for data to encrypt/decrypt. <p>1) Encryption key string (must have length 16, 24 or 32).</p> <p>2) [optional] Encrypt flag (false to decrypt).</p> <p>3) [optional] Flag to avoid removing padding after decrypting, or to avoid adding 16 bytes of padding before encrypting when data length is already a multiple of 16 bytes.</p> </dd> 
<dt>Returns:</dt> 
<dd>On success, the return value is undefined and the data is encrypted or decrypted as specified. Otherwise returns an error string and the data is left in an indeterminate state.</dd> 
<dt>Notes:</dt> 
<dd>The length of the encryption key dictates the AES mode, with lengths of 16, 24 and 32 bytes resulting in AES-128, AES-192 and AES-256. <p>When encrypting, the input data may be any length and will be padded to an even 16-byte block size using the specified padding technique. If the encrypt flag has length 16, it is used as the initialization vector for the cipher-block chaining, otherwise a random IV is generated. Upon successful return the data will be encrypted, with the first 16 bytes of the data being the CBC IV.</p> <p>When decrypting, the input data begins with the 16-byte CBC initialization vector.</p> </dd>
</dl> <h2>BUGS</h2>
<p>This code is blindingly slow. But in truth, slowing down processing is the main purpose of encryption, so this really can't be considered a bug.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>REFERENCES</h2>
<dl> 
<dt>&lt;http://www.hoozi.com/Articles/AESEncryption.htm&gt;</dt> 
 
<dt>&lt;http://www.csrc.nist.gov/publications/fips/fips197/fips-197.pdf&gt;</dt> 
 
<dt>&lt;http://www.faqs.org/rfcs/rfc3602.html&gt;</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
