---
title: "Crypt::OpenSSL::RSA(3)"
name: "crypt-openssl-rsa"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-openssl-rsa/"
description: "Crypt::OpenSSL::RSA – RSA encoding and decoding, using the openSSL libraries"
---

<p>Crypt::OpenSSL::RSA – RSA encoding and decoding, using the openSSL libraries</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::OpenSSL::Random;
  use Crypt::OpenSSL::RSA;
  # not necessary if we have /dev/random:
  Crypt::OpenSSL::Random::random_seed($good_entropy);
  Crypt::OpenSSL::RSA-&gt;import_random_seed();
  $rsa_pub = Crypt::OpenSSL::RSA-&gt;new_public_key($key_string);
  $ciphertext = $rsa-&gt;encrypt($plaintext);
  $rsa_priv = Crypt::OpenSSL::RSA-&gt;new_private_key($key_string);
  $plaintext = $rsa-&gt;decrypt($ciphertext);
  $rsa = Crypt::OpenSSL::RSA-&gt;generate_key(1024); # or
  $rsa = Crypt::OpenSSL::RSA-&gt;generate_key(1024, $prime);
  print "private key is:\n", $rsa-&gt;get_private_key_string();
  print "public key (in PKCS1 format) is:\n",
        $rsa-&gt;get_public_key_string();
  print "public key (in X509 format) is:\n",
        $rsa-&gt;get_public_key_x509_string();
  $rsa_priv-&gt;use_md5_hash(); # insecure. use_sha256_hash or use_sha1_hash are the default
  $signature = $rsa_priv-&gt;sign($plaintext);
  print "Signed correctly\n" if ($rsa-&gt;verify($plaintext, $signature));</code></pre><h2>SECURITY</h2>
<p>Version 0.35 disabled PKCS#1 v1.5 padding entirely to mitigate the Marvin attack. However, the Marvin attack only affects PKCS#1 v1.5 <b>decryption</b> (padding oracle), not <b>signatures</b>. Version 0.38 re-enables use_pkcs1_padding() for use with sign() and verify(), while keeping it disabled for encrypt() and decrypt(). PKCS1_OAEP should be used for encryption and either PKCS1_PSS or PKCS1 can be used for signing.</p> <h2>DESCRIPTION</h2>
<p>&quot;Crypt::OpenSSL::RSA&quot; provides the ability to RSA encrypt strings which are somewhat shorter than the block size of a key. It also allows for decryption, signatures and signature verification.</p>
<p><i>NOTE</i>: Many of the methods in this package can croak, so use &quot;eval&quot;, or Error.pm's try/catch mechanism to capture errors. Also, while some methods from earlier versions of this package return true on success, this (never documented) behavior is no longer the case.</p> <h2>Class Methods</h2>
<dl> 
<dt>new_public_key</dt> 
<dd>Create a new &quot;Crypt::OpenSSL::RSA&quot; object by loading a public key in from a string containing either PEM or DER encoding of the PKCS#1 or X.509 representation of the key. <p>For PEM keys, the string should include the &quot;-----BEGIN...-----&quot; and &quot;-----END...-----&quot; lines. Both &quot;BEGIN RSA PUBLIC KEY&quot; (PKCS#1) and &quot;BEGIN PUBLIC KEY&quot; (X.509/SubjectPublicKeyInfo) formats are supported.</p> <p>DER-encoded keys (raw binary ASN.1) are also accepted and the format (PKCS#1 vs X.509) is auto-detected.</p> <p>The padding is set to PKCS1_OAEP, but can be changed with the &quot;use_xxx_padding&quot; methods.</p> <p>Note, PKCS1_OAEP can only be used for encryption. Call &quot;use_pkcs1_pss_padding&quot; or &quot;use_pkcs1_padding&quot; prior to signing operations.</p> </dd> 
<dt>new_private_key</dt> 
<dd>Create a new &quot;Crypt::OpenSSL::RSA&quot; object by loading a private key in from a string containing either PEM or DER encoding of the key. <p>For PEM keys, the string should include the &quot;-----BEGIN...-----&quot; and &quot;-----END...-----&quot; lines. The padding is set to PKCS1_OAEP, but can be changed with &quot;use_xxx_padding&quot;.</p> <p>DER-encoded keys (raw binary ASN.1) are also accepted.</p> <p>An optional parameter can be passed for passphrase-protected private keys:</p> </dd>
</dl> <dl> 
<dt>passphrase</dt> 
<dd>The passphrase which protects the private key. For PEM keys, this decrypts traditional encrypted PEM (&quot;DEK-Info&quot; header) and encrypted PKCS#8 PEM (&quot;BEGIN ENCRYPTED PRIVATE KEY&quot;). For DER keys, this decrypts encrypted PKCS#8 DER (&quot;EncryptedPrivateKeyInfo&quot; ASN.1 structure).</dd>
</dl> 
<dl> 
<dt>generate_key</dt> 
<dd>Create a new &quot;Crypt::OpenSSL::RSA&quot; object by constructing a private/public key pair. The first (mandatory) argument is the key size, while the second optional argument specifies the public exponent (the default public exponent is 65537). The padding is set to &quot;PKCS1_OAEP&quot;, but can be changed with use_xxx_padding methods.</dd> 
<dt>new_key_from_parameters</dt> 
<dd>Given Crypt::OpenSSL::Bignum objects for n, e, and optionally d, p, and q, where p and q are the prime factors of n, e is the public exponent and d is the private exponent, create a new Crypt::OpenSSL::RSA object using these values. If p and q are provided and d is undef, d is computed. Note that while p and q are not necessary for a private key, their presence will speed up computation. <p>An optional &quot;check =&gt; 1&quot; parameter can be passed after the key components to validate the key immediately after construction:</p>  <pre>  my $rsa = Crypt::OpenSSL::RSA-&gt;new_key_from_parameters(
      $n, $e, $d, $p, $q, check =&gt; 1
  );
    </pre> <p>When enabled, check_key() is called on the resulting key. If the key parameters are inconsistent (e.g. wrong CRT values, mismatched n/e/d/p/q), the constructor will croak instead of returning an object that fails at first use. The check is only performed on private keys; public-only keys (n and e only) are returned without validation.</p> </dd> 
<dt>import_random_seed</dt> 
<dd>Import a random seed from Crypt::OpenSSL::Random, since the OpenSSL libraries won't allow sharing of random structures across perl XS modules.</dd>
</dl> <h2>Instance Methods</h2>
<dl> 
<dt>DESTROY</dt> 
<dd>Clean up after ourselves. In particular, erase and free the memory occupied by the RSA key structure.</dd> 
<dt>get_public_key_string</dt> 
<dd>Return the Base64/DER-encoded PKCS1 representation of the public key. This string has header and footer lines:  <pre>  -----BEGIN RSA PUBLIC KEY------
  -----END RSA PUBLIC KEY------
    </pre> </dd> 
<dt>get_public_key_pkcs1_string</dt> 
<dd>Alias for &quot;get_public_key_string&quot;. Returns the same PKCS#1 &quot;RSAPublicKey&quot; PEM format (&quot;BEGIN RSA PUBLIC KEY&quot;). Provided for naming symmetry with the import method &quot;new_public_key&quot; (which auto-detects PKCS#1 vs X.509) and with &quot;get_public_key_x509_string&quot;.</dd> 
<dt>get_public_key_x509_string</dt> 
<dd>Return the Base64/DER-encoded representation of the &quot;subject public key&quot;, suitable for use in X509 certificates. This string has header and footer lines:  <pre>  -----BEGIN PUBLIC KEY------
  -----END PUBLIC KEY------
    </pre> <p>and is the format that is produced by running &quot;openssl rsa -pubout&quot;.</p> </dd> 
<dt>get_private_key_string</dt> 
<dd>Return the Base64/DER-encoded PKCS1 representation of the private key. This string has header and footer lines:  <pre>  -----BEGIN RSA PRIVATE KEY------
  -----END RSA PRIVATE KEY------
    </pre> <p>2 optional parameters can be passed for passphrase protected private key string:</p> </dd>
</dl> <dl> 
<dt>passphrase</dt> 
<dd>The passphrase which protects the private key.</dd> 
<dt>cipher name</dt> 
<dd>The cipher algorithm used to protect the private key. Default to 'des3'.</dd>
</dl> 
<dl> 
<dt>get_private_key_pkcs8_string</dt> 
<dd>Return the Base64/DER-encoded PKCS#8 representation of the private key. This string has header and footer lines:  <pre>  -----BEGIN PRIVATE KEY-----
  -----END PRIVATE KEY-----
    </pre> <p>This is the format produced by &quot;openssl pkey -outform PEM&quot;, and is the private-key counterpart of &quot;get_public_key_x509_string&quot;.</p> <p>Accepts the same optional passphrase and cipher-name parameters as &quot;get_private_key_string&quot;.</p> </dd> 
<dt>encrypt</dt> 
<dd>Encrypt a binary &quot;string&quot; using the public (portion of the) key.</dd> 
<dt>decrypt</dt> 
<dd>Decrypt a binary &quot;string&quot;. Croaks if the key is public only.</dd> 
<dt>private_encrypt</dt> 
<dd>Encrypt a binary &quot;string&quot; using the private key. Croaks if the key is public only. On OpenSSL 3.x, only &quot;use_no_padding&quot; and &quot;use_pkcs1_padding&quot; are supported; OAEP and PSS will croak.</dd> 
<dt>public_decrypt</dt> 
<dd>Decrypt a binary &quot;string&quot; using the public (portion of the) key. On OpenSSL 3.x, only &quot;use_no_padding&quot; and &quot;use_pkcs1_padding&quot; are supported; OAEP and PSS will croak.</dd> 
<dt>sign</dt> 
<dd>Sign a string using the secret (portion of the) key.</dd> 
<dt>verify</dt> 
<dd>Check the signature on a text.</dd>
</dl> <h2>Padding Methods</h2>
<p><b>use_pkcs1_padding</b> can be used for signature operations (sign() and verify()). PKCS#1 v1.5 encryption is disabled due to the Marvin attack. <b>use_pkcs1_pss_padding</b> is the recommended replacement for signatures. <b>use_pkcs1_oaep_padding</b> is used for encryption operations.</p>
<p>On OpenSSL 3.x, the appropriate padding is set for each operation unless <b>use_no_padding</b> or <b>use_pkcs1_padding</b> is called before the operation.</p>
<dl> 
<dt>use_no_padding</dt> 
<dd>Use raw RSA encryption. This mode should only be used to implement cryptographically sound padding modes in the application code. Encrypting user data directly with RSA is insecure.</dd> 
<dt>use_pkcs1_padding</dt> 
<dd>Use &quot;PKCS #1 v1.5&quot; padding for <b>signature operations only</b>. PKCS#1 v1.5 signatures (RSASSA-PKCS1-v1.5) are secure and widely required by protocols such as JWT RS256, ACME (RFC 8555), and SAML. <p><b>Note</b>: PKCS#1 v1.5 <b>encryption</b> is disabled because it is vulnerable to the Marvin Attack &lt;https://github.com/tomato42/marvin-toolkit/blob/master/README.md&gt; (a timing side-channel on decryption padding validation). Calling encrypt() or decrypt() with this padding will croak. Use use_pkcs1_oaep_padding() for encryption.</p> </dd> 
<dt>use_pkcs1_oaep_padding</dt> 
<dd>Use &quot;EME-OAEP&quot; padding as defined in PKCS #1 v2.0 with SHA-1, MGF1 and an empty encoding parameter. This mode of padding is recommended for all new applications. It is the default mode used by &quot;Crypt::OpenSSL::RSA&quot; but is only valid for encryption/decryption.</dd> 
<dt>use_pkcs1_pss_padding</dt> 
<dd>Use &quot;RSA-PSS&quot; padding as defined in PKCS#1 v2.1. In general, RSA-PSS should be used as a replacement for RSA-PKCS#1 v1.5. The module specifies the message digest being requested and the appropriate mgf1 setting and salt length for the digest. <p><b>Note</b>: RSA-PSS cannot be used for encryption/decryption and results in a fatal error. Call &quot;use_pkcs1_oaep_padding&quot; for encryption operations.</p> </dd> 
<dt>use_sslv23_padding</dt> 
<dd>Use &quot;PKCS #1 v1.5&quot; padding with an SSL-specific modification that denotes that the server is SSL3 capable. <p><b>Not available on OpenSSL 3.x or later.</b> Calling this method will croak with a descriptive error message suggesting alternatives. Use use_pkcs1_oaep_padding() for encryption or use_pkcs1_pss_padding() for signatures.</p> </dd>
</dl> <h2>Hash/Digest Methods</h2>
<dl> 
<dt>use_md5_hash</dt> 
<dd>Use the RFC 1321 MD5 hashing algorithm by Ron Rivest when signing and verifying messages. <p>Note that this is considered <b>insecure</b>.</p> </dd> 
<dt>use_sha1_hash</dt> 
<dd>Use the RFC 3174 Secure Hashing Algorithm (FIPS 180-1) when signing and verifying messages. This is the default, when use_sha256_hash is not available.</dd> 
<dt>use_sha224_hash, use_sha256_hash, use_sha384_hash, use_sha512_hash</dt> 
<dd>These FIPS 180-2 hash algorithms, for use when signing and verifying messages, are only available with newer openssl versions (&gt;= 0.9.8). <p>use_sha256_hash is the default hash mode when available.</p> </dd> 
<dt>use_ripemd160_hash</dt> 
<dd>Dobbertin, Bosselaers and Preneel's RIPEMD hashing algorithm when signing and verifying messages.</dd> 
<dt>use_whirlpool_hash</dt> 
<dd>Vincent Rijmen und Paulo S. L. M. Barreto ISO/IEC 10118-3:2004 WHIRLPOOL hashing algorithm when signing and verifying messages.</dd> 
<dt>size</dt> 
<dd>Returns the size, in bytes, of the key. All encrypted text will be of this size, and depending on the padding mode used, the length of the text to be encrypted should be:</dd>
</dl> <dl> 
<dt>pkcs1_oaep_padding</dt> 
<dd>at most 42 bytes less than this size.</dd> 
<dt>pkcs1_padding or sslv23_padding</dt> 
<dd>at most 11 bytes less than this size.</dd> 
<dt>no_padding</dt> 
<dd>exactly this size.</dd>
</dl> 
<dl> 
<dt>check_key</dt> 
<dd>This function validates the RSA key, returning a true value if the key is valid, and a false value otherwise. Croaks if the key is public only.</dd> 
<dt>get_key_parameters</dt> 
<dd>Return &quot;Crypt::OpenSSL::Bignum&quot; objects representing the values of &quot;n&quot;, &quot;e&quot;, &quot;d&quot;, &quot;p&quot;, &quot;q&quot;, &quot;d mod (p-1)&quot;, &quot;d mod (q-1)&quot;, and &quot;1/q mod p&quot;, where &quot;p&quot; and &quot;q&quot; are the prime factors of &quot;n&quot;, &quot;e&quot; is the public exponent and &quot;d&quot; is the private exponent. Some of these values may return as &quot;undef&quot;; only &quot;n&quot; and &quot;e&quot; will be defined for a public key. The &quot;Crypt::OpenSSL::Bignum&quot; module must be installed for this to work.</dd> 
<dt>is_private</dt> 
<dd>Return true if this is a private key, and false if it is public only.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ian Robertson, &quot;iroberts@cpan.org&quot;. For support, please email &quot;perl-openssl-users@lists.sourceforge.net&quot;.</p>  <h2>LICENSE</h2>
<p>Copyright (c) 2001-2011 Ian Robertson. Crypt::OpenSSL::RSA is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Crypt::OpenSSL::Random, Crypt::OpenSSL::Bignum, <b>rsa</b>(3), <b><a href="/docs/linux/man/3-rsa_new/">RSA_new</a></b>(3) &lt;http://man.he.net/?topic=RSA_new&amp;section=3&gt;, <b><a href="/docs/linux/man/3-rsa_public_encrypt/">RSA_public_encrypt</a></b>(3) &lt;http://man.he.net/?topic=RSA_public_encrypt&amp;section=3&gt;, <b><a href="/docs/linux/man/3-rsa_size/">RSA_size</a></b>(3) &lt;http://man.he.net/?topic=RSA_size&amp;section=3&gt;, <b><a href="/docs/linux/man/3-rsa_generate_key/">RSA_generate_key</a></b>(3) &lt;http://man.he.net/?topic=RSA_generate_key&amp;section=3&gt;, <b><a href="/docs/linux/man/3-rsa_check_key/">RSA_check_key</a></b>(3) &lt;http://man.he.net/?topic=RSA_check_key&amp;section=3&gt;</p>
