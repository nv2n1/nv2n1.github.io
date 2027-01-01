---
title: "Crypt::PK::Ed25519(3)"
name: "crypt-pk-ed25519"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-ed25519/"
description: "Crypt::PK::Ed25519 – Digital signature based on Ed25519"
---

<p>Crypt::PK::Ed25519 – Digital signature based on Ed25519</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::PK::Ed25519;
 my $message = 'hello world';
 my $signer = Crypt::PK::Ed25519-&gt;new-&gt;generate_key;
 my $signature = $signer-&gt;sign_message($message);
 my $public_der = $signer-&gt;export_key_der('public');
 my $verifier = Crypt::PK::Ed25519-&gt;new(\$public_der);
 $verifier-&gt;verify_message($signature, $message) or die "ERROR";
 #Load key
 my $pk = Crypt::PK::Ed25519-&gt;new;
 my $pk_hex = "A05D1AEA5830AC9A65CDFB384660D497E3697C46B419CF2CEC85DE8BD245459D";
 $pk-&gt;import_key_raw(pack("H*", $pk_hex), "public");
 my $sk = Crypt::PK::Ed25519-&gt;new;
 my $sk_hex = "45C109BA6FD24E8B67D23EFB6B92D99CD457E2137172C0D749FE2B5A0C142DAD";
 $sk-&gt;import_key_raw(pack("H*", $sk_hex), "private");
 #Key generation
 my $pk = Crypt::PK::Ed25519-&gt;new-&gt;generate_key;
 my $private_der = $pk-&gt;export_key_der('private');
 my $public_der  = $pk-&gt;export_key_der('public');
 my $private_pem = $pk-&gt;export_key_pem('private');
 my $public_pem  = $pk-&gt;export_key_pem('public');
 my $private_raw = $pk-&gt;export_key_raw('private');
 my $public_raw  = $pk-&gt;export_key_raw('public');
 my $private_jwk = $pk-&gt;export_key_jwk('private');
 my $public_jwk  = $pk-&gt;export_key_jwk('public');</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.067</i></p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $source = Crypt::PK::Ed25519-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::Ed25519-&gt;new(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::Ed25519-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Uses the bundled &quot;chacha20&quot; PRNG via rng_make_prng(). The exact OS entropy source is handled by the underlying LibTomCrypt RNG setup. Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key;
</pre> <h3>import_key</h3>
<p>Loads private or public key in DER or PEM format.</p>

<pre> my $source = Crypt::PK::Ed25519-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::Ed25519-&gt;new();
 $pub-&gt;import_key(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::Ed25519-&gt;new();
 $priv-&gt;import_key(\$private_pem, 'secret');
</pre>
<p>The same method also accepts filenames instead of buffers.</p>
<p>Loading private or public keys from a Perl HASH:</p>

<pre> $pk-&gt;import_key($hashref);
 # the $hashref is either a key exported via key2hash
 $pk-&gt;import_key({
      curve =&gt; &quot;ed25519&quot;,
      pub   =&gt; &quot;A05D1AEA5830AC9A65CDFB384660D497E3697C46B419CF2CEC85DE8BD245459D&quot;,
      priv  =&gt; &quot;45C109BA6FD24E8B67D23EFB6B92D99CD457E2137172C0D749FE2B5A0C142DAD&quot;,
 });
 # or a hash with items corresponding to JWK (JSON Web Key)
 $pk-&gt;import_key({
       kty =&gt; &quot;OKP&quot;,
       crv =&gt; &quot;Ed25519&quot;,
       d   =&gt; &quot;RcEJum_STotn0j77a5LZnNRX4hNxcsDXSf4rWgwULa0&quot;,
       x   =&gt; &quot;oF0a6lgwrJplzfs4RmDUl-NpfEa0Gc8s7IXei9JFRZ0&quot;,
 });
</pre>
<p>Supported key formats:</p>

<pre> # all formats can be loaded from a file
 my $pk = Crypt::PK::Ed25519-&gt;new($filename);
 # or from a buffer containing the key
 my $pk = Crypt::PK::Ed25519-&gt;new(\$buffer_with_key);
</pre>
<ul> <li>Ed25519 private keys in PEM format  <pre> -----BEGIN ED25519 PRIVATE KEY-----
 MC4CAQAwBQYDK2VwBCIEIEXBCbpv0k6LZ9I++2uS2ZzUV+ITcXLA10n+K1oMFC2t
 -----END ED25519 PRIVATE KEY-----
    </pre> </li> <li>Ed25519 private keys in password protected PEM format  <pre> -----BEGIN ED25519 PRIVATE KEY-----
 Proc-Type: 4,ENCRYPTED
 DEK-Info: DES-CBC,6A64D756D49C1EFF
 8xQ7OyfQ10IITNEKcJGZA53Z1yk+NJQU7hrKqXwChZtgWNInhMBJRl9pozLKDSkH
 v7u6EOve8NY=
 -----END ED25519 PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 private keys  <pre> -----BEGIN PRIVATE KEY-----
 MC4CAQAwBQYDK2VwBCIEIEXBCbpv0k6LZ9I++2uS2ZzUV+ITcXLA10n+K1oMFC2t
 -----END PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 encrypted private keys  <pre> -----BEGIN ENCRYPTED PRIVATE KEY-----
 MIGHMEsGCSqGSIb3DQEFDTA+MCkGCSqGSIb3DQEFDDAcBAjPx9JkdpRH2QICCAAw
 DAYIKoZIhvcNAgkFADARBgUrDgMCBwQIWWieQojaWTcEOGj43SxqHUys4Eb2M27N
 AkhqpmhosOxKrpGi0L3h8m8ipHE8EwI94NeOMsjfVw60aJuCrssY5vKN
 -----END ENCRYPTED PRIVATE KEY-----
    </pre> </li> <li>Ed25519 public keys in PEM format  <pre> -----BEGIN PUBLIC KEY-----
 MCowBQYDK2VwAyEAoF0a6lgwrJplzfs4RmDUl+NpfEa0Gc8s7IXei9JFRZ0=
 -----END PUBLIC KEY-----
    </pre> </li> <li>Ed25519 public key from X509 certificate  <pre> -----BEGIN CERTIFICATE-----
 MIIBODCB66ADAgECAhRWDU9FZBBUZ7KTdX8f7Bco8jsoaTAFBgMrZXAwETEPMA0G
 A1UEAwwGQ3J5cHRYMCAXDTIwMDExOTEzMDIwMloYDzIyOTMxMTAyMTMwMjAyWjAR
 MQ8wDQYDVQQDDAZDcnlwdFgwKjAFBgMrZXADIQCgXRrqWDCsmmXN+zhGYNSX42l8
 RrQZzyzshd6L0kVFnaNTMFEwHQYDVR0OBBYEFHCGFtVibAxxWYyRt5wazMpqSZDV
 MB8GA1UdIwQYMBaAFHCGFtVibAxxWYyRt5wazMpqSZDVMA8GA1UdEwEB/wQFMAMB
 Af8wBQYDK2VwA0EAqG/+98smzqF/wmFX3zHXSaA67as202HnBJod1Tiurw1f+lr3
 BX6OMtsDpgRq9O77IF1Qyx/MdJEwwErczOIbAA==
 -----END CERTIFICATE-----
    </pre> </li> <li>SSH public Ed25519 keys  <pre> ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIL0XsiFcRDp6Hpsoak8OdiiBMJhM2UKszNTxoGS7dJ++
    </pre> </li> <li>SSH public Ed25519 keys (RFC-4716 format)  <pre> ---- BEGIN SSH2 PUBLIC KEY ----
 Comment: &quot;256-bit ED25519, converted from OpenSSH&quot;
 AAAAC3NzaC1lZDI1NTE5AAAAIL0XsiFcRDp6Hpsoak8OdiiBMJhM2UKszNTxoGS7dJ++
 ---- END SSH2 PUBLIC KEY ----
    </pre> </li> <li>Ed25519 private keys in JSON Web Key (JWK) format <p>See &lt;https://www.rfc-editor.org/rfc/rfc8037&gt;</p>  <pre> {
  &quot;kty&quot;:&quot;OKP&quot;,
  &quot;crv&quot;:&quot;Ed25519&quot;,
  &quot;x&quot;:&quot;oF0a6lgwrJplzfs4RmDUl-NpfEa0Gc8s7IXei9JFRZ0&quot;,
  &quot;d&quot;:&quot;RcEJum_STotn0j77a5LZnNRX4hNxcsDXSf4rWgwULa0&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li> <li>Ed25519 public keys in JSON Web Key (JWK) format  <pre> {
  &quot;kty&quot;:&quot;OKP&quot;,
  &quot;crv&quot;:&quot;Ed25519&quot;,
  &quot;x&quot;:&quot;oF0a6lgwrJplzfs4RmDUl-NpfEa0Gc8s7IXei9JFRZ0&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li>
</ul> <h3>import_key_raw</h3>
<p>Import raw public/private key - can load raw key data exported by &quot;export_key_raw&quot;.</p>

<pre> $pk-&gt;import_key_raw($key, 'public');
 $pk-&gt;import_key_raw($key, 'private');
</pre> <h3>export_key_der</h3>
<p>Returns the key as a binary DER-encoded string.</p>

<pre> my $private_der = $pk-&gt;export_key_der('private');
 #or
 my $public_der = $pk-&gt;export_key_der('public');
</pre> <h3>export_key_pem</h3>
<p>Returns the key as a PEM-encoded string (ASCII).</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public');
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
</pre> <h3>export_key_jwk</h3>
<p>Returns a JSON string, or a hashref if the optional second argument is true.</p>
<p>Exports public/private keys as a JSON Web Key (JWK).</p>

<pre> my $private_json_text = $pk-&gt;export_key_jwk('private');
 #or
 my $public_json_text = $pk-&gt;export_key_jwk('public');
</pre>
<p>Also exports public/private keys as a Perl HASH with JWK structure.</p>

<pre> my $jwk_hash = $pk-&gt;export_key_jwk('private', 1);
 #or
 my $jwk_hash = $pk-&gt;export_key_jwk('public', 1);
</pre>
<p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> <h3>export_key_raw</h3>
<p>Returns the raw key as a binary string.</p>
<p>Export raw public/private key</p>

<pre> my $private_bytes = $pk-&gt;export_key_raw('private');
 #or
 my $public_bytes = $pk-&gt;export_key_raw('public');
</pre> <h3>sign_message</h3>
<p>Returns the signature as a binary string. Ed25519 uses a fixed hash internally (SHA-512); unlike RSA or ECDSA there is no $hash_name parameter.</p>

<pre> my $signature = $priv-&gt;sign_message($message);
</pre> <h3>verify_message</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $valid = $pub-&gt;verify_message($signature, $message);
</pre> <h3>sign_message_ctx</h3>
<p><i>Since: CryptX-0.089</i></p>
<p>Signs a message using Ed25519ctx (RFC 8032 Section 5.1), which includes a mandatory context string (at most 255 bytes). The context string makes the signature domain-separated: the same key signing the same message with a different context produces a different (and incompatible) signature.</p>

<pre> my $signature = $priv-&gt;sign_message_ctx($message, $context);
</pre> <h3>verify_message_ctx</h3>
<p><i>Since: CryptX-0.089</i></p>
<p>Verifies a signature produced by &quot;sign_message_ctx&quot;.</p>

<pre> my $valid = $pub-&gt;verify_message_ctx($signature, $message, $context);
</pre> <h3>sign_message_ph</h3>
<p><i>Since: CryptX-0.089</i></p>
<p>Signs a message using Ed25519ph (RFC 8032 Section 5.1), the &quot;pre-hashed&quot; variant. The message is first hashed with SHA-512 internally before signing. This is useful when signing very large messages or when only a hash of the message is available. An optional context string (at most 255 bytes) can be provided; it defaults to the empty string if omitted.</p>

<pre> my $signature = $priv-&gt;sign_message_ph($message);
 my $signature = $priv-&gt;sign_message_ph($message, $context);
</pre> <h3>verify_message_ph</h3>
<p><i>Since: CryptX-0.089</i></p>
<p>Verifies a signature produced by &quot;sign_message_ph&quot;.</p>

<pre> my $valid = $pub-&gt;verify_message_ph($signature, $message);
 my $valid = $pub-&gt;verify_message_ph($signature, $message, $context);
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
 # 1 .. private key loaded
 # 0 .. public key loaded
 # undef .. no key loaded
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
 # returns hash like this (or undef if no key loaded):
 {
   curve =&gt; &quot;ed25519&quot;,
   # raw public key as a hexadecimal string
   pub   =&gt; &quot;A05D1AEA5830AC9A65CDFB384660D497E3697C46B419CF2CEC85DE8BD245459D&quot;,
   # raw private key as a hexadecimal string. undef if key is public only
   priv  =&gt; &quot;45C109BA6FD24E8B67D23EFB6B92D99CD457E2137172C0D749FE2B5A0C142DAD&quot;,
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> # Generate a key with OpenSSL
 # openssl genpkey -algorithm ed25519 -out ed25519_priv.pem
 # openssl pkey -in ed25519_priv.pem -pubout -out ed25519_pub.pem
 # Load the OpenSSL-generated key in CryptX
 use Crypt::PK::Ed25519;
 my $priv = Crypt::PK::Ed25519-&gt;new(&quot;ed25519_priv.pem&quot;);
 my $pub  = Crypt::PK::Ed25519-&gt;new(&quot;ed25519_pub.pem&quot;);
 # Sign in CryptX, verify with OpenSSL
 my $message = &quot;hello&quot;;
 my $signature = $priv-&gt;sign_message($message);
 # Export CryptX key for OpenSSL
 my $pem = $priv-&gt;export_key_pem('private');
 # then: openssl pkey -in priv.pem -text -noout
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://en.wikipedia.org/wiki/EdDSA#Ed25519&gt;</li> <li>&lt;https://en.wikipedia.org/wiki/Curve25519&gt;</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc8032&gt;</li>
</ul>
