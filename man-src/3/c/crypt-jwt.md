---
title: "Crypt::JWT(3)"
name: "crypt-jwt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-jwt/"
description: "Crypt::JWT – JSON Web Token (JWT, JWS, JWE) as defined by RFC7519, RFC7515, RFC7516"
---

<p>Crypt::JWT – JSON Web Token (JWT, JWS, JWE) as defined by RFC7519, RFC7515, RFC7516</p> <h2>SYNOPSIS</h2>
<pre><code>   # encoding
   use Crypt::JWT qw(encode_jwt);
   my $jws_token = encode_jwt(payload=&gt;$data, alg=&gt;'HS256', key=&gt;'secret');
   my $jwe_token = encode_jwt(payload=&gt;$data, alg=&gt;'PBES2-HS256+A128KW', enc=&gt;'A128GCM', key=&gt;'secret');
   # decoding
   use Crypt::JWT qw(decode_jwt);
   my $data1 = decode_jwt(token=&gt;$jws_token, key=&gt;'secret');
   my $data2 = decode_jwt(token=&gt;$jwe_token, key=&gt;'secret');</code></pre><h2>DESCRIPTION</h2>
<p>Implements <b>JSON Web Token (JWT)</b> - &lt;https://tools.ietf.org/html/rfc7519&gt;. The implementation covers not only <b>JSON Web Signature (JWS)</b> - &lt;https://tools.ietf.org/html/rfc7515&gt;, but also <b>JSON Web Encryption (JWE)</b> - &lt;https://tools.ietf.org/html/rfc7516&gt;.</p>
<p>The module implements all algorithms defined in &lt;https://tools.ietf.org/html/rfc7518&gt; - <b>JSON Web Algorithms (JWA)</b>.</p>
<p>This module supports <b>Compact JWS/JWE</b> and <b>Flattened JWS/JWE JSON</b> serialization. General (multi-recipient) JSON serialization is not supported.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::JWT qw(decode_jwt encode_jwt);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::JWT ':all';
</pre> <h2>FUNCTIONS</h2> <h3>decode_jwt</h3>
<pre> my $data              = decode_jwt(%named_args);
 my ($header, $data)   = decode_jwt(%named_args, decode_header=&gt;1);
</pre>
<p>Returns the decoded payload (in scalar context) or the decoded header followed by the decoded payload (when &quot;decode_header =&gt; 1&quot;). Croaks on any verification, decryption, or claim-check failure.</p>
<p>Named arguments:</p>
<dl> 
<dt>token</dt> 
<dd>Mandatory. The serialized JWS or JWE token as a string. Both compact (&quot;.&quot;-separated, 3 segments for JWS / 5 for JWE) and flattened JSON serialization are accepted.  <pre> ### JWS compact (3 segments)
 $t = &quot;eyJhbGciOiJIUzI1NiJ9.dGVzdA.ujBihtLSr66CEWqN74SpLUkv28lra_CeHnxLmLNp4Jo&quot;;
 my $data = decode_jwt(token=&gt;$t, key=&gt;$k);
 ### JWE compact (5 segments)
 $t = &quot;eyJlbmMiOiJBMTI4R0NNIiwiYWxnIjoiQTEyOEtXIn0.UusxEbzhGkORxTRq0xkFKhvzPrXb9smw.VGfOuq0Fxt6TsdqLZUpnxw.JajIQQ.pkKZ7MHS0XjyGmRsqgom6w&quot;;
 my $data = decode_jwt(token=&gt;$t, key=&gt;$k);
    </pre> </dd> 
<dt>key</dt> 
<dd>A key used for token decryption (JWE) or token signature validation (JWS). The value depends on the &quot;alg&quot; token header value. <p><b>Since: 0.038</b> <b>SECURITY:</b> how the &quot;key&quot; argument is shaped matters.</p> </dd>
</dl> <ul> <li>A bare scalar (e.g. 'secret') is always interpreted as a raw octet string (HMAC secret, AES key, etc.).</li> <li>PEM, DER, and JWK-JSON key material <b>must</b> be passed as a SCALAR ref (&quot;\$pem&quot;) or as an appropriate key object - never as a bare string.</li> <li>If a public-key string is mistakenly passed as a bare scalar and &quot;accepted_alg&quot; is not set, an attacker who flips the token's &quot;alg&quot; to &quot;HS*&quot; can forge a signature using the public-key bytes as the HMAC secret (the so-called &quot;alg confusion&quot; attack).</li> <li>For defense in depth, <b>always</b> pin the algorithm with &quot;accepted_alg&quot;.</li>
</ul> <p>Overview of supported keys:</p>

<pre> JWS alg header      key value
 ------------------  ----------------------------------
 none                no key required
 HS256               string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 HS384               same as HS256
 HS512               same as HS256
 RS256               public RSA key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     object: Crypt::PK::RSA, Crypt::OpenSSL::RSA, Crypt::X509 or Crypt::OpenSSL::X509
 RS384               public RSA key, see RS256
 RS512               public RSA key, see RS256
 PS256               public RSA key, see RS256
 PS384               public RSA key, see RS256
 PS512               public RSA key, see RS256
 ES256               public ECC key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     an instance of Crypt::PK::ECC
 ES256K              public ECC key, see ES256
 ES384               public ECC key, see ES256
 ES512               public ECC key, see ES256
 EdDSA               public Ed25519 key
 JWE alg header      key value
 ------------------  ----------------------------------
 dir                 string (raw octets) or perl HASH ref with JWK, kty=&gt;'oct', length depends on 'enc' algorithm
 A128KW              string (raw octets) 16 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A192KW              string (raw octets) 24 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A256KW              string (raw octets) 32 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A128GCMKW           string (raw octets) 16 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A192GCMKW           string (raw octets) 24 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A256GCMKW           string (raw octets) 32 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 PBES2-HS256+A128KW  string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 PBES2-HS384+A192KW  string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 PBES2-HS512+A256KW  string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 RSA-OAEP            private RSA key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     an instance of Crypt::PK::RSA or Crypt::OpenSSL::RSA
 RSA-OAEP-256        private RSA key, see RSA-OAEP
 RSA1_5              private RSA key, see RSA-OAEP
 ECDH-ES             private ECC or X25519 key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     an instance of Crypt::PK::ECC
 ECDH-ES+A128KW      private ECC or X25519 key, see ECDH-ES
 ECDH-ES+A192KW      private ECC or X25519 key, see ECDH-ES
 ECDH-ES+A256KW      private ECC or X25519 key, see ECDH-ES
</pre>
<p>Example using the key from &quot;jwk&quot; token header:</p>

<pre> my $data = decode_jwt(token=&gt;$t, key_from_jwk_header=&gt;1);
 my ($header, $data) = decode_jwt(token=&gt;$t, decode_header=&gt;1, key_from_jwk_header=&gt;1);
</pre>
<p>Examples with raw octet keys:</p>

<pre> #string
 my $data = decode_jwt(token=&gt;$t, key=&gt;'secretkey');
 #binary key
 my $data = decode_jwt(token=&gt;$t, key=&gt;pack(&quot;H*&quot;, &quot;788A6E38F36B7596EF6A669E94&quot;));
 #perl HASH ref with JWK structure (key type 'oct')
 my $data = decode_jwt(token=&gt;$t, key=&gt;{kty=&gt;'oct', k=&gt;&quot;GawgguFyGrWKav7AX4VKUg&quot;});
</pre>
<p>Examples with RSA keys:</p>

<pre> my $pem_key_string = &lt;&lt;'EOF';
 -----BEGIN PRIVATE KEY-----
 MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCoVm/Sl5r+Ofky
 jioRSZK26GW6WyjyfWKddsSi13/NOtCn0rRErSF/u3QrgGMpWFqKohqbi1VVC+SZ
 ...
 8c1vm2YFafgdkSk9Qd1oU2Fv1aOQy4VovOFzJ3CcR+2r7cbRfcpLGnintHtp9yek
 02p+d5g4OChfFNDhDtnIqjvY
 -----END PRIVATE KEY-----
 EOF
 my $jwk_key_json_string = '{&quot;kty&quot;:&quot;RSA&quot;,&quot;n&quot;:&quot;0vx7agoebG...L6tSoc_BJECP&quot;,&quot;e&quot;:&quot;AQAB&quot;}';
 #a reference to SCALAR string with PEM or DER or JSON/JWK data,
 my $data = decode_jwt(token=&gt;$t, key=&gt;\$pem_key_string);
 my $data = decode_jwt(token=&gt;$t, key=&gt;\$der_key_string);
 my $data = decode_jwt(token=&gt;$t, key=&gt;\$jwk_key_json_string);
 #instance of Crypt::PK::RSA
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::PK::RSA-&gt;new('keyfile.pem'));
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::PK::RSA-&gt;new(\$pem_key_string));
 #instance of Crypt::OpenSSL::RSA
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::OpenSSL::RSA-&gt;new_private_key($pem_key_string));
 #instance of Crypt::X509 (public key only)
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::X509-&gt;new(cert=&gt;$cert));
 #instance of Crypt::OpenSSL::X509 (public key only)
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::OpenSSL::X509-&gt;new_from_file('cert.pem'));
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::OpenSSL::X509-&gt;new_from_string($cert));
 #perl HASH ref with JWK structure (key type 'RSA')
 my $rsa_priv = {
   kty =&gt; &quot;RSA&quot;,
   n   =&gt; &quot;0vx7agoebGcQSuuPiLJXZpt...eZu0fM4lFd2NcRwr3XPksINHaQ-G_xBniIqbw0Ls1jF44-csFCur-kEgU8awapJzKnqDKgw&quot;,
   e   =&gt; &quot;AQAB&quot;,
   d   =&gt; &quot;X4cTteJY_gn4FYPsXB8rdXi...FLN5EEaG6RoVH-HLKD9Mdx5ooGURknhnrRwUkC7h5fJLMWbFAKLWY2v7B6NqSzUvx0_YSf&quot;,
   p   =&gt; &quot;83i-7IvMGXoMXCskv73TKr8...Z27zvoj6pbUQyLPBQxtPnwD20-60eTmD2ujMt5PoMrm8RmNhVWtjjMmMjOpSicFHjXOuVI&quot;,
   q   =&gt; &quot;3dfOR9cuYq-0S-mkFLzgItg...q3hWeMuG0ouqnb3obLyuqjVZQ1dIrdgTnCdYzBcOW5r37AFXjift_NGiovonzhKpoVVS78&quot;,
   dp  =&gt; &quot;G4sPXkc6Ya9y8oJW9_ILj4...zi_H7TkS8x5SdX3oE0oiYwxIiemTAu0UOa5pgFGyJ4c8t2VF40XRugKTP8akhFo5tA77Qe&quot;,
   dq  =&gt; &quot;s9lAH9fggBsoFR8Oac2R_E...T2kGOhvIllTE1efA6huUvMfBcpn8lqW6vzzYY5SSF7pMd_agI3G8IbpBUb0JiraRNUfLhc&quot;,
   qi  =&gt; &quot;GyM_p6JrXySiz1toFgKbWV...4ypu9bMWx3QJBfm0FoYzUIZEVEcOqwmRN81oDAaaBk0KWGDjJHDdDmFW3AN7I-pux_mHZG&quot;,
 };
 my $data = decode_jwt(token=&gt;$t, key=&gt;$rsa_priv);
</pre>
<p>Examples with ECC keys:</p>

<pre> my $pem_key_string = &lt;&lt;'EOF';
 -----BEGIN EC PRIVATE KEY-----
 MHcCAQEEIBG1c3z52T8XwMsahGVdOZWgKCQJfv+l7djuJjgetdbDoAoGCCqGSM49
 AwEHoUQDQgAEoBUyo8CQAFPeYPvv78ylh5MwFZjTCLQeb042TjiMJxG+9DLFmRSM
 lBQ9T/RsLLc+PmpB1+7yPAR+oR5gZn3kJQ==
 -----END EC PRIVATE KEY-----
 EOF
 my $jwk_key_json_string = '{&quot;kty&quot;:&quot;EC&quot;,&quot;crv&quot;:&quot;P-256&quot;,&quot;x&quot;:&quot;MKB..7D4&quot;,&quot;y&quot;:&quot;4Et..FyM&quot;}';
 #a reference to SCALAR string with PEM or DER or JSON/JWK data,
 my $data = decode_jwt(token=&gt;$t, key=&gt;\$pem_key_string);
 my $data = decode_jwt(token=&gt;$t, key=&gt;\$der_key_string);
 my $data = decode_jwt(token=&gt;$t, key=&gt;\$jwk_key_json_string);
 #instance of Crypt::PK::ECC
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::PK::ECC-&gt;new('keyfile.pem'));
 my $data = decode_jwt(token=&gt;$t, key=&gt;Crypt::PK::ECC-&gt;new(\$pem_key_string));
 #perl HASH ref with JWK structure (key type 'EC')
 my $ecc_priv = {
   kty =&gt; &quot;EC&quot;,
   crv =&gt; &quot;P-256&quot;,
   x   =&gt; &quot;MKBCTNIcKUSDii11ySs3526iDZ8AiTo7Tu6KPAqv7D4&quot;,
   y   =&gt; &quot;4Etl6SRW2YiLUrN5vfvVHuhp7x8PxltmWWlbbM4IFyM&quot;,
   d   =&gt; &quot;870MB6gfuTJ4HtUnUvYMyJpr5eUZNP4Bk43bVdj3eAE&quot;,
 };
 my $data = decode_jwt(token=&gt;$t, key=&gt;$ecc_priv);
</pre> <dl> 
<dt>keypass</dt> 
<dd>Optional. When the &quot;key&quot; parameter is an encrypted private RSA or ECC key (PEM/DER), this parameter holds the password used to decrypt it.</dd> 
<dt>kid_keys</dt> 
<dd>This parameter can be either a JWK Set JSON string (see RFC7517) or a perl HASH ref with JWK Set structure like this:  <pre>  my $keylist = {
    keys =&gt; [
      { kid=&gt;&quot;key1&quot;, kty=&gt;&quot;oct&quot;, k=&gt;&quot;GawgguFyGrWKav7AX4VKUg&quot; },
      { kid=&gt;&quot;key2&quot;, kty=&gt;&quot;oct&quot;, k=&gt;&quot;ulxLGy4XqhbpkR5ObGh1gX&quot; },
    ]
  };
  my $payload = decode_jwt(token=&gt;$t, kid_keys=&gt;$keylist);
    </pre> <p>You can use &quot;export_key_jwk&quot; in Crypt::PK::RSA to generate a JWK for RSA:</p>  <pre>  my $pubkey = Crypt::PK::RSA-&gt;new('rs256-4096-public.pem');
  my $jwk_hash = $pubkey-&gt;export_key_jwk('public', 1);
  $jwk_hash-&gt;{kid} = 'key1';
  my $keylist = {
    keys =&gt; [
      $jwk_hash,
    ]
  };
    </pre> <p>The structure described above is used e.g. by &lt;https://www.googleapis.com/oauth2/v2/certs&gt;</p>  <pre>  use Mojo::UserAgent;
  my $ua = Mojo::UserAgent-&gt;new;
  my $google_keys = $ua-&gt;get('https://www.googleapis.com/oauth2/v2/certs')-&gt;result-&gt;json;
  my $payload = decode_jwt(token =&gt; $t, kid_keys =&gt; $google_keys);
    </pre> <p><b>Since: 0.019</b> An alternative structure (used e.g. by &lt;https://www.googleapis.com/oauth2/v1/certs&gt;) is also accepted:</p>  <pre>  use LWP::Simple;
  my $google_certs = get('https://www.googleapis.com/oauth2/v1/certs');
  my $payload = decode_jwt(token =&gt; $t, kid_keys =&gt; $google_certs);
    </pre> <p>When the token header contains a &quot;kid&quot; item, the corresponding key is looked up in the &quot;kid_keys&quot; list and used for token decoding (you do not need to pass the explicit key via the &quot;key&quot; parameter). Add a &quot;kid&quot; header on the encode side via &quot;extra_headers&quot;.</p> <p><b>INCOMPATIBLE CHANGE Since: 0.023</b> When &quot;kid_keys&quot; is specified, decoding croaks if the token header does not contain a &quot;kid&quot; value or if the &quot;kid&quot; was not found in &quot;kid_keys&quot;.</p> </dd> 
<dt>key_from_jwk_header</dt> 
<dd><b>Since: 0.023</b> <p>1 - use &quot;jwk&quot; header value for validating JWS signature if neither &quot;key&quot; nor &quot;kid_keys&quot; specified, <b>BEWARE: DANGEROUS, INSECURE.</b></p> <p>0 (default) - ignore &quot;jwk&quot; header value when validating JWS signature</p> <p>Keep in mind that enabling &quot;key_from_jwk_header&quot; requires the &quot;jwk&quot; header to exist and to be a valid RSA/ECDSA public key (otherwise it croaks).</p> </dd> 
<dt>allow_none</dt> 
<dd>1 - accept JWS tokens with &quot;none&quot; 'alg' header value (which means that token has no signature), <b>BEWARE: DANGEROUS, INSECURE.</b> <p>0 (default) - do not allow JWS with &quot;none&quot; 'alg' header value</p> </dd> 
<dt>ignore_signature</dt> 
<dd>1 - do not check signature on JWS tokens, <b>BEWARE: DANGEROUS, INSECURE.</b> <p>0 (default) - check signature on JWS tokens</p> </dd> 
<dt>accepted_alg</dt> 
<dd><b>Since: 0.038</b> <b>SECURITY:</b> strongly recommended. Pinning &quot;accepted_alg&quot; to the algorithm (or family) you actually expect prevents &quot;alg confusion&quot; attacks where a forged token swaps the &quot;alg&quot; header to a different family - see the SECURITY note under &quot;key&quot;. <p>Accepted value types:</p> </dd>
</dl> <ul> <li>&quot;undef&quot; (default) - accept all &quot;alg&quot; algorithms except &quot;none&quot; (for accepting &quot;none&quot; use &quot;allow_none&quot;)</li> <li>Scalar string - the single accepted &quot;alg&quot; name</li> <li>ARRAY ref - list of accepted &quot;alg&quot; names</li> <li>&quot;Regexp&quot; - the &quot;alg&quot; value must match this regexp</li>
</ul> <p>Example:</p>

<pre>  my $payload = decode_jwt(token=&gt;$t, key=&gt;$k, accepted_alg=&gt;'HS256');
  my $payload = decode_jwt(token=&gt;$t, key=&gt;$k, accepted_alg=&gt;['HS256','HS384']);
  my $payload = decode_jwt(token=&gt;$t, key=&gt;$k, accepted_alg=&gt;qr/^HS(256|384|512)$/);
</pre>
<p><b>INCOMPATIBLE CHANGE Since: 0.038</b> Any other argument type (HASH ref, CODE ref, GLOB ref, etc.) now croaks at decode time; previously such typos silently became no-ops on the JWE side.</p> <dl> 
<dt>accepted_enc</dt> 
<dd>JWE only. Restricts which content-encryption algorithms are accepted. <p>Accepted value types (same shape as &quot;accepted_alg&quot;):</p> </dd>
</dl> <ul> <li>&quot;undef&quot; (default) - accept all &quot;enc&quot; algorithms</li> <li>Scalar string - the single accepted &quot;enc&quot; name</li> <li>ARRAY ref - list of accepted &quot;enc&quot; names</li> <li>&quot;Regexp&quot; - the &quot;enc&quot; value must match this regexp</li>
</ul> <p>Example:</p>

<pre>  my $payload = decode_jwt(token=&gt;$t, key=&gt;$k, accepted_enc=&gt;'A192GCM');
  my $payload = decode_jwt(token=&gt;$t, key=&gt;$k, accepted_enc=&gt;['A192GCM','A256GCM']);
  my $payload = decode_jwt(token=&gt;$t, key=&gt;$k, accepted_enc=&gt;qr/^A(128|192|256)GCM$/);
</pre> <dl> 
<dt>decode_payload</dt> 
<dd>0 - do not decode payload, return it as a raw string (octets). <p>1 - decode payload from JSON string, return it as perl hash ref (or array ref) - decode_json failure means fatal error (croak).</p> <p>&quot;undef&quot; (default) - if possible decode payload from JSON string, if decode_json fails return payload as a raw string (octets).</p> </dd> 
<dt>decode_header</dt> 
<dd>0 (default) - &quot;decode_jwt&quot; returns just the decoded payload (scalar context). <p>1 - &quot;decode_jwt&quot; returns &quot;($header, $payload)&quot;; useful when you need to inspect the JWT header (e.g. &quot;alg&quot;, &quot;kid&quot;, &quot;typ&quot;).</p>  <pre> my $payload            = decode_jwt(token=&gt;$t, key=&gt;$k);
 my ($header, $payload) = decode_jwt(token=&gt;$t, key=&gt;$k, decode_header=&gt;1);
    </pre> </dd> 
<dt>verify_iss</dt> 
<dd><b>INCOMPATIBLE CHANGE Since: 0.024</b> If &quot;verify_iss&quot; is specified and the &quot;iss&quot; (Issuer) claim is completely missing, verification fails. <p>&quot;CODE ref&quot; - subroutine (with 'iss' claim value passed as argument) should return &quot;true&quot; otherwise verification fails</p> <p>&quot;Regexp ref&quot; - 'iss' claim value has to match given regexp otherwise verification fails</p> <p>&quot;Scalar&quot; - 'iss' claim value has to be equal to given string. <b>Since: 0.029</b></p> <p>&quot;undef&quot; (default) - do not verify 'iss' claim</p> </dd> 
<dt>verify_aud</dt> 
<dd><b>INCOMPATIBLE CHANGE Since: 0.024</b> If &quot;verify_aud&quot; is specified and the &quot;aud&quot; (Audience) claim is completely missing, verification fails. <p>&quot;CODE ref&quot; - subroutine (with 'aud' claim value passed as argument) should return &quot;true&quot; otherwise verification fails</p> <p>&quot;Regexp ref&quot; - 'aud' claim value has to match given regexp otherwise verification fails</p> <p>&quot;Scalar&quot; - 'aud' claim value has to be equal to given string. <b>Since: 0.029</b></p> <p>&quot;undef&quot; (default) - do not verify 'aud' claim</p> <p><b>Since: 0.036</b> The &quot;aud&quot; claim may also be an array of strings. The check succeeds if at least one array element matches; the configured check (CODE, Regexp, Scalar) is applied individually to each element.</p> </dd> 
<dt>verify_sub</dt> 
<dd><b>INCOMPATIBLE CHANGE Since: 0.024</b> If &quot;verify_sub&quot; is specified and the &quot;sub&quot; (Subject) claim is completely missing, verification fails. <p>&quot;CODE ref&quot; - subroutine (with 'sub' claim value passed as argument) should return &quot;true&quot; otherwise verification fails</p> <p>&quot;Regexp ref&quot; - 'sub' claim value has to match given regexp otherwise verification fails</p> <p>&quot;Scalar&quot; - 'sub' claim value has to be equal to given string. <b>Since: 0.029</b></p> <p>&quot;undef&quot; (default) - do not verify 'sub' claim</p> </dd> 
<dt>verify_jti</dt> 
<dd><b>INCOMPATIBLE CHANGE Since: 0.024</b> If &quot;verify_jti&quot; is specified and the &quot;jti&quot; (JWT ID) claim is completely missing, verification fails. <p>&quot;CODE ref&quot; - subroutine (with 'jti' claim value passed as argument) should return &quot;true&quot; otherwise verification fails</p> <p>&quot;Regexp ref&quot; - 'jti' claim value has to match given regexp otherwise verification fails</p> <p>&quot;Scalar&quot; - 'jti' claim value has to be equal to given string. <b>Since: 0.029</b></p> <p>&quot;undef&quot; (default) - do not verify 'jti' claim</p> </dd> 
<dt>verify_iat</dt> 
<dd><b>NOTE:</b> &quot;verify_iat&quot; is asymmetric with &quot;verify_nbf&quot;/&quot;verify_exp&quot;. Omitting the key entirely (the true default) means &quot;no iat check&quot;. Passing &quot;verify_iat =&gt; undef&quot; is <b>not</b> the same as omitting it - it explicitly enables the present-but-must-be-valid check below. <p>&quot;undef&quot; - &quot;validate-if-present&quot; mode: if the payload contains an 'iat' claim it must not be in the future (modulo &quot;leeway&quot;), otherwise verification croaks; if 'iat' is absent, no error is raised. Useful when you want to honor an issuer's 'iat' when they provide one but not insist on it being there.</p> <p>0 - ignore 'iat' claim (same as omitting the key)</p> <p>1 - require valid 'iat' claim: payload must contain 'iat' and it must not be in the future (modulo &quot;leeway&quot;); croaks otherwise.</p> <p>If the &quot;verify_iat&quot; key is not passed at all, no iat check is performed regardless of whether the payload contains an 'iat' claim.</p> </dd> 
<dt>verify_nbf</dt> 
<dd>&quot;undef&quot; (default) - Not Before 'nbf' claim must be valid if present <p>0 - ignore 'nbf' claim</p> <p>1 - require valid 'nbf' claim</p> </dd> 
<dt>verify_exp</dt> 
<dd>&quot;undef&quot; (default) - Expiration Time 'exp' claim must be valid if present <p>0 - ignore 'exp' claim</p> <p>1 - require valid 'exp' claim</p> </dd> 
<dt>leeway</dt> 
<dd>Tolerance in seconds related to &quot;verify_exp&quot;, &quot;verify_nbf&quot; and &quot;verify_iat&quot;. Default is 0.</dd> 
<dt>ignore_claims</dt> 
<dd>1 - do not check claims (iat, exp, nbf, iss, aud, sub, jti), <b>BEWARE: DANGEROUS, INSECURE.</b> <p>0 (default) - check claims</p> </dd> 
<dt>verify_typ</dt> 
<dd><b>Since: 0.036</b> <p>&quot;CODE ref&quot; - subroutine (with 'typ' header parameter value passed as argument) should return &quot;true&quot; otherwise verification fails</p> <p>&quot;Regexp ref&quot; - 'typ' header parameter value has to match given regexp otherwise verification fails</p> <p>&quot;Scalar&quot; - 'typ' header parameter value has to be equal to given string</p> <p>&quot;undef&quot; (default) - do not verify 'typ' header parameter</p> </dd> 
<dt>tolerate_padding</dt> 
<dd><b>Since: 0.037</b> (semantics clarified <b>Since: 0.038</b>). Both modes accept tokens whose segments include trailing &quot;=&quot; Base64 padding characters (which are not produced by spec-compliant encoders); they differ only in what gets fed to the signature check. <p>0 (default) - strip &quot;=&quot; padding from each segment <b>before</b> computing the signature input. Compatible with the strict RFC 7515 producer (no padding signed). If the producer signed the <i>padded</i> form, signature verification will fail in this mode.</p> <p>1 - keep &quot;=&quot; padding as part of the signature input. Required to verify tokens produced by libraries (some Java implementations) that include padding in the bytes that were signed.</p> </dd>
</dl> <h3>encode_jwt</h3>
<pre> my $token = encode_jwt(%named_args);
</pre>
<p>Returns the encoded JWT as a string - either compact serialization (the default; three or five &quot;.&quot;-separated segments) or flattened JSON serialization (when &quot;serialization =&gt; 'flattened'&quot;; a JSON object). Croaks on bad arguments or unsupported algorithm combinations.</p>
<p>Named arguments:</p>
<dl> 
<dt>payload</dt> 
<dd>Mandatory. Accepts a string (raw bytes), a HASH ref, or an ARRAY ref. HASH ref and ARRAY ref payloads are serialized as JSON strings; string payloads are passed through verbatim.  <pre> my $token = encode_jwt(payload=&gt;&quot;any raw data&quot;,  key=&gt;$k, alg=&gt;'HS256');
 my $token = encode_jwt(payload=&gt;{a=&gt;1, b=&gt;2},    key=&gt;$k, alg=&gt;'HS256');
 my $token = encode_jwt(payload=&gt;[11,22,33,44],   key=&gt;$k, alg=&gt;'HS256');
    </pre> </dd> 
<dt>alg</dt> 
<dd>The 'alg' header value is mandatory for both JWE and JWS tokens. <p>Supported JWE 'alg' algorithms:</p>  <pre> dir
 A128KW
 A192KW
 A256KW
 A128GCMKW
 A192GCMKW
 A256GCMKW
 PBES2-HS256+A128KW
 PBES2-HS384+A192KW
 PBES2-HS512+A256KW
 RSA-OAEP
 RSA-OAEP-256
 RSA1_5
 ECDH-ES+A128KW
 ECDH-ES+A192KW
 ECDH-ES+A256KW
 ECDH-ES
    </pre> <p>Supported JWS algorithms:</p>  <pre> none   ...  no integrity (NOTE: disabled by default)
 HS256  ...  HMAC+SHA256 integrity
 HS384  ...  HMAC+SHA384 integrity
 HS512  ...  HMAC+SHA512 integrity
 RS256  ...  RSA+PKCS1-V1_5 + SHA256 signature
 RS384  ...  RSA+PKCS1-V1_5 + SHA384 signature
 RS512  ...  RSA+PKCS1-V1_5 + SHA512 signature
 PS256  ...  RSA+PSS + SHA256 signature
 PS384  ...  RSA+PSS + SHA384 signature
 PS512  ...  RSA+PSS + SHA512 signature
 ES256  ...  ECDSA + SHA256 signature
 ES256K ...  ECDSA + SHA256 signature
 ES384  ...  ECDSA + SHA384 signature
 ES512  ...  ECDSA + SHA512 signature
 EdDSA  ...  Ed25519 signature
    </pre> </dd> 
<dt>enc</dt> 
<dd>The 'enc' header is mandatory for JWE tokens. <p>Supported 'enc' algorithms:</p>  <pre> A128GCM
 A192GCM
 A256GCM
 A128CBC-HS256
 A192CBC-HS384
 A256CBC-HS512
    </pre> </dd> 
<dt>key</dt> 
<dd>A key used for token encryption (JWE) or token signing (JWS). The value depends on &quot;alg&quot; token header value.  <pre> JWS alg header      key value
 ------------------  ----------------------------------
 none                no key required
 HS256               string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 HS384               same as HS256
 HS512               same as HS256
 RS256               private RSA key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     object: Crypt::PK::RSA, Crypt::OpenSSL::RSA, Crypt::X509 or Crypt::OpenSSL::X509
 RS384               private RSA key, see RS256
 RS512               private RSA key, see RS256
 PS256               private RSA key, see RS256
 PS384               private RSA key, see RS256
 PS512               private RSA key, see RS256
 ES256               private ECC key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     an instance of Crypt::PK::ECC
 ES256K              private ECC key, see ES256
 ES384               private ECC key, see ES256
 ES512               private ECC key, see ES256
 EdDSA               private Ed25519 key
 JWE alg header      key value
 ------------------  ----------------------------------
 dir                 string (raw octets) or perl HASH ref with JWK, kty=&gt;'oct', length depends on 'enc' algorithm
 A128KW              string (raw octets) 16 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A192KW              string (raw octets) 24 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A256KW              string (raw octets) 32 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A128GCMKW           string (raw octets) 16 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A192GCMKW           string (raw octets) 24 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 A256GCMKW           string (raw octets) 32 bytes (or perl HASH ref with JWK, kty=&gt;'oct')
 PBES2-HS256+A128KW  string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 PBES2-HS384+A192KW  string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 PBES2-HS512+A256KW  string (raw octets) of any length (or perl HASH ref with JWK, kty=&gt;'oct')
 RSA-OAEP            public RSA key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     an instance of Crypt::PK::RSA or Crypt::OpenSSL::RSA
 RSA-OAEP-256        public RSA key, see RSA-OAEP
 RSA1_5              public RSA key, see RSA-OAEP
 ECDH-ES             public ECC or X25519 key, perl HASH ref with JWK key structure,
                     a reference to SCALAR string with PEM or DER or JSON/JWK data,
                     an instance of Crypt::PK::ECC
 ECDH-ES+A128KW      public ECC or X25519 key, see ECDH-ES
 ECDH-ES+A192KW      public ECC or X25519 key, see ECDH-ES
 ECDH-ES+A256KW      public ECC or X25519 key, see ECDH-ES
    </pre> </dd> 
<dt>keypass</dt> 
<dd>Optional. When the &quot;key&quot; parameter is an encrypted private RSA or ECC key (PEM/DER), this parameter holds the password used to decrypt it.</dd> 
<dt>allow_none</dt> 
<dd>1 - allow JWS with &quot;none&quot; 'alg' header value (which means that token has no signature), <b>BEWARE: DANGEROUS, INSECURE.</b> <p>0 (default) - do not allow JWS with &quot;none&quot; 'alg' header value</p> </dd> 
<dt>extra_headers</dt> 
<dd>This optional parameter may contain a HASH ref with items that will be added to JWT header. <p>If you want to use PBES2-based 'alg' like &quot;PBES2-HS512+A256KW&quot; you can set PBES2 salt len (p2s) in bytes and iteration count (p2c) via &quot;extra_headers&quot; like this:</p>  <pre> my $token = encode_jwt(payload=&gt;$p, key=&gt;$k, alg=&gt;'PBES2-HS512+A256KW', extra_headers=&gt;{p2c=&gt;8000, p2s=&gt;32});
 #NOTE: handling of p2s header is a special case, in the end it is replaced with the generated salt
    </pre> <p>You can also use this to specify a &quot;kid&quot; value (see &quot;kid_keys&quot;):</p>  <pre> my $token = encode_jwt(payload=&gt;$p, key=&gt;$k, alg=&gt;'RS256', extra_headers=&gt;{kid=&gt;'key1'});
    </pre> </dd> 
<dt>unprotected_headers</dt> 
<dd>A HASH ref with additional integrity-unprotected headers (JWS and JWE). Not available for &quot;compact&quot; serialization.</dd> 
<dt>shared_unprotected_headers</dt> 
<dd>A HASH ref with additional integrity-unprotected headers (JWE only). Not available for &quot;compact&quot; serialization.</dd> 
<dt>aad</dt> 
<dd>Additional Authenticated Data: a scalar of arbitrary bytes that is authenticated but not encrypted (JWE only). Not available for &quot;compact&quot; serialization.</dd> 
<dt>serialization</dt> 
<dd>Specify serialization method: &quot;compact&quot; (default) for Compact JWS/JWE serialization or &quot;flattened&quot; for Flattened JWS/JWE JSON serialization. <p>General JSON serialization is not supported yet.</p> </dd> 
<dt>zip</dt> 
<dd>Compression method, currently 'deflate' is the only one supported. &quot;undef&quot; (default) means no compression.  <pre> my $token = encode_jwt(payload=&gt;$p, key=&gt;$k, alg=&gt;'HS256', zip=&gt;'deflate');
 #or define compression level
 my $token = encode_jwt(payload=&gt;$p, key=&gt;$k, alg=&gt;'HS256', zip=&gt;['deflate', 9]);
    </pre> </dd> 
<dt>auto_iat</dt> 
<dd>1 - set the &quot;iat&quot; (Issued At) claim to the current time (epoch seconds since 1970) at the moment of token encoding. <p>0 (default) - do not set the &quot;iat&quot; claim.</p> <p><b>NOTE:</b> takes effect only when the &quot;payload&quot; argument is a HASH ref; silently ignored for string/ARRAY-ref payloads. Same applies to &quot;relative_exp&quot; and &quot;relative_nbf&quot;.</p> </dd> 
<dt>relative_exp</dt> 
<dd>Set the &quot;exp&quot; (Expiration Time) claim to current time + &quot;relative_exp&quot; value (in seconds). See note under &quot;auto_iat&quot; about HASH-ref payloads.</dd> 
<dt>relative_nbf</dt> 
<dd>Set the &quot;nbf&quot; (Not Before) claim to current time + &quot;relative_nbf&quot; value (in seconds). See note under &quot;auto_iat&quot; about HASH-ref payloads.</dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2> <h3>Configuration knobs</h3>
<p>The library exposes four tunable package variables. Set them once at program startup (typically in a &quot;BEGIN&quot; block) before any &quot;encode_jwt&quot;/&quot;decode_jwt&quot; call.</p>
<dl> 
<dt>$Crypt::JWT::MAX_PBES2_ITER (default &quot;3_000_000&quot;)</dt> 
<dd>Maximum accepted PBES2 &quot;p2c&quot; (iteration count) on decode. Caps CPU time spent on PBKDF2 for an attacker-controlled token. <b>Since: 0.038</b></dd> 
<dt>$Crypt::JWT::MAX_INFLATED_SIZE (default &quot;10 * 1024 * 1024&quot;)</dt> 
<dd>Maximum size (in bytes) of a payload after &quot;zip=DEF&quot; inflation. Caps memory blow-up from &quot;zip-bomb&quot; tokens. <b>Since: 0.038</b></dd> 
<dt>$Crypt::JWT::MIN_HMAC_KEY_LEN (default 4)</dt> 
<dd>Minimum HMAC key length (bytes) for HS256/384/512. See &quot;Key-strength minimums&quot; below for the rationale and recommended override values. <b>Since: 0.038</b></dd> 
<dt>$Crypt::JWT::MIN_RSA_BITS (default 2048)</dt> 
<dd>Minimum RSA modulus size (bits). Applies to all RSA-based algorithms (RS256/384/512, PS256/384/512, RSA-OAEP, RSA-OAEP-256, RSA1_5). <b>Since: 0.038</b></dd>
</dl> <h3>Key-strength minimums</h3>
<p>The library enforces the following minimums; tokens that try to sign or verify with weaker keys are rejected with a croak. Both knobs are package variables and can be tuned at startup if a deployer has a stricter or looser policy.</p>
<ul> <li><b>HMAC keys for HS&lt;n&gt;:</b> minimum length <b>4 bytes</b> (overridable via $Crypt::JWT::MIN_HMAC_KEY_LEN). Applies to &quot;encode_jwt&quot; and &quot;decode_jwt&quot; on the HS256 / HS384 / HS512 paths. Tokens that try to sign or verify with a shorter key are rejected with a croak. <p><b>CAUTION:</b> this default is intentionally <b>much lower</b> than RFC 7518 section 3.2, which requires the key to be at least the size of the hash output (32 / 48 / 64 bytes for HS256 / HS384 / HS512). The 4-byte floor is a backward-compatibility compromise - the library has long accepted short keys and many existing deployments rely on that - that just blocks the most trivially weak keys (single characters, two-letter strings) while leaving the policy decision in the deployer's hands. Cryptographically, HMAC security is bounded by the entropy of the key: 16 random bytes (128 bits) is the smallest size that gives a comfortable security margin against brute-force key recovery; below that you start losing real security.</p> </li> <li><b>RSA modulus size:</b> minimum <b>2048 bits</b> (overridable via $Crypt::JWT::MIN_RSA_BITS). Applies to RS256/384/512, PS256/384/512, RSA-OAEP, RSA-OAEP-256, and RSA1_5 - both signing/encryption and verification/decryption. RSA keys with smaller moduli are rejected. This matches RFC 7518 section 3.3: &quot;A key of size 2048 bits or larger MUST be used with these algorithms&quot;.</li>
</ul> <h2>SEE ALSO</h2>
<p>Crypt::Cipher::AES, Crypt::AuthEnc::GCM, Crypt::PK::RSA, Crypt::PK::ECC, Crypt::KeyDerivation, Crypt::KeyWrap</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015-2026 DCIT, a.s. &lt;https://www.dcit.cz&gt; / Karel Miko</p>
