---
title: "Crypt::PK::X25519(3)"
name: "crypt-pk-x25519"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-x25519/"
description: "Crypt::PK::X25519 – Asymmetric cryptography based on X25519"
---

<p>Crypt::PK::X25519 – Asymmetric cryptography based on X25519</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::PK::X25519;
 my $alice = Crypt::PK::X25519-&gt;new-&gt;generate_key;
 my $bob = Crypt::PK::X25519-&gt;new-&gt;generate_key;
 my $alice_secret = $alice-&gt;shared_secret($bob);
 my $bob_secret = $bob-&gt;shared_secret($alice);
 die "ERROR" unless $alice_secret eq $bob_secret;
 #Load key
 my $pk = Crypt::PK::X25519-&gt;new;
 my $pk_hex = "EA7806F721A8570512C8F6EFB4E8D620C49A529E4DF5EAA77DEC646FB1E87E41";
 $pk-&gt;import_key_raw(pack("H*", $pk_hex), "public");
 my $sk = Crypt::PK::X25519-&gt;new;
 my $sk_hex = "002F93D10BA5728D8DD8E9527721DABA3261C0BB1BEFDE7B4BBDAC631D454651";
 $sk-&gt;import_key_raw(pack("H*", $sk_hex), "private");
 #Key generation
 my $pk = Crypt::PK::X25519-&gt;new-&gt;generate_key;
 my $private_der = $pk-&gt;export_key_der('private');
 my $public_der  = $pk-&gt;export_key_der('public');
 my $private_pem = $pk-&gt;export_key_pem('private');
 my $public_pem  = $pk-&gt;export_key_pem('public');
 my $private_raw = $pk-&gt;export_key_raw('private');
 my $public_raw  = $pk-&gt;export_key_raw('public');
 my $private_jwk = $pk-&gt;export_key_jwk('private');
 my $public_jwk  = $pk-&gt;export_key_jwk('public');</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.067</i></p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $source = Crypt::PK::X25519-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::X25519-&gt;new(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::X25519-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Uses the bundled &quot;chacha20&quot; PRNG via rng_make_prng(). The exact OS entropy source is handled by the underlying LibTomCrypt RNG setup. Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key;
</pre> <h3>import_key</h3>
<p>Loads private or public key in DER or PEM format.</p>

<pre> my $source = Crypt::PK::X25519-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::X25519-&gt;new();
 $pub-&gt;import_key(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::X25519-&gt;new();
 $priv-&gt;import_key(\$private_pem, 'secret');
</pre>
<p>The same method also accepts filenames instead of buffers.</p>
<p>Loading private or public keys from a Perl HASH:</p>

<pre> $pk-&gt;import_key($hashref);
 # the $hashref is either a key exported via key2hash
 $pk-&gt;import_key({
      curve =&gt; &quot;x25519&quot;,
      pub   =&gt; &quot;EA7806F721A8570512C8F6EFB4E8D620C49A529E4DF5EAA77DEC646FB1E87E41&quot;,
      priv  =&gt; &quot;002F93D10BA5728D8DD8E9527721DABA3261C0BB1BEFDE7B4BBDAC631D454651&quot;,
 });
 # or a hash with items corresponding to JWK (JSON Web Key)
 $pk-&gt;import_key({
       kty =&gt; &quot;OKP&quot;,
       crv =&gt; &quot;X25519&quot;,
       d   =&gt; &quot;AC-T0Qulco2N2OlSdyHaujJhwLsb7957S72sYx1FRlE&quot;,
       x   =&gt; &quot;6ngG9yGoVwUSyPbvtOjWIMSaUp5N9eqnfexkb7HofkE&quot;,
 });
</pre>
<p>Supported key formats:</p>

<pre> # all formats can be loaded from a file
 my $pk = Crypt::PK::X25519-&gt;new($filename);
 # or from a buffer containing the key
 my $pk = Crypt::PK::X25519-&gt;new(\$buffer_with_key);
</pre>
<ul> <li>X25519 private keys in PEM format  <pre> -----BEGIN X25519 PRIVATE KEY-----
 MC4CAQAwBQYDK2VuBCIEIAAvk9ELpXKNjdjpUnch2royYcC7G+/ee0u9rGMdRUZR
 -----END X25519 PRIVATE KEY-----
    </pre> </li> <li>X25519 private keys in password protected PEM format  <pre> -----BEGIN X25519 PRIVATE KEY-----
 Proc-Type: 4,ENCRYPTED
 DEK-Info: DES-CBC,DEEFD3D6B714E75A
 dfFWP5bKn49aZ993NVAhQQPdFWgsTb4j8CWhRjGBVTPl6ITstAL17deBIRBwZb7h
 pAyIka81Kfs=
 -----END X25519 PRIVATE KEY-----
    </pre> </li> <li>X25519 public keys in PEM format  <pre> -----BEGIN PUBLIC KEY-----
 MCowBQYDK2VuAyEA6ngG9yGoVwUSyPbvtOjWIMSaUp5N9eqnfexkb7HofkE=
 -----END PUBLIC KEY-----
    </pre> </li> <li>PKCS#8 private keys  <pre> -----BEGIN PRIVATE KEY-----
 MC4CAQAwBQYDK2VuBCIEIAAvk9ELpXKNjdjpUnch2royYcC7G+/ee0u9rGMdRUZR
 -----END PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 encrypted private keys  <pre> -----BEGIN ENCRYPTED PRIVATE KEY-----
 MIGHMEsGCSqGSIb3DQEFDTA+MCkGCSqGSIb3DQEFDDAcBAiS0NOFZmjJswICCAAw
 DAYIKoZIhvcNAgkFADARBgUrDgMCBwQIGd40Hdso8Y4EONSRCTrqvftl9hl3zbH9
 2QmHF1KJ4HDMdLDRxD7EynonCw2SV7BO+XNRHzw2yONqiTybfte7nk9t
 -----END ENCRYPTED PRIVATE KEY-----
    </pre> </li> <li>X25519 private keys in JSON Web Key (JWK) format <p>See &lt;https://www.rfc-editor.org/rfc/rfc8037&gt;</p>  <pre> {
  &quot;kty&quot;:&quot;OKP&quot;,
  &quot;crv&quot;:&quot;X25519&quot;,
  &quot;x&quot;:&quot;6ngG9yGoVwUSyPbvtOjWIMSaUp5N9eqnfexkb7HofkE&quot;,
  &quot;d&quot;:&quot;AC-T0Qulco2N2OlSdyHaujJhwLsb7957S72sYx1FRlE&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li> <li>X25519 public keys in JSON Web Key (JWK) format  <pre> {
  &quot;kty&quot;:&quot;OKP&quot;,
  &quot;crv&quot;:&quot;X25519&quot;,
  &quot;x&quot;:&quot;6ngG9yGoVwUSyPbvtOjWIMSaUp5N9eqnfexkb7HofkE&quot;,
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
</pre> <h3>shared_secret</h3>
<p>Returns the shared secret as a binary string (raw bytes).</p>

<pre>  # Alice having her priv key $pk and Bob's public key $pkb
  my $pk  = Crypt::PK::X25519-&gt;new($priv_key_filename);
  my $pkb = Crypt::PK::X25519-&gt;new($pub_key_filename);
  my $shared_secret = $pk-&gt;shared_secret($pkb);
  # Bob having his priv key $pk and Alice's public key $pka
  my $pk = Crypt::PK::X25519-&gt;new($priv_key_filename);
  my $pka = Crypt::PK::X25519-&gt;new($pub_key_filename);
  my $shared_secret = $pk-&gt;shared_secret($pka);  # same value as computed by Alice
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
   curve =&gt; &quot;x25519&quot;,
   # raw public key as a hexadecimal string
   pub   =&gt; &quot;EA7806F721A8570512C8F6EFB4E8D620C49A529E4DF5EAA77DEC646FB1E87E41&quot;,
   # raw private key as a hexadecimal string. undef if key is public only
   priv  =&gt; &quot;002F93D10BA5728D8DD8E9527721DABA3261C0BB1BEFDE7B4BBDAC631D454651&quot;,
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> # Generate a key with OpenSSL
 # openssl genpkey -algorithm x25519 -out x25519_priv.pem
 # openssl pkey -in x25519_priv.pem -pubout -out x25519_pub.pem
 # Load the OpenSSL-generated key in CryptX
 use Crypt::PK::X25519;
 my $alice = Crypt::PK::X25519-&gt;new(&quot;x25519_priv.pem&quot;);
 my $bob_pub = Crypt::PK::X25519-&gt;new(&quot;bob_x25519_pub.pem&quot;);
 # Derive shared secret
 my $shared_secret = $alice-&gt;shared_secret($bob_pub);
 # Export CryptX key for OpenSSL
 my $pem = $alice-&gt;export_key_pem('private');
 # then: openssl pkey -in priv.pem -text -noout
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://en.wikipedia.org/wiki/Curve25519&gt;</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc7748&gt;</li>
</ul>
