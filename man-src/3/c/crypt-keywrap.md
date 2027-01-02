---
title: "Crypt::KeyWrap(3)"
name: "crypt-keywrap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-keywrap/"
description: "Crypt::KeyWrap – Key management/wrapping algorithms defined in RFC7518 (JWA)"
---

<p>Crypt::KeyWrap – Key management/wrapping algorithms defined in RFC7518 (JWA)</p> <h2>SYNOPSIS</h2>
<pre><code>   # A192KW wrapping
   use Crypt::KeyWrap qw(aes_key_wrap);
   my $kek     = pack("H*", "5840df6e29b02af1ab493b705bf16ea1ae8338f4dcc176a8"); # key encryption key
   my $cek     = pack("H*", "c37b7e6492584340bed12207808941155068f738"); # content encryption key
   my $enc_cek = aes_key_wrap($kek, $pt_data); # encrypted content encryption key
   # A192KW unwrapping
   use Crypt::KeyWrap qw(aes_key_unwrap);
   my $kek     = pack("H*", "5840df6e29b02af1ab493b705bf16ea1ae8338f4dcc176a8");
   my $enc_cek = pack("H*", "138bdeaa9b8fa7fc61f97742e72248ee5ae6ae5360d1ae6a5f54f373fa543b6a");
   my $cek     = aes_key_unwrap($kek, $enc_cek);</code></pre><h2>DESCRIPTION</h2>
<p>Implements key management algorithms defined in &lt;https://tools.ietf.org/html/rfc7518&gt;.</p>
<p>These functions are the low-level primitives that Crypt::JWT dispatches to when handling JWE &quot;alg&quot; values. If you are building or consuming JWE tokens, use Crypt::JWT instead - it covers algorithm selection, header handling, and serialization on top of these wrappers.</p>
<p>BEWARE: experimental, interface of this module might change!</p>
<p>Supported algorithms (all defined in RFC7518):</p>

<pre> A128KW                 see: aes_key_wrap() + aes_key_unwrap()
 A192KW                 see: aes_key_wrap() + aes_key_unwrap()
 A256KW                 see: aes_key_wrap() + aes_key_unwrap()
 A128GCMKW              see: gcm_key_wrap() + gcm_key_unwrap()
 A192GCMKW              see: gcm_key_wrap() + gcm_key_unwrap()
 A256GCMKW              see: gcm_key_wrap() + gcm_key_unwrap()
 PBES2-HS256+A128KW     see: pbes2_key_wrap() + pbes2_key_unwrap()
 PBES2-HS384+A192KW     see: pbes2_key_wrap() + pbes2_key_unwrap()
 PBES2-HS512+A256KW     see: pbes2_key_wrap() + pbes2_key_unwrap()
 RSA-OAEP               see: rsa_key_wrap() + rsa_key_unwrap()
 RSA-OAEP-256           see: rsa_key_wrap() + rsa_key_unwrap()
 RSA1_5                 see: rsa_key_wrap() + rsa_key_unwrap()
 ECDH-ES+A128KW         see: ecdhaes_key_wrap() + ecdhaes_key_unwrap()
 ECDH-ES+A192KW         see: ecdhaes_key_wrap() + ecdhaes_key_unwrap()
 ECDH-ES+A256KW         see: ecdhaes_key_wrap() + ecdhaes_key_unwrap()
 ECDH-ES                see: ecdh_key_wrap() + ecdh_key_unwrap()
</pre> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::KeyWrap qw(aes_key_wrap gcm_key_wrap pbes2_key_wrap);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::KeyWrap ':all';
</pre> <h2>FUNCTIONS</h2> <h3>aes_key_wrap</h3>
<p>AES Key Wrap. Implements &quot;A128KW&quot;, &quot;A192KW&quot;, &quot;A256KW&quot; from RFC 7518 section 4.4 (&lt;https://tools.ietf.org/html/rfc7518#section-4.4&gt;) and the underlying RFC 3394 (&lt;https://tools.ietf.org/html/rfc3394&gt;) and RFC 5649 (&lt;https://tools.ietf.org/html/rfc5649&gt;) constructions. Also compatible with NIST SP 800-38F (KW, KWP, and TDEA/DES_EDE-based TKW).</p>

<pre>   $enc_cek = aes_key_wrap($kek, $cek);
   # or
   $enc_cek = aes_key_wrap($kek, $cek, $cipher, $padding, $inverse);
   # params:
   #  $kek     .. key encryption key (16 bytes for AES128, 24 for AES192, 32 for AES256)
   #  $cek     .. content encryption key
   # optional params:
   #  $cipher  .. 'AES' (default) or 'DES_EDE'
   #  $padding .. 1 (default) -&gt; KWP (RFC 5649): always uses the alternate
   #              IV (A65959A6 || msg-len) and pads $cek to a multiple of 8
   #              (relevant for AES only)
   #              0 -&gt; KW (RFC 3394): uses the standard all-A6 IV; $cek must
   #              already be a multiple of 8 (AES) or 4 (DES_EDE)
   #  $inverse .. 0 (default) or 1 - use cipher in inverse mode as defined by SP 800-38F
</pre>
<p>$enc_cek, $cek, and $kek are binary octets.</p>
<p><b>Since: 0.038</b> KW (&quot;$padding=0&quot;) and KWP (&quot;$padding=1&quot;) are strictly separated; KWP always emits the alternate IV even for already-aligned input. JWE callers (A*KW, PBES2-*+A*KW, ECDH-ES+A*KW) all use &quot;$padding=0&quot; per RFC 7518.</p> <h3>aes_key_unwrap</h3>
<p>AES Key Unwrap. Inverse of &quot;aes_key_wrap&quot;; implements &quot;A128KW&quot;, &quot;A192KW&quot;, &quot;A256KW&quot; from RFC 7518 section 4.4 (&lt;https://tools.ietf.org/html/rfc7518#section-4.4&gt;).</p>

<pre>   $cek = aes_key_unwrap($kek, $enc_cek);
   # or
   $cek = aes_key_unwrap($kek, $enc_cek, $cipher, $padding, $inverse);
   # params:
   #  $kek     .. key encryption key (16 bytes for AES128, 24 for AES192, 32 for AES256)
   #  $enc_cek .. encrypted content encryption key
   # optional params:
   #  $cipher  .. 'AES' (default) or 'DES_EDE'
   #  $padding .. 1 (default) -&gt; KWP (RFC 5649): expects the alternate IV
   #              (A65959A6 || msg-len) and strips zero padding
   #              (relevant for AES only)
   #              0 -&gt; KW (RFC 3394): expects the standard all-A6 IV
   #  $inverse .. 0 (default) or 1 - use cipher in inverse mode as defined by SP 800-38F
</pre>
<p>$enc_cek, $cek, and $kek are binary octets.</p>
<p><b>Since: 0.038</b> The two modes are strict and reject the other mode's IV form. Croaks with &quot;aes_key_unwrap: ct too short&quot; or &quot;ct length not a multiple of $blck&quot; on malformed input lengths.</p> <h3>gcm_key_wrap</h3>
<p>AES GCM key wrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.7&gt; (implements algorithms &quot;A128GCMKW&quot;, &quot;A192GCMKW&quot;, &quot;A256GCMKW&quot;).</p>

<pre>   ($enc_cek, $tag, $iv) = gcm_key_wrap($kek, $cek);
   #or
   ($enc_cek, $tag, $iv) = gcm_key_wrap($kek, $cek, $aad);
   #or
   ($enc_cek, $tag, $iv) = gcm_key_wrap($kek, $cek, $aad, $cipher, $iv);
   # params:
   #  $kek     .. key encryption key (16bytes for AES128, 24 for AES192, 32 for AES256)
   #  $cek     .. content encryption key
   # optional params:
   #  $aad     .. additional authenticated data, default: '' (empty string)
   #  $cipher  .. cipher to be used by GCM, default: 'AES'
   #  $iv      .. initialization vector (if not defined a random IV is generated)
</pre>
<p>Values $enc_cek, $cek, $aad, $iv, $tag and $kek are binary octets.</p> <h3>gcm_key_unwrap</h3>
<p>AES GCM key unwrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.7&gt; (implements algorithms &quot;A128GCMKW&quot;, &quot;A192GCMKW&quot;, &quot;A256GCMKW&quot;).</p>

<pre>   $cek = gcm_key_unwrap($kek, $enc_cek, $tag, $iv);
   # or
   $cek = gcm_key_unwrap($kek, $enc_cek, $tag, $iv, $aad);
   # or
   $cek = gcm_key_unwrap($kek, $enc_cek, $tag, $iv, $aad, $cipher);
   # params:
   #  $kek     .. key encryption key (16bytes for AES128, 24 for AES192, 32 for AES256)
   #  $enc_cek .. encrypted content encryption key
   #  $tag     .. GCM's tag
   #  $iv      .. initialization vector
   # optional params:
   #  $aad     .. additional authenticated data, default: '' (empty string)
   #  $cipher  .. cipher to be used by GCM, default: 'AES'
</pre>
<p>Values $enc_cek, $cek, $aad, $iv, $tag and $kek are binary octets.</p> <h3>pbes2_key_wrap</h3>
<p>PBES2 key wrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.8&gt; (implements algorithms &quot;PBES2-HS256+A128KW&quot;, &quot;PBES2-HS384+A192KW&quot;, &quot;PBES2-HS512+A256KW&quot;).</p>

<pre>   $enc_cek = pbes2_key_wrap($kek, $cek, $alg, $salt, $iter);
   # params:
   #  $kek     .. key encryption key (arbitrary length)
   #  $cek     .. content encryption key
   #  $alg     .. algorithm name e.g. 'PBES2-HS256+A128KW' (see rfc7518)
   #  $salt    .. pbkdf2 salt
   #  $iter    .. pbkdf2 iteration count
</pre>
<p>Values $enc_cek, $cek, $salt and $kek are binary octets.</p> <h3>pbes2_key_unwrap</h3>
<p>PBES2 key unwrap algorithm. Inverse of &quot;pbes2_key_wrap&quot;; implements &quot;PBES2-HS256+A128KW&quot;, &quot;PBES2-HS384+A192KW&quot;, &quot;PBES2-HS512+A256KW&quot; from RFC 7518 section 4.8 (&lt;https://tools.ietf.org/html/rfc7518#section-4.8&gt;).</p>

<pre>   $cek = pbes2_key_unwrap($kek, $enc_cek, $alg, $salt, $iter);
   # params:
   #  $kek     .. key encryption key (arbitrary length)
   #  $enc_cek .. encrypted content encryption key
   #  $alg     .. algorithm name e.g. 'PBES2-HS256+A128KW' (see rfc7518)
   #  $salt    .. pbkdf2 salt
   #  $iter    .. pbkdf2 iteration count
</pre>
<p>Values $enc_cek, $cek, $salt and $kek are binary octets.</p> <h3>rsa_key_wrap</h3>
<p>RSA key wrap algorithm. Implements &quot;RSA1_5&quot;, &quot;RSA-OAEP&quot;, and &quot;RSA-OAEP-256&quot; from RFC 7518 sections 4.2 and 4.3 (&lt;https://tools.ietf.org/html/rfc7518#section-4.2&gt;, &lt;https://tools.ietf.org/html/rfc7518#section-4.3&gt;).</p>

<pre>   $enc_cek = rsa_key_wrap($kek, $cek, $alg);
   # params:
   #  $kek     .. RSA public key - Crypt::PK::RSA instance
   #  $cek     .. content encryption key
   #  $alg     .. algorithm name e.g. 'RSA-OAEP' (see rfc7518)
</pre>
<p>Values $enc_cek and $cek are binary octets.</p> <h3>rsa_key_unwrap</h3>
<p>RSA key unwrap algorithm. Inverse of &quot;rsa_key_wrap&quot;; implements &quot;RSA1_5&quot;, &quot;RSA-OAEP&quot;, and &quot;RSA-OAEP-256&quot; from RFC 7518 sections 4.2 and 4.3.</p>

<pre>   $cek = rsa_key_unwrap($kek, $enc_cek, $alg);
   # params:
   #  $kek     .. RSA private key - Crypt::PK::RSA instance
   #  $enc_cek .. encrypted content encryption key
   #  $alg     .. algorithm name e.g. 'RSA-OAEP' (see rfc7518)
</pre>
<p>Values $enc_cek and $cek are binary octets.</p> <h3>ecdhaes_key_wrap</h3>
<p>ECDH+AESKW key agreement/wrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.6&gt; (implements algorithms &quot;ECDH-ES+A128KW&quot;, &quot;ECDH-ES+A192KW&quot;, &quot;ECDH-ES+A256KW&quot;).</p>

<pre>   ($enc_cek, $epk) = ecdhaes_key_wrap($kek, $cek, $alg, $apu, $apv);
   # params:
   #  $kek     .. ECC public key - Crypt::PK::ECC|X25519 instance
   #  $cek     .. content encryption key
   #  $alg     .. algorithm name e.g. 'ECDH-ES+A256KW' (see rfc7518)
   # optional params:
   #  $apu     .. base64url-encoded Agreement PartyUInfo Header Parameter
   #  $apv     .. base64url-encoded Agreement PartyVInfo Header Parameter
</pre>
<p>Values $enc_cek and $cek are binary octets.</p> <h3>ecdhaes_key_unwrap</h3>
<p>ECDH+AESKW key agreement/unwrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.6&gt; (implements algorithms &quot;ECDH-ES+A128KW&quot;, &quot;ECDH-ES+A192KW&quot;, &quot;ECDH-ES+A256KW&quot;).</p>

<pre>   $cek = ecdhaes_key_unwrap($kek, $enc_cek, $alg, $epk, $apu, $apv);
   # params:
   #  $kek     .. ECC private key - Crypt::PK::ECC|X25519 instance
   #  $enc_cek .. encrypted content encryption key
   #  $alg     .. algorithm name e.g. 'ECDH-ES+A256KW' (see rfc7518)
   #  $epk     .. ephemeral ECC public key (JWK/JSON or Crypt::PK::ECC|X25519)
   # optional params:
   #  $apu     .. base64url-encoded Agreement PartyUInfo Header Parameter
   #  $apv     .. base64url-encoded Agreement PartyVInfo Header Parameter
</pre>
<p>Values $enc_cek and $cek are binary octets.</p> <h3>ecdh_key_wrap</h3>
<p>ECDH (Ephemeral Static) key agreement/wrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.6&gt; (implements algorithm &quot;ECDH-ES&quot;).</p>

<pre>   ($cek, $epk) = ecdh_key_wrap($kek, $enc, $apu, $apv);
   # params:
   #  $kek     .. ECC public key - Crypt::PK::ECC|X25519 instance
   #  $enc     .. encryption algorithm name e.g. 'A256GCM' (see rfc7518)
   # optional params:
   #  $apu     .. base64url-encoded Agreement PartyUInfo Header Parameter
   #  $apv     .. base64url-encoded Agreement PartyVInfo Header Parameter
</pre>
<p>$cek is binary octets; $epk is a JWK/JSON string with the ephemeral ECC public key.</p> <h3>ecdh_key_unwrap</h3>
<p>ECDH (Ephemeral Static) key agreement/unwrap algorithm as defined in &lt;https://tools.ietf.org/html/rfc7518#section-4.6&gt; (implements algorithm &quot;ECDH-ES&quot;).</p>

<pre>   $cek = ecdh_key_unwrap($kek, $enc, $epk, $apu, $apv);
   # params:
   #  $kek     .. ECC private key - Crypt::PK::ECC|X25519 instance
   #  $enc     .. encryption algorithm name e.g. 'A256GCM' (see rfc7518)
   #  $epk     .. ephemeral ECC public key (JWK/JSON or Crypt::PK::ECC|X25519)
   # optional params:
   #  $apu     .. base64url-encoded Agreement PartyUInfo Header Parameter
   #  $apv     .. base64url-encoded Agreement PartyVInfo Header Parameter
</pre>
<p>Value $cek - binary octets.</p> <h2>SEE ALSO</h2>
<p>Crypt::JWT, Crypt::Cipher::AES, Crypt::AuthEnc::GCM, Crypt::PK::RSA, Crypt::KeyDerivation</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015-2026 DCIT, a.s. &lt;https://www.dcit.cz&gt; / Karel Miko</p>
