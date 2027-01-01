---
title: "Crypt::PK::Ed448(3)"
name: "crypt-pk-ed448"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-ed448/"
description: "Crypt::PK::Ed448 – Digital signature based on Ed448"
---

<p>Crypt::PK::Ed448 – Digital signature based on Ed448</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::PK::Ed448;
 my $message = 'hello world';
 my $signer = Crypt::PK::Ed448-&gt;new-&gt;generate_key;
 my $signature = $signer-&gt;sign_message($message);
 my $public_der = $signer-&gt;export_key_der('public');
 my $verifier = Crypt::PK::Ed448-&gt;new(\$public_der);
 $verifier-&gt;verify_message($signature, $message) or die "ERROR";
 my $pk = Crypt::PK::Ed448-&gt;new;
 $pk-&gt;import_key_raw(
   pack("H*", "1b0055aad3b239a0fa1ed1ea8023151a5791d0bb556435299da6cf1aaa272d858b0238822654bc15f64adbab97f1bb9ec848d72cd8ad856800"),
   "public",
 );
 my $sk = Crypt::PK::Ed448-&gt;new;
 $sk-&gt;import_key_raw(
   pack("H*", "f82bd65291965de46d87c7447863924e8efb8da36993618a784cd3b69a6d66e61cdc0a48a31e66bd8e81e4d77cedc311aa0f72a322ef3e4fad"),
   "private",
 );</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.089</i></p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $source = Crypt::PK::Ed448-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::Ed448-&gt;new(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::Ed448-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key;
</pre> <h3>import_key</h3>
<p>Loads Ed448 private or public keys from DER, PEM, PKCS#8, X.509 certificates, SubjectPublicKeyInfo, or JWK.</p>

<pre> my $source = Crypt::PK::Ed448-&gt;new();
 $source-&gt;generate_key;
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::Ed448-&gt;new();
 $pub-&gt;import_key(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::Ed448-&gt;new();
 $priv-&gt;import_key(\$private_pem, 'secret');
 $pk-&gt;import_key({
   curve =&gt; &quot;ed448&quot;,
   pub   =&gt; &quot;1B0055AAD3B239A0FA1ED1EA8023151A5791D0BB556435299DA6CF1AAA272D858B0238822654BC15F64ADBAB97F1BB9EC848D72CD8AD856800&quot;,
   priv  =&gt; &quot;F82BD65291965DE46D87C7447863924E8EFB8DA36993618A784CD3B69A6D66E61CDC0A48A31E66BD8E81E4D77CEDC311AA0F72A322EF3E4FAD&quot;,
 });
 $pk-&gt;import_key({
   kty =&gt; &quot;OKP&quot;,
   crv =&gt; &quot;Ed448&quot;,
   d   =&gt; &quot;-CvWUpGWXeRth8dEeGOSTo77jaNpk2GKeEzTtpptZuYc3ApIox5mvY6B5Nd87cMRqg9yoyLvPk-t&quot;,
   x   =&gt; &quot;GwBVqtOyOaD6HtHqgCMVGleR0LtVZDUpnabPGqonLYWLAjiCJlS8FfZK26uX8bueyEjXLNithWgA&quot;,
 });
</pre>
<p>The same method also accepts filenames instead of buffers.</p> <h3>import_key_raw</h3>
<p>Import raw public/private key bytes.</p>

<pre> $pk-&gt;import_key_raw($key, 'public');
 $pk-&gt;import_key_raw($key, 'private');
</pre>
<p>The raw key must be exactly 57 bytes long.</p> <h3>export_key_der</h3>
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
</pre> <h3>sign_message</h3>
<p>Returns the signature as a binary string. Ed448 uses a fixed hash internally (SHAKE256); unlike RSA or ECDSA there is no $hash_name parameter.</p>

<pre> my $signature = $priv-&gt;sign_message($message);
</pre> <h3>verify_message</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $valid = $pub-&gt;verify_message($signature, $message);
</pre> <h3>sign_message_ctx</h3>
<p>Signs a message using Ed448ctx (RFC 8032 Section 5.2), which includes a mandatory context string (at most 255 bytes). The context string makes the signature domain-separated: the same key signing the same message with a different context produces a different (and incompatible) signature.</p>
<p><b>Note:</b> In contrast to Ed25519, plain Ed448 (&quot;sign_message&quot;) is formally defined with an empty context string, so Ed448 and Ed448ctx with an empty context produce the same signature.</p>

<pre> my $signature = $priv-&gt;sign_message_ctx($message, $context);
</pre> <h3>verify_message_ctx</h3>
<p>Verifies a signature produced by &quot;sign_message_ctx&quot;.</p>

<pre> my $valid = $pub-&gt;verify_message_ctx($signature, $message, $context);
</pre> <h3>sign_message_ph</h3>
<p>Signs a message using Ed448ph (RFC 8032 Section 5.2), the &quot;pre-hashed&quot; variant. The message is first hashed with SHAKE256 internally before signing. This is useful when signing very large messages or when only a hash of the message is available. An optional context string (at most 255 bytes) can be provided; it defaults to the empty string if omitted.</p>

<pre> my $signature = $priv-&gt;sign_message_ph($message);
 my $signature = $priv-&gt;sign_message_ph($message, $context);
</pre> <h3>verify_message_ph</h3>
<p>Verifies a signature produced by &quot;sign_message_ph&quot;.</p>

<pre> my $valid = $pub-&gt;verify_message_ph($signature, $message);
 my $valid = $pub-&gt;verify_message_ph($signature, $message, $context);
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
</pre>
<p>Returns a hash like:</p>

<pre> {
   curve =&gt; &quot;ed448&quot;,
   pub   =&gt; &quot;1B0055AAD3B239A0FA1ED1EA8023151A5791D0BB556435299DA6CF1AAA272D858B0238822654BC15F64ADBAB97F1BB9EC848D72CD8AD856800&quot;,
   priv  =&gt; &quot;F82BD65291965DE46D87C7447863924E8EFB8DA36993618A784CD3B69A6D66E61CDC0A48A31E66BD8E81E4D77CEDC311AA0F72A322EF3E4FAD&quot;,
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> # Generate a key with OpenSSL
 # openssl genpkey -algorithm ed448 -out ed448_priv.pem
 # openssl pkey -in ed448_priv.pem -pubout -out ed448_pub.pem
 # Load the OpenSSL-generated key in CryptX
 use Crypt::PK::Ed448;
 my $priv = Crypt::PK::Ed448-&gt;new(&quot;ed448_priv.pem&quot;);
 my $pub  = Crypt::PK::Ed448-&gt;new(&quot;ed448_pub.pem&quot;);
 # Sign in CryptX, verify with OpenSSL
 my $message = &quot;hello&quot;;
 my $signature = $priv-&gt;sign_message($message);
 # Export CryptX key for OpenSSL
 my $pem = $priv-&gt;export_key_pem('private');
 # then: openssl pkey -in priv.pem -text -noout
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://www.rfc-editor.org/rfc/rfc8032&gt;</li> <li>Crypt::PK::Ed25519</li>
</ul>
