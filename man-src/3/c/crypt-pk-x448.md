---
title: "Crypt::PK::X448(3)"
name: "crypt-pk-x448"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-x448/"
description: "Crypt::PK::X448 – Asymmetric cryptography based on X448"
---

<p>Crypt::PK::X448 – Asymmetric cryptography based on X448</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::PK::X448;
 my $alice = Crypt::PK::X448-&gt;new-&gt;generate_key;
 my $bob = Crypt::PK::X448-&gt;new-&gt;generate_key;
 my $alice_secret = $alice-&gt;shared_secret($bob);
 my $bob_secret = $bob-&gt;shared_secret($alice);
 die "ERROR" unless $alice_secret eq $bob_secret;
 my $pk = Crypt::PK::X448-&gt;new;
 $pk-&gt;import_key_raw(
   pack("H*", "cf807ab0fc3efa03108469f29e499db2eefefeb12544d8d4e711f187385aaf31b4f38c8f84a3dd9e43da309fd410c3816a50e644b5500c05"),
   "public",
 );
 my $sk = Crypt::PK::X448-&gt;new;
 $sk-&gt;import_key_raw(
   pack("H*", "10d418b111401956abc5a92c2fbb8406d1d646ba930fdefa2108efe68f2000973755aa952be018f640947c05135fbf9925ebd4da828d86ec"),
   "private",
 );
 my $generated = Crypt::PK::X448-&gt;new-&gt;generate_key;
 my $private_der = $generated-&gt;export_key_der('private');
 my $public_pem  = $generated-&gt;export_key_pem('public');
 my $private_jwk = $generated-&gt;export_key_jwk('private');</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.089</i></p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $source = Crypt::PK::X448-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::X448-&gt;new(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::X448-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key;
</pre> <h3>import_key</h3>
<p>Loads X448 private or public keys from DER, PEM, PKCS#8, SubjectPublicKeyInfo, or JWK.</p>

<pre> my $source = Crypt::PK::X448-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::X448-&gt;new();
 $pub-&gt;import_key(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::X448-&gt;new();
 $priv-&gt;import_key(\$private_pem, 'secret');
 $pk-&gt;import_key({
   curve =&gt; &quot;x448&quot;,
   pub   =&gt; &quot;CF807AB0FC3EFA03108469F29E499DB2EEFEFEB12544D8D4E711F187385AAF31B4F38C8F84A3DD9E43DA309FD410C3816A50E644B5500C05&quot;,
   priv  =&gt; &quot;10D418B111401956ABC5A92C2FBB8406D1D646BA930FDEFA2108EFE68F2000973755AA952BE018F640947C05135FBF9925EBD4DA828D86EC&quot;,
 });
 $pk-&gt;import_key({
   kty =&gt; &quot;OKP&quot;,
   crv =&gt; &quot;X448&quot;,
   d   =&gt; &quot;ENQYsRFAGVarxaksL7uEBtHWRrqTD976IQjv5o8gAJc3VaqVK-AY9kCUfAUTX7-ZJevU2oKNhuw&quot;,
   x   =&gt; &quot;z4B6sPw--gMQhGnynkmdsu7-_rElRNjU5xHxhzharzG084yPhKPdnkPaMJ_UEMOBalDmRLVQDAU&quot;,
 });
</pre>
<p>The same method also accepts filenames instead of buffers.</p> <h3>import_key_raw</h3>
<p>Import raw public/private key bytes.</p>

<pre> $pk-&gt;import_key_raw($key, 'public');
 $pk-&gt;import_key_raw($key, 'private');
</pre>
<p>The raw key must be exactly 56 bytes long.</p> <h3>export_key_der</h3>
<p>Returns the key as a binary DER-encoded string.</p>

<pre> my $der = $pk-&gt;export_key_der('private');
 my $der = $pk-&gt;export_key_der('public');
</pre> <h3>export_key_pem</h3>
<p>Returns the key as a PEM-encoded string (ASCII).</p>

<pre> my $pem = $pk-&gt;export_key_pem('private');
 my $pem = $pk-&gt;export_key_pem('public');
 my $pem = $pk-&gt;export_key_pem('private', $password, 'AES-256-CBC');
</pre> <h3>export_key_jwk</h3>
<p>Returns a JSON string, or a hashref if the optional second argument is true.</p>

<pre> my $json = $pk-&gt;export_key_jwk('private');
 my $hash = $pk-&gt;export_key_jwk('public', 1);
</pre> <h3>export_key_raw</h3>
<p>Returns the raw key as a binary string.</p>

<pre> my $raw = $pk-&gt;export_key_raw('private');
 my $raw = $pk-&gt;export_key_raw('public');
</pre> <h3>shared_secret</h3>
<p>Returns the shared secret as a binary string (raw bytes).</p>

<pre> my $shared_secret = $private_key-&gt;shared_secret($public_key);
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
</pre>
<p>Returns a hash like:</p>

<pre> {
   curve =&gt; &quot;x448&quot;,
   pub   =&gt; &quot;CF807AB0FC3EFA03108469F29E499DB2EEFEFEB12544D8D4E711F187385AAF31B4F38C8F84A3DD9E43DA309FD410C3816A50E644B5500C05&quot;,
   priv  =&gt; &quot;10D418B111401956ABC5A92C2FBB8406D1D646BA930FDEFA2108EFE68F2000973755AA952BE018F640947C05135FBF9925EBD4DA828D86EC&quot;,
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> # Generate a key with OpenSSL
 # openssl genpkey -algorithm x448 -out x448_priv.pem
 # openssl pkey -in x448_priv.pem -pubout -out x448_pub.pem
 # Load the OpenSSL-generated key in CryptX
 use Crypt::PK::X448;
 my $alice = Crypt::PK::X448-&gt;new(&quot;x448_priv.pem&quot;);
 my $bob_pub = Crypt::PK::X448-&gt;new(&quot;bob_x448_pub.pem&quot;);
 # Derive shared secret
 my $shared_secret = $alice-&gt;shared_secret($bob_pub);
 # Export CryptX key for OpenSSL
 my $pem = $alice-&gt;export_key_pem('private');
 # then: openssl pkey -in priv.pem -text -noout
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://www.rfc-editor.org/rfc/rfc7748&gt;</li> <li>Crypt::PK::X25519</li>
</ul>
