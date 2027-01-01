---
title: "Crypt::PK::DSA(3)"
name: "crypt-pk-dsa"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-dsa/"
description: "Crypt::PK::DSA – Public key cryptography based on DSA"
---

<p>Crypt::PK::DSA – Public key cryptography based on DSA</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 my $message = 'hello world';
 my $signer = Crypt::PK::DSA-&gt;new();
 $signer-&gt;generate_key(30, 256);
 my $signature = $signer-&gt;sign_message($message, 'SHA256');
 my $public_der = $signer-&gt;export_key_der('public');
 my $verifier = Crypt::PK::DSA-&gt;new(\$public_der);
 $verifier-&gt;verify_message($signature, $message, 'SHA256') or die "ERROR";
 my $ciphertext = $verifier-&gt;encrypt("secret message");
 my $plaintext = $signer-&gt;decrypt($ciphertext);
 my $private_der = $signer-&gt;export_key_der('private');
 my $private_pem = $signer-&gt;export_key_pem('private');
 my $public_pem = $verifier-&gt;export_key_pem('public');</code></pre><h2>DESCRIPTION</h2>
<p>DSA is primarily a digital signature scheme. In this module, signing and verification are the most common operations and therefore the primary examples.</p>
<p>Legacy function-style wrappers still exist in code for backwards compatibility, but they are intentionally undocumented.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $source = Crypt::PK::DSA-&gt;new();
  $source-&gt;generate_key(20, 128);
  my $public_der = $source-&gt;export_key_der('public');
  my $pub = Crypt::PK::DSA-&gt;new(\$public_der);
  my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
  my $priv = Crypt::PK::DSA-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Uses the bundled &quot;chacha20&quot; PRNG via libtomcrypt's &quot;rng_make_prng&quot;. Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key($group_size, $modulus_size);
 # $group_size  ... [integer] size of the subgroup (q) in bytes; must satisfy: 15 &lt; $group_size &lt; 1024
 # $modulus_size .. [integer] size of the prime (p) in bytes; must satisfy: ($modulus_size - $group_size) &lt; 512
 #                  $modulus_size must be &gt;= $group_size
 #
 # The two-integer form uses Perl's usual numeric-to-integer coercion before
 # the XS call. Callers should therefore pass exact integers; values like
 # C&lt;10.9&gt; or C&lt;&quot;1e1&quot;&gt; will be coerced according to Perl's integer conversion.
 ### Common parameter pairs (group_size, modulus_size) =&gt; security level:
 # generate_key(20, 128)   =&gt; 80-bit security  (1024-bit p, 160-bit q)
 # generate_key(30, 256)   =&gt; 120-bit security (2048-bit p, 240-bit q)
 # generate_key(32, 256)   =&gt; 128-bit security (2048-bit p, 256-bit q)
 # generate_key(35, 384)   =&gt; ~140-bit security (3072-bit p, 280-bit q)
 # 140 bits  =&gt; generate_key(35, 384)
 # 160 bits  =&gt; generate_key(40, 512)
 ### Sizes according section 4.2 of FIPS 186-4
 # (L and N are the bit lengths of p and q respectively)
 # L = 1024, N = 160 =&gt; generate_key(20, 128)
 # L = 2048, N = 224 =&gt; generate_key(28, 256)
 # L = 2048, N = 256 =&gt; generate_key(32, 256)
 # L = 3072, N = 256 =&gt; generate_key(32, 384)
 $pk-&gt;generate_key($param_hash)
 # $param_hash is { p =&gt; $p, q =&gt; $q, g =&gt; $g }
 # where $p, $q, $g are hex strings
 $pk-&gt;generate_key(\$dsa_param)
 # $dsa_param is the content of DER or PEM file with DSA params
 # e.g. openssl dsaparam 2048
</pre> <h3>import_key</h3>
<p>Loads private or public key in DER or PEM format.</p>

<pre>  my $source = Crypt::PK::DSA-&gt;new();
  $source-&gt;generate_key(20, 128);
  my $public_der = $source-&gt;export_key_der('public');
  my $pub = Crypt::PK::DSA-&gt;new();
  $pub-&gt;import_key(\$public_der);
  my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
  my $priv = Crypt::PK::DSA-&gt;new();
  $priv-&gt;import_key(\$private_pem, 'secret');
</pre>
<p>The same method also accepts filenames instead of buffers.</p>
<p>Loading private or public keys from a Perl HASH:</p>

<pre> $pk-&gt;import_key($hashref);
 # where $hashref is a key exported via key2hash
 $pk-&gt;import_key({
   p =&gt; &quot;AAF839A764E04D80824B79FA1F0496C093...&quot;, #prime modulus
   q =&gt; &quot;D05C4CB45F29D353442F1FEC43A6BE2BE8...&quot;, #prime divisor
   g =&gt; &quot;847E8896D12C9BF18FE283AE7AD58ED7F3...&quot;, #generator of a subgroup of order q in GF(p)
   x =&gt; &quot;6C801901AC74E2DC714D75A9F6969483CF...&quot;, #private key, random  0 &lt; x &lt; q
   y =&gt; &quot;8F7604D77FA62C7539562458A63C7611B7...&quot;, #public key, where y = g^x mod p
 });
</pre>
<p>Supported key formats:</p>
<ul> <li>DSA public keys  <pre> -----BEGIN PUBLIC KEY-----
 MIIBtjCCASsGByqGSM44BAEwggEeAoGBAJKyu+puNMGLpGIhbD1IatnwlI79ePr4
 YHe2KBhRkheKxWUZRpN1Vd/+usS2IHSJ9op5cSWETiP05d7PMtJaitklw7jhudq3
 GxNvV/GRdCQm3H6d76FHP88dms4vcDYc6ry6wKERGfNEtZ+4BAKrMZK+gDYsF4Aw
 U6WVR969kYZhAhUA6w25FgSRmJ8W4XkvC60n8Wv3DpMCgYA4ZFE+3tLOM24PZj9Z
 rxuqUzZZdR+kIzrsIYpWN9ustbmdKLKwsqIaUIxc5zxHEhbAjAIf8toPD+VEQIpY
 7vgJgDhXuPq45BgN19iLTzOJwIhAFXPZvnAdIo9D/AnMw688gT6g6U8QCZwX2XYg
 ICiVcriYVNcjVKHSFY/X0Oi7CgOBhAACgYB4ZTn4OYT/pjUd6tNhGPtOS3CE1oaj
 5ScbetXg4ZDpceEyQi8VG+/ZTbs8var8X77JdEdeQA686cAxpOaVgW8V4odvcmfA
 BfueiGnPXjqGfppiHAyL1Ngyd+EsXKmKVXZYAVFVI0WuJKiZBSVURU7+ByxOfpGa
 fZhibr0SggWixQ==
 -----END PUBLIC KEY-----
    </pre> </li> <li>DSA private keys  <pre> -----BEGIN DSA PRIVATE KEY-----
 MIIBuwIBAAKBgQCSsrvqbjTBi6RiIWw9SGrZ8JSO/Xj6+GB3tigYUZIXisVlGUaT
 dVXf/rrEtiB0ifaKeXElhE4j9OXezzLSWorZJcO44bnatxsTb1fxkXQkJtx+ne+h
 Rz/PHZrOL3A2HOq8usChERnzRLWfuAQCqzGSvoA2LBeAMFOllUfevZGGYQIVAOsN
 uRYEkZifFuF5LwutJ/Fr9w6TAoGAOGRRPt7SzjNuD2Y/Wa8bqlM2WXUfpCM67CGK
 VjfbrLW5nSiysLKiGlCMXOc8RxIWwIwCH/LaDw/lRECKWO74CYA4V7j6uOQYDdfY
 i08zicCIQBVz2b5wHSKPQ/wJzMOvPIE+oOlPEAmcF9l2ICAolXK4mFTXI1Sh0hWP
 19DouwoCgYB4ZTn4OYT/pjUd6tNhGPtOS3CE1oaj5ScbetXg4ZDpceEyQi8VG+/Z
 Tbs8var8X77JdEdeQA686cAxpOaVgW8V4odvcmfABfueiGnPXjqGfppiHAyL1Ngy
 d+EsXKmKVXZYAVFVI0WuJKiZBSVURU7+ByxOfpGafZhibr0SggWixQIVAL7Sia03
 8bvANjjL9Sitk8slrM6P
 -----END DSA PRIVATE KEY-----
    </pre> </li> <li>DSA private keys in password protected PEM format:  <pre> -----BEGIN DSA PRIVATE KEY-----
 Proc-Type: 4,ENCRYPTED
 DEK-Info: DES-CBC,227ADC3AA0299491
 UISxBYAxPQMl2eK9LMAeHsssF6IxO+4G2ta2Jn8VE+boJrrH3iSTKeMXGjGaXl0z
 DwcLGV+KMR70y+cxtTb34rFy+uSpBy10dOQJhxALDbe1XfCDQIUfaXRfMNA3um2I
 JdZixUD/zcxBOUzao+MCr0V9XlJDgqBhJ5EEr53XHH07Eo5fhiBfbbR9NzdUPFrQ
 p2ASyZtFh7RXoIBUCQgg21oeLddcNWV7gd/Y46kghO9s0JbJ8C+IsuWEPRSq502h
 tSoDN6B0sxbVvOUICLLbQaxt7yduTAhRxVIJZ1PWATTVD7CZBVz9uIDZ7LOv+er2
 1q3vkwb8E9spPsA240+BnfD571XEop4jrawxC0VKQZ+3cPVLc6jhIsxvzzFQUt67
 g66v8GUgt7KF3KhVV7qEtntybQWDWb+K/uTIH9Ra8nP820d3Rnl61pPXDPlluteT
 WSLOvEMN2zRmkaxQNv/tLdT0SYpQtdjw74G3A6T7+KnvinKrjtp1a/AXkCF9hNEx
 DGbxOYo1UOmk8qdxWCrab34nO+Q8oQc9wjXHG+ZtRYIMoGMKREK8DeL4H1RPNkMf
 rwXWk8scd8QFmJAb8De1VQ==
 -----END DSA PRIVATE KEY-----
    </pre> </li> <li>SSH public DSA keys  <pre> ssh-dss AAAAB3NzaC1kc3MAAACBAKU8/avmk...4XOwuEssAVhmwA==
    </pre> </li> <li>SSH public DSA keys (RFC-4716 format)  <pre> ---- BEGIN SSH2 PUBLIC KEY ----
 Comment: &quot;1024-bit DSA, converted from OpenSSH&quot;
 AAAAB3NzaC1kc3MAAACBAKU8/avmkFeGnSqwYG7dZnQlG+01QNaxu3F5v0NcL/SRUW7Idp
 Uq8t14siK0mA6yjphLhOf5t8gugTEVBllP86ANSbFigH7WN3v6ydJWqm60pNhNHN//50cn
 NtIsXbxeq3VtsI64pkH1OJqeZDHLmu73k4T0EKOzsylSfF/wtVBJAAAAFQChpubLHViwPB
 +jSvUb8e4THS7PBQAAAIAJD1PMCiTCQa1xyD/NCWOajCufTOIzKAhm6l+nlBVPiKI+262X
 pYt127Ke4mPL8XJBizoTjSQN08uHMg/8L6W/cdO2aZ+mhkBnS1xAm83DAwqLrDraR1w/4Q
 RFxr5Vbyy8qnejrPjTJobBN1BGsv84wHkjmoCn6pFIfkGYeATlJgAAAIAHYPU1zMVBTDWr
 u7SNC4G2UyWGWYYLjLytBVHfQmBa51CmqrSs2kCfGLGA1ynfYENsxcJq9nsXrb4i17H5BH
 JFkH0g7BUDpeBeLr8gsK3WgfqWwtZsDkltObw9chUD/siK6q/dk/fSIB2Ho0inev7k68Z5
 ZkNI4XOwuEssAVhmwA==
 ---- END SSH2 PUBLIC KEY ----
    </pre> </li>
</ul> <h3>export_key_der</h3>
<p>Returns the key as a binary DER-encoded string.</p>

<pre> my $private_der = $pk-&gt;export_key_der('private');
 #or
 my $public_der = $pk-&gt;export_key_der('public');
</pre> <h3>export_key_pem</h3>
<p>Returns the key as a PEM-encoded string (ASCII).</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public_x509');
</pre>
<p>With parameter 'public' uses header and footer lines:</p>

<pre>  -----BEGIN DSA PUBLIC KEY------
  -----END DSA PUBLIC KEY------
</pre>
<p>With parameter 'public_x509' uses header and footer lines:</p>

<pre>  -----BEGIN PUBLIC KEY------
  -----END PUBLIC KEY------
</pre>
<p>Support for password protected PEM keys</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private', $password);
 #or
 my $private_pem = $pk-&gt;export_key_pem('private', $password, $cipher);
 # supported ciphers: 'DES-CBC'
 #                    'DES-EDE3-CBC'
 #                    'SEED-CBC'
 #                    'CAMELLIA-128-CBC'
 #                    'CAMELLIA-192-CBC'
 #                    'CAMELLIA-256-CBC'
 #                    'AES-128-CBC'
 #                    'AES-192-CBC'
 #                    'AES-256-CBC' (DEFAULT)
</pre> <h3>encrypt</h3>
<p>Returns the ciphertext as a binary string.</p>
<p>DSA is usually used for signatures. This helper is available because the underlying library exposes a DSA-based encryption primitive.</p>

<pre> my $pk = Crypt::PK::DSA-&gt;new($pub_key_filename);
 my $ct = $pk-&gt;encrypt($message);
 #or
 my $ct = $pk-&gt;encrypt($message, $hash_name);
 # $hash_name .. [string] 'SHA1' (DEFAULT), 'SHA256' or any other hash supported by Crypt::Digest
</pre> <h3>decrypt</h3>
<p>Returns the plaintext as a binary string.</p>

<pre> my $pk = Crypt::PK::DSA-&gt;new($priv_key_filename);
 my $pt = $pk-&gt;decrypt($ciphertext);
</pre> <h3>sign_message</h3>
<p>Returns the signature as a binary string.</p>

<pre> my $pk = Crypt::PK::DSA-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_message($message);
 #or
 my $signature = $pk-&gt;sign_message($message, $hash_name);
 # $hash_name .. [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
</pre>
<p><b>BEWARE:</b> The $hash_name default is 'SHA1' only for backward compatibility. SHA-1 is vulnerable to practical collision attacks and is not safe for signing messages whose content may be influenced by an attacker. Always pass an explicit hash name such as 'SHA256'. The same applies to &quot;verify_message&quot;.</p> <h3>verify_message</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $pk = Crypt::PK::DSA-&gt;new($pub_key_filename);
 my $valid = $pk-&gt;verify_message($signature, $message);
 #or
 my $valid = $pk-&gt;verify_message($signature, $message, $hash_name);
 # $hash_name .. [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
</pre> <h3>sign_hash</h3>
<p>Returns the signature as a binary string.</p>

<pre> my $pk = Crypt::PK::DSA-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_hash($message_hash);
</pre> <h3>verify_hash</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $pk = Crypt::PK::DSA-&gt;new($pub_key_filename);
 my $valid = $pk-&gt;verify_hash($signature, $message_hash);
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
 # 1 .. private key loaded
 # 0 .. public key loaded
 # undef .. no key loaded
</pre> <h3>size</h3>
<pre> my $size = $pk-&gt;size;
 # returns key size (length of the prime p) in bytes or undef if key not loaded
</pre> <h3>size_q</h3>
<pre> my $size = $pk-&gt;size_q;
 # returns length of the prime q in bytes or undef if key not loaded
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
 # returns hash like this (or undef if no key loaded):
 {
   type =&gt; 1,   # integer: 1 .. private, 0 .. public
   size =&gt; 256, # integer: key size in bytes
   # all the rest are hex strings
   p =&gt; &quot;AAF839A764E04D80824B79FA1F0496C093...&quot;, #prime modulus
   q =&gt; &quot;D05C4CB45F29D353442F1FEC43A6BE2BE8...&quot;, #prime divisor
   g =&gt; &quot;847E8896D12C9BF18FE283AE7AD58ED7F3...&quot;, #generator of a subgroup of order q in GF(p)
   x =&gt; &quot;6C801901AC74E2DC714D75A9F6969483CF...&quot;, #private key, random  0 &lt; x &lt; q
   y =&gt; &quot;8F7604D77FA62C7539562458A63C7611B7...&quot;, #public key, where y = g^x mod p
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> ### let's have:
 # DSA private key in PEM format - dsakey.priv.pem
 # DSA public key in PEM format  - dsakey.pub.pem
 # data file to be signed - input.data
</pre> <h3>Sign by OpenSSL, verify by Crypt::PK::DSA</h3>
<p>Create signature (from commandline):</p>

<pre> openssl dgst -sha256 -sign dsakey.priv.pem -out input.sha256-dsa.sig input.data
</pre>
<p>Verify signature (Perl code):</p>

<pre> use Crypt::PK::DSA;
 use Crypt::Digest 'digest_file';
 use Crypt::Misc 'read_rawfile';
 my $pkdsa = Crypt::PK::DSA-&gt;new(&quot;dsakey.pub.pem&quot;);
 my $signature = read_rawfile(&quot;input.sha256-dsa.sig&quot;);
 my $valid = $pkdsa-&gt;verify_hash($signature, digest_file(&quot;SHA256&quot;, &quot;input.data&quot;));
 print $valid ? &quot;SUCCESS&quot; : &quot;FAILURE&quot;;
</pre> <h3>Sign by Crypt::PK::DSA, verify by OpenSSL</h3>
<p>Create signature (Perl code):</p>

<pre> use Crypt::PK::DSA;
 use Crypt::Digest 'digest_file';
 use Crypt::Misc 'write_rawfile';
 my $pkdsa = Crypt::PK::DSA-&gt;new(&quot;dsakey.priv.pem&quot;);
 my $signature = $pkdsa-&gt;sign_hash(digest_file(&quot;SHA256&quot;, &quot;input.data&quot;));
 write_rawfile(&quot;input.sha256-dsa.sig&quot;, $signature);
</pre>
<p>Verify signature (from commandline):</p>

<pre> openssl dgst -sha256 -verify dsakey.pub.pem -signature input.sha256-dsa.sig input.data
</pre> <h3>Keys generated by Crypt::PK::DSA</h3>
<p>Generate keys (Perl code):</p>

<pre> use Crypt::PK::DSA;
 use Crypt::Misc 'write_rawfile';
 my $pkdsa = Crypt::PK::DSA-&gt;new;
 $pkdsa-&gt;generate_key(20, 128);
 write_rawfile(&quot;dsakey.pub.der&quot;,  $pkdsa-&gt;export_key_der('public'));
 write_rawfile(&quot;dsakey.priv.der&quot;, $pkdsa-&gt;export_key_der('private'));
 write_rawfile(&quot;dsakey.pub.pem&quot;,  $pkdsa-&gt;export_key_pem('public_x509'));
 write_rawfile(&quot;dsakey.priv.pem&quot;, $pkdsa-&gt;export_key_pem('private'));
 write_rawfile(&quot;dsakey-passwd.priv.pem&quot;, $pkdsa-&gt;export_key_pem('private', 'secret'));
</pre>
<p>Use keys by OpenSSL:</p>

<pre> openssl dsa -in dsakey.priv.der -text -inform der
 openssl dsa -in dsakey.priv.pem -text
 openssl dsa -in dsakey-passwd.priv.pem -text -inform pem -passin pass:secret
 openssl dsa -in dsakey.pub.der -pubin -text -inform der
 openssl dsa -in dsakey.pub.pem -pubin -text
</pre> <h3>Keys generated by OpenSSL</h3>
<p>Generate keys:</p>

<pre> openssl dsaparam -genkey -out dsakey.priv.pem 1024
 openssl dsa -in dsakey.priv.pem -out dsakey.priv.der -outform der
 openssl dsa -in dsakey.priv.pem -out dsakey.pub.pem -pubout
 openssl dsa -in dsakey.priv.pem -out dsakey.pub.der -outform der -pubout
 openssl dsa -in dsakey.priv.pem -passout pass:secret -des3 -out dsakey-passwd.priv.pem
</pre>
<p>Load keys (Perl code):</p>

<pre> use Crypt::PK::DSA;
 my $pkdsa = Crypt::PK::DSA-&gt;new;
 $pkdsa-&gt;import_key(&quot;dsakey.pub.der&quot;);
 $pkdsa-&gt;import_key(&quot;dsakey.priv.der&quot;);
 $pkdsa-&gt;import_key(&quot;dsakey.pub.pem&quot;);
 $pkdsa-&gt;import_key(&quot;dsakey.priv.pem&quot;);
 $pkdsa-&gt;import_key(&quot;dsakey-passwd.priv.pem&quot;, &quot;secret&quot;);
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;https://en.wikipedia.org/wiki/Digital_Signature_Algorithm&gt;</dd>
</dl>
