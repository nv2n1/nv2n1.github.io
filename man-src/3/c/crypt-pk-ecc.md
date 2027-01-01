---
title: "Crypt::PK::ECC(3)"
name: "crypt-pk-ecc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-pk-ecc/"
description: "Crypt::PK::ECC – Public key cryptography based on EC"
---

<p>Crypt::PK::ECC – Public key cryptography based on EC</p> <h2>SYNOPSIS</h2>
<pre><code> ### OO interface
 my $message = 'hello world';
 my $alice = Crypt::PK::ECC-&gt;new();
 $alice-&gt;generate_key('secp256r1');
 my $alice_public_der = $alice-&gt;export_key_der('public');
 my $alice_public = Crypt::PK::ECC-&gt;new(\$alice_public_der);
 my $ciphertext = $alice_public-&gt;encrypt($message);
 my $plaintext = $alice-&gt;decrypt($ciphertext);
 my $signature = $alice-&gt;sign_message($message, 'SHA256');
 $alice_public-&gt;verify_message($signature, $message, 'SHA256') or die "ERROR";
 my $bob = Crypt::PK::ECC-&gt;new();
 $bob-&gt;generate_key('secp256r1');
 my $bob_public_der = $bob-&gt;export_key_der('public');
 my $bob_public = Crypt::PK::ECC-&gt;new(\$bob_public_der);
 my $alice_secret = $alice-&gt;shared_secret($bob_public);
 my $bob_secret = $bob-&gt;shared_secret($alice_public);
 my $private_der = $alice-&gt;export_key_der('private');
 my $public_pem = $alice_public-&gt;export_key_pem('public');
 my $public_raw = $alice_public-&gt;export_key_raw('public');</code></pre><h2>DESCRIPTION</h2>
<p>The module provides a set of core ECC functions as well as implementation of ECDSA and ECDH.</p>
<p>Supports elliptic curves &quot;y^2 = x^3 + a*x + b&quot; over prime fields &quot;Fp = Z/pZ&quot; (binary fields not supported).</p>
<p>Legacy function-style wrappers still exist in code for backwards compatibility, but they are intentionally undocumented.</p> <h2>METHODS</h2> <h3>new</h3>
<pre> my $pk = Crypt::PK::ECC-&gt;new();
 #or
 my $source = Crypt::PK::ECC-&gt;new();
 $source-&gt;generate_key('secp256r1');
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::ECC-&gt;new(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::ECC-&gt;new(\$private_pem, 'secret');
</pre>
<p>Passing $filename or &quot;\$buffer&quot; to &quot;new&quot; is equivalent: both forms immediately import the key material into the new object.</p> <h3>generate_key</h3>
<p>Uses Yarrow-based cryptographically strong random number generator seeded with random data taken from &quot;/dev/random&quot; (UNIX) or &quot;CryptGenRandom&quot; (Win32). Returns the object itself (for chaining).</p>

<pre> $pk-&gt;generate_key($curve_name);
 #or
 $pk-&gt;generate_key($hashref_with_curve_params);
</pre>
<p>The following predefined $curve_name values are supported:</p>

<pre> # curves from https://www.rfc-editor.org/rfc/rfc5639
 'brainpoolp160r1'
 'brainpoolp192r1'
 'brainpoolp224r1'
 'brainpoolp256r1'
 'brainpoolp320r1'
 'brainpoolp384r1'
 'brainpoolp512r1'
 # curve from https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024668816
 'frp256v1'
 # curves from https://www.secg.org/sec2-v2.pdf
 'secp112r1'
 'secp112r2'
 'secp128r1'
 'secp128r2'
 'secp160k1'
 'secp160r1'
 'secp160r2'
 'secp192k1'
 'secp192r1'   ... same as nistp192, prime192v1
 'secp224k1'
 'secp224r1'   ... same as nistp224
 'secp256k1'   ... used by Bitcoin
 'secp256r1'   ... same as nistp256, prime256v1
 'secp384r1'   ... same as nistp384
 'secp521r1'   ... same as nistp521
 #curves from https://csrc.nist.gov/pubs/fips/186-4/final
 'nistp192'    ... same as secp192r1, prime192v1
 'nistp224'    ... same as secp224r1
 'nistp256'    ... same as secp256r1, prime256v1
 'nistp384'    ... same as secp384r1
 'nistp521'    ... same as secp521r1
 # curves from ANS X9.62
 'prime192v1'   ... same as nistp192, secp192r1
 'prime192v2'
 'prime192v3'
 'prime239v1'
 'prime239v2'
 'prime239v3'
 'prime256v1'   ... same as nistp256, secp256r1
</pre>
<p>Using custom curve parameters:</p>

<pre> $pk-&gt;generate_key({ prime    =&gt; 'FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFFFFFFFFFFFF',
                     A        =&gt; 'FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFFFFFFFFFFFC',
                     B        =&gt; '22123DC2395A05CAA7423DAECCC94760A7D462256BD56916',
                     Gx       =&gt; '7D29778100C65A1DA1783716588DCE2B8B4AEE8E228F1896',
                     Gy       =&gt; '38A90F22637337334B49DCB66A6DC8F9978ACA7648A943B0',
                     order    =&gt; 'FFFFFFFFFFFFFFFFFFFFFFFF7A62D031C83F4294F640EC13',
                     cofactor =&gt; 1 });
</pre>
<p>See &lt;https://csrc.nist.gov/pubs/fips/186-4/final&gt;, &lt;https://www.secg.org/sec2-v2.pdf&gt;, &lt;https://www.rfc-editor.org/rfc/rfc5639&gt;</p> <h3>import_key</h3>
<p>Loads private or public key in DER or PEM format.</p>

<pre> my $source = Crypt::PK::ECC-&gt;new();
 $source-&gt;generate_key('secp256r1');
 my $public_der = $source-&gt;export_key_der('public');
 my $pub = Crypt::PK::ECC-&gt;new();
 $pub-&gt;import_key(\$public_der);
 my $private_pem = $source-&gt;export_key_pem('private', 'secret', 'AES-256-CBC');
 my $priv = Crypt::PK::ECC-&gt;new();
 $priv-&gt;import_key(\$private_pem, 'secret');
</pre>
<p>The same method also accepts filenames instead of buffers.</p>
<p>Loading private or public keys from a Perl HASH:</p>

<pre> $pk-&gt;import_key($hashref);
 # the $hashref is either a key exported via key2hash
 $pk-&gt;import_key({
      curve_A        =&gt; &quot;FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFC&quot;,
      curve_B        =&gt; &quot;1C97BEFC54BD7A8B65ACF89F81D4D4ADC565FA45&quot;,
      curve_bits     =&gt; 160,
      curve_bytes    =&gt; 20,
      curve_cofactor =&gt; 1,
      curve_Gx       =&gt; &quot;4A96B5688EF573284664698968C38BB913CBFC82&quot;,
      curve_Gy       =&gt; &quot;23A628553168947D59DCC912042351377AC5FB32&quot;,
      curve_order    =&gt; &quot;0100000000000000000001F4C8F927AED3CA752257&quot;,
      curve_prime    =&gt; &quot;FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFF&quot;,
      k              =&gt; &quot;B0EE84A749FE95DF997E33B8F333E12101E824C3&quot;,
      pub_x          =&gt; &quot;5AE1ACE3ED0AEA9707CE5C0BCE014F6A2F15023A&quot;,
      pub_y          =&gt; &quot;895D57E992D0A15F88D6680B27B701F615FCDC0F&quot;,
 });
 # or with the curve defined just by name
 $pk-&gt;import_key({
      curve_name =&gt; &quot;secp160r1&quot;,
      k          =&gt; &quot;B0EE84A749FE95DF997E33B8F333E12101E824C3&quot;,
      pub_x      =&gt; &quot;5AE1ACE3ED0AEA9707CE5C0BCE014F6A2F15023A&quot;,
      pub_y      =&gt; &quot;895D57E992D0A15F88D6680B27B701F615FCDC0F&quot;,
 });
 # or a hash with items corresponding to JWK (JSON Web Key)
 $pk-&gt;import_key({
       kty =&gt; &quot;EC&quot;,
       crv =&gt; &quot;P-256&quot;,
       x   =&gt; &quot;MKBCTNIcKUSDii11ySs3526iDZ8AiTo7Tu6KPAqv7D4&quot;,
       y   =&gt; &quot;4Etl6SRW2YiLUrN5vfvVHuhp7x8PxltmWWlbbM4IFyM&quot;,
       d   =&gt; &quot;870MB6gfuTJ4HtUnUvYMyJpr5eUZNP4Bk43bVdj3eAE&quot;,
 });
</pre>
<p>Supported key formats:</p>

<pre> # all formats can be loaded from a file
 my $pk = Crypt::PK::ECC-&gt;new($filename);
 # or from a buffer containing the key
 my $pk = Crypt::PK::ECC-&gt;new(\$buffer_with_key);
</pre>
<ul> <li>EC private keys with with all curve parameters  <pre> -----BEGIN EC PRIVATE KEY-----
 MIIB+gIBAQQwCKEAcA6cIt6CGfyLKm57LyXWv2PgTjydrHSbvhDJTOl+7bzUW8DS
 rgSdtSPONPq1oIIBWzCCAVcCAQEwPAYHKoZIzj0BAQIxAP//////////////////
 ///////////////////////+/////wAAAAAAAAAA/////zB7BDD/////////////
 /////////////////////////////v////8AAAAAAAAAAP////wEMLMxL6fiPufk
 mI4Fa+P4LRkYHZxu/oFBEgMUCI9QE4daxlY5jYou0Z0qhcjt0+wq7wMVAKM1kmqj
 GaJ6HQCJamdzpIJ6zaxzBGEEqofKIr6LBTeOscce8yCtdG4dO2KLp5uYWfdB4IJU
 KjhVAvJdv1UpbDpUXjhydgq3NhfeSpYmLG9dnpi/kpLcKfj0Hb0omhR86doxE7Xw
 uMAKYLHOHX6BnXpDHXyQ6g5fAjEA////////////////////////////////x2NN
 gfQ3Ld9YGg2ySLCneuzsGWrMxSlzAgEBoWQDYgAEeGyHPLmHcszPQ9MIIYnznpzi
 QbvuJtYSjCqtIGxDfzgcLcc3nCc5tBxo+qX6OJEzcWdDAC0bwplY+9Z9jHR3ylNy
 ovlHoK4ItdWkVO8NH89SLSRyVuOF8N5t3CHIo93B
 -----END EC PRIVATE KEY-----
    </pre> </li> <li>EC private keys with curve defined by OID (short form)  <pre> -----BEGIN EC PRIVATE KEY-----
 MHcCAQEEIBG1c3z52T8XwMsahGVdOZWgKCQJfv+l7djuJjgetdbDoAoGCCqGSM49
 AwEHoUQDQgAEoBUyo8CQAFPeYPvv78ylh5MwFZjTCLQeb042TjiMJxG+9DLFmRSM
 lBQ9T/RsLLc+PmpB1+7yPAR+oR5gZn3kJQ==
 -----END EC PRIVATE KEY-----
    </pre> </li> <li>EC private keys with curve defined by OID + compressed form (supported since: CryptX-0.059)  <pre> -----BEGIN EC PRIVATE KEY-----
 MFcCAQEEIBG1c3z52T8XwMsahGVdOZWgKCQJfv+l7djuJjgetdbDoAoGCCqGSM49
 AwEHoSQDIgADoBUyo8CQAFPeYPvv78ylh5MwFZjTCLQeb042TjiMJxE=
 -----END EC PRIVATE KEY-----
    </pre> </li> <li>EC private keys in password protected PEM format  <pre> -----BEGIN EC PRIVATE KEY-----
 Proc-Type: 4,ENCRYPTED
 DEK-Info: AES-128-CBC,98245C830C9282F7937E13D1D5BA11EC
 0Y85oZ2+BKXYwrkBjsZdj6gnhOAfS5yDVmEsxFCDug+R3+Kw3QvyIfO4MVo9iWoA
 D7wtoRfbt2OlBaLVl553+6QrUoa2DyKf8kLHQs1x1/J7tJOMM4SCXjlrOaToQ0dT
 o7fOnjQjHne16pjgBVqGilY/I79Ab85AnE4uw7vgEucBEiU0d3nrhwuS2Opnhzyx
 009q9VLDPwY2+q7tXjTqnk9mCmQgsiaDJqY09wlauSukYPgVuOJFmi1VdkRSDKYZ
 rUUsQvz6Q6Q+QirSlfHna+NhUgQ2eyhGszwcP6NU8iqIxI+NCwfFVuAzw539yYwS
 8SICczoC/YRlaclayXuomQ==
 -----END EC PRIVATE KEY-----
    </pre> </li> <li>EC public keys with all curve parameters  <pre> -----BEGIN PUBLIC KEY-----
 MIH1MIGuBgcqhkjOPQIBMIGiAgEBMCwGByqGSM49AQECIQD/////////////////
 ///////////////////+///8LzAGBAEABAEHBEEEeb5mfvncu6xVoGKVzocLBwKb
 /NstzijZWfKBWxb4F5hIOtp3JqPEZV2k+/wOEQio/Re0SKaFVBmcR9CP+xDUuAIh
 AP////////////////////66rtzmr0igO7/SXozQNkFBAgEBA0IABITjF/nKK3jg
 pjmBRXKWAv7ekR1Ko/Nb5FFPHXjH0sDrpS7qRxFALwJHv7ylGnekgfKU3vzcewNs
 lvjpBYt0Yg4=
 -----END PUBLIC KEY-----
    </pre> </li> <li>EC public keys with curve defined by OID (short form)  <pre> -----BEGIN PUBLIC KEY-----
 MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEoBUyo8CQAFPeYPvv78ylh5MwFZjT
 CLQeb042TjiMJxG+9DLFmRSMlBQ9T/RsLLc+PmpB1+7yPAR+oR5gZn3kJQ==
 -----END PUBLIC KEY-----
    </pre> </li> <li>EC public keys with curve defined by OID + public point in compressed form (supported since: CryptX-0.059)  <pre> -----BEGIN PUBLIC KEY-----
 MDkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDIgADoBUyo8CQAFPeYPvv78ylh5MwFZjT
 CLQeb042TjiMJxE=
 -----END PUBLIC KEY-----
    </pre> </li> <li>PKCS#8 private keys with all curve parameters  <pre> -----BEGIN PRIVATE KEY-----
 MIIBMAIBADCB0wYHKoZIzj0CATCBxwIBATAkBgcqhkjOPQEBAhkA////////////
 /////////v//////////MEsEGP////////////////////7//////////AQYIhI9
 wjlaBcqnQj2uzMlHYKfUYiVr1WkWAxUAxGloRDXes3jEtlypWR4qV2MFmi4EMQR9
 KXeBAMZaHaF4NxZYjc4ri0rujiKPGJY4qQ8iY3M3M0tJ3LZqbcj5l4rKdkipQ7AC
 GQD///////////////96YtAxyD9ClPZA7BMCAQEEVTBTAgEBBBiKolTGIsTgOCtl
 6dpdos0LvuaExCDFyT6hNAMyAAREwaCX0VY1LZxLW3G75tmft4p9uhc0J7/+NGaP
 DN3Tr7SXkT9+co2a+8KPJhQy10k=
 -----END PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 private keys with curve defined by OID (short form)  <pre> -----BEGIN PRIVATE KEY-----
 MG8CAQAwEwYHKoZIzj0CAQYIKoZIzj0DAQMEVTBTAgEBBBjFP/caeQV4WO3fnWWS
 f917PGzwtypd/t+hNAMyAATSg6pBT7RO6l/p+aKcrFsGuthUdfwJWS5V3NGcVt1b
 lEHQYjWya2YnHaPq/iMFa7A=
 -----END PRIVATE KEY-----
    </pre> </li> <li>PKCS#8 encrypted private keys - password protected keys (supported since: CryptX-0.059)  <pre> -----BEGIN ENCRYPTED PRIVATE KEY-----
 MIGYMBwGCiqGSIb3DQEMAQMwDgQINApjTa6oFl0CAggABHi+59l4d4e6KtG9yci2
 BSC65LEsQSnrnFAExfKptNU1zMFsDLCRvDeDQDbxc6HlfoxyqFL4SmH1g3RvC/Vv
 NfckdL5O2L8MRnM+ljkFtV2Te4fszWcJFdd7KiNOkPpn+7sWLfzQdvhHChLKUzmz
 4INKZyMv/G7VpZ0=
 -----END ENCRYPTED PRIVATE KEY-----
    </pre> </li> <li>EC public key from X509 certificate  <pre> -----BEGIN CERTIFICATE-----
 MIIBdDCCARqgAwIBAgIJAL2BBClDEnnOMAoGCCqGSM49BAMEMBcxFTATBgNVBAMM
 DFRlc3QgQ2VydCBFQzAgFw0xNzEyMzAyMDMzNDFaGA8zMDE3MDUwMjIwMzM0MVow
 FzEVMBMGA1UEAwwMVGVzdCBDZXJ0IEVDMFYwEAYHKoZIzj0CAQYFK4EEAAoDQgAE
 KvkL2r5xZp7RzxLQJK+6tn/7lic+L70e1fmNbHOdxRaRvbK5G0AQWrdsbjJb92Ni
 lCQk2+w/i+VuS2Q3MSR5TaNQME4wHQYDVR0OBBYEFGbJkDyKgaMcIGHS8/WuqIVw
 +R8sMB8GA1UdIwQYMBaAFGbJkDyKgaMcIGHS8/WuqIVw+R8sMAwGA1UdEwQFMAMB
 Af8wCgYIKoZIzj0EAwQDSAAwRQIhAJtOsmrM+gJpImoynAyqTN+7myL71uxd+YeC
 6ze4MnzWAiBQi5/BqEr/SQ1+BC2TPtswvJPRFh2ZvT/6Km3gKoNVXQ==
 -----END CERTIFICATE-----
    </pre> </li> <li>SSH public EC keys  <pre> ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNT...T3xYfJIs=
    </pre> </li> <li>SSH public EC keys (RFC-4716 format)  <pre> ---- BEGIN SSH2 PUBLIC KEY ----
 Comment: &quot;521-bit ECDSA, converted from OpenSSH&quot;
 AAAAE2VjZHNhLXNoYTItbmlzdHA1MjEAAAAIbmlzdHA1MjEAAACFBAFk35srteP9twCwYK
 vU9ovMBi77Dd6lEBPrFaMEb0CZdZ5MC3nSqflGHRWkSbUpjdPdO7cYQNpK9YXHbNSO5hbU
 1gFZgyiGFxwJYYz8NAjedBXMgyH4JWplK5FQm5P5cvaglItC9qkKioUXhCc67YMYBtivXl
 Ue0PgIq6kbHTqbX6+5Nw==
 ---- END SSH2 PUBLIC KEY ----
    </pre> </li> <li>EC private keys in JSON Web Key (JWK) format <p>See &lt;https://www.rfc-editor.org/rfc/rfc7517&gt;</p>  <pre> {
  &quot;kty&quot;:&quot;EC&quot;,
  &quot;crv&quot;:&quot;P-256&quot;,
  &quot;x&quot;:&quot;MKBCTNIcKUSDii11ySs3526iDZ8AiTo7Tu6KPAqv7D4&quot;,
  &quot;y&quot;:&quot;4Etl6SRW2YiLUrN5vfvVHuhp7x8PxltmWWlbbM4IFyM&quot;,
  &quot;d&quot;:&quot;870MB6gfuTJ4HtUnUvYMyJpr5eUZNP4Bk43bVdj3eAE&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li> <li>EC public keys in JSON Web Key (JWK) format  <pre> {
  &quot;kty&quot;:&quot;EC&quot;,
  &quot;crv&quot;:&quot;P-256&quot;,
  &quot;x&quot;:&quot;MKBCTNIcKUSDii11ySs3526iDZ8AiTo7Tu6KPAqv7D4&quot;,
  &quot;y&quot;:&quot;4Etl6SRW2YiLUrN5vfvVHuhp7x8PxltmWWlbbM4IFyM&quot;,
 }
    </pre> <p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> </li>
</ul> <h3>import_key_raw</h3>
<p>Import raw public/private key - can load data exported by &quot;export_key_raw&quot;.</p>

<pre> $pk-&gt;import_key_raw($key, $curve);
 # $key .... [binary string] data exported by export_key_raw()
 # $curve .. [string | hashref] curve name or hashref with curve parameters - same as by generate_key()
</pre> <h3>export_key_der</h3>
<p>Returns the key as a binary DER-encoded string.</p>

<pre> my $private_der = $pk-&gt;export_key_der('private');
 #or
 my $public_der = $pk-&gt;export_key_der('public');
</pre>
<p>Since CryptX-0.36 &quot;export_key_der&quot; can also export keys in a format that does not explicitly contain curve parameters but only curve OID.</p>

<pre> my $private_der = $pk-&gt;export_key_der('private_short');
 #or
 my $public_der = $pk-&gt;export_key_der('public_short');
</pre>
<p>Since CryptX-0.59 &quot;export_key_der&quot; can also export keys in &quot;compressed&quot; format that defines curve by OID + stores public point in compressed form.</p>

<pre> my $private_pem = $pk-&gt;export_key_der('private_compressed');
 #or
 my $public_pem = $pk-&gt;export_key_der('public_compressed');
</pre> <h3>export_key_pem</h3>
<p>Returns the key as a PEM-encoded string (ASCII).</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public');
</pre>
<p>Since CryptX-0.36 &quot;export_key_pem&quot; can also export keys in a format that does not explicitly contain curve parameters but only curve OID.</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private_short');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public_short');
</pre>
<p>Since CryptX-0.59 &quot;export_key_pem&quot; can also export keys in &quot;compressed&quot; format that defines curve by OID + stores public point in compressed form.</p>

<pre> my $private_pem = $pk-&gt;export_key_pem('private_compressed');
 #or
 my $public_pem = $pk-&gt;export_key_pem('public_compressed');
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
<p><i>Since: CryptX-0.022</i></p>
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
<p><b>BEWARE:</b> For JWK support you need to have JSON module installed.</p> <h3>export_key_jwk_thumbprint</h3>
<p><i>Since: CryptX-0.031</i></p>
<p>Exports the key's JSON Web Key Thumbprint as a string.</p>
<p>If you don't know what this is, see RFC 7638 &lt;https://www.rfc-editor.org/rfc/rfc7638&gt;.</p>

<pre> my $thumbprint = $pk-&gt;export_key_jwk_thumbprint('SHA256');
</pre> <h3>export_key_raw</h3>
<p>Returns the raw key as a binary string.</p>
<p>Export raw public/private key. Public key is exported in ASN X9.62 format (compressed or uncompressed), private key is exported as raw bytes (padded with leading zeros to have the same size as the ECC curve).</p>

<pre> my $pubkey_octets  = $pk-&gt;export_key_raw('public');
 #or
 my $pubckey_octets = $pk-&gt;export_key_raw('public_compressed');
 #or
 my $privkey_octets = $pk-&gt;export_key_raw('private');
</pre> <h3>encrypt</h3>
<p>Returns the ciphertext as a binary string.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($pub_key_filename);
 my $ct = $pk-&gt;encrypt($message);
 #or
 my $ct = $pk-&gt;encrypt($message, $hash_name);
 # $hash_name .. [string] 'SHA1' (DEFAULT), 'SHA256' or any other hash supported by Crypt::Digest
</pre> <h3>decrypt</h3>
<p>Returns the plaintext as a binary string.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
 my $pt = $pk-&gt;decrypt($ciphertext);
</pre> <h3>sign_message</h3>
<p>Returns the signature as a binary string.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_message($message);
 #or
 my $signature = $pk-&gt;sign_message($message, $hash_name);
 # $hash_name .. [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
</pre>
<p><b>BEWARE:</b> The $hash_name default is 'SHA1' only for backward compatibility. SHA-1 is vulnerable to practical collision attacks and is not safe for signing messages whose content may be influenced by an attacker. Always pass an explicit hash name such as 'SHA256'. The same applies to &quot;verify_message&quot;.</p>
<p>For ECDSA with SHAKE per RFC 8702 &lt;https://www.rfc-editor.org/rfc/rfc8702&gt; use 'SHAKE128' (output 32 bytes) or 'SHAKE256' (output 64 bytes); the fixed output sizes match the ones required by the ecdsa-with-shake128 and ecdsa-with-shake256 OIDs.</p>

<pre> my $sig = $pk-&gt;sign_message($message, 'SHAKE128');   # ecdsa-with-shake128
 my $sig = $pk-&gt;sign_message($message, 'SHAKE256');   # ecdsa-with-shake256
</pre> <h3>sign_message_rfc7518</h3>
<p><i>Since: CryptX-0.024</i></p>
<p>Same as sign_message only the signature format is as defined by &lt;https://www.rfc-editor.org/rfc/rfc7518&gt; (JWA - JSON Web Algorithms).</p>
<p><b>BEWARE:</b> This creates signatures according to the structure that RFC 7518 describes but does not apply the RFC logic for the hashing algorithm selection. You'll still need to specify, e.g., SHA256 for a P-256 key to get a fully RFC-7518-compliant signature.</p> <h3>verify_message</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($pub_key_filename);
 my $valid = $pk-&gt;verify_message($signature, $message);
 #or
 my $valid = $pk-&gt;verify_message($signature, $message, $hash_name);
 # $hash_name .. [string] 'SHA1' (DEFAULT, INSECURE), 'SHA256' or any other hash supported by Crypt::Digest
</pre> <h3>verify_message_rfc7518</h3>
<p><i>Since: CryptX-0.024</i></p>
<p>Same as verify_message only the signature format is as defined by &lt;https://www.rfc-editor.org/rfc/rfc7518&gt; (JWA - JSON Web Algorithms).</p>
<p><b>BEWARE:</b> This verifies signatures according to the structure that RFC 7518 describes but does not apply the RFC logic for the hashing algorithm selection. You'll still need to specify, e.g., SHA256 for a P-256 key to get a fully RFC-7518-compliant signature.</p> <h3>sign_hash</h3>
<p>Returns the signature as a binary string.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_hash($message_hash, $deterministic_hash_name);
 # $deterministic_hash_name .. [string] 'SHA1', 'SHA256' or any other hash supported by Crypt::Digest
 #      in most cases it will be the same as used to create $message_hash, if not provided non-deterministic
 #      signature will be created
</pre>
<p><i>Since: CryptX-0.081</i> - the optional $deterministic_hash_name argument enabling RFC 6979 deterministic signatures.</p> <h3>sign_hash_eth</h3>
<p>Same as sign_hash but returns the signature in Ethereum format: 32-byte &quot;r&quot; value, 32-byte &quot;s&quot; value, 1-byte recovery ID (27 or 28). Total output is always exactly 65 bytes.</p> <h3>sign_hash_rfc7518</h3>
<p><i>Since: CryptX-0.059</i></p>
<p>Same as sign_hash only the signature format is as defined by &lt;https://www.rfc-editor.org/rfc/rfc7518&gt; (JWA - JSON Web Algorithms).</p> <h3>verify_hash</h3>
<p>Returns 1 if the signature is valid, 0 otherwise.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($pub_key_filename);
 my $valid = $pk-&gt;verify_hash($signature, $message_hash);
</pre> <h3>verify_hash_rfc7518</h3>
<p><i>Since: CryptX-0.081</i></p>
<p>Same as verify_hash only the signature format is as defined by &lt;https://www.rfc-editor.org/rfc/rfc7518&gt; (JWA - JSON Web Algorithms).</p> <h3>verify_hash_eth</h3>
<p>Returns 1 if the signature is valid, 0 otherwise. Same as verify_hash but expects the signature in Ethereum format (65 bytes: r || s || recovery_id). Compatible with signatures generated by sign_hash_eth.</p> <h3>recovery_pub_eth</h3>
<p>Alternative method to verify a signature with recovery of the public key. Mainly used in Ethereum-like blockchain networks. This method will recover public key from ECDSA signature in Ethereum format (see sign_hash_eth).</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_hash_eth($message_hash);
 my $pub_key = $pk-&gt;recovery_pub_eth($signature, $message_hash);
</pre> <h3>recovery_pub</h3>
<p>Recovers the public key from an ECDSA signature produced by &quot;sign_hash&quot;. Returns a new Crypt::PK::ECC object containing the recovered public key.</p>
<p>Unlike &quot;recovery_pub_eth&quot;, the standard DER-encoded signature does not embed the recovery identifier, so $recid must be supplied explicitly.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_hash($message_hash);
 my $pub_key = $pk-&gt;recovery_pub($signature, $message_hash, $recid);
 # $signature .... [binary string] binary DER-encoded ECDSA signature (from sign_hash)
 # $message_hash . [binary string] the hash that was signed
 # $recid ........ [integer] recovery identifier, 0 or 1 (selects which of the
 #                 two possible public keys corresponds to the signature)
</pre> <h3>recovery_pub_rfc7518</h3>
<p><i>Since: CryptX-0.059</i></p>
<p>Same as recovery_pub_eth, but compatible with sign_hash_rfc7518 signatures. The main difference is that <b>$recid</b><b></b> is required, because an RFC 7518 signature does not contain the recovery bit, so you must specify it explicitly.</p>

<pre> my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
 my $signature = $pk-&gt;sign_hash_rfc7518($message_hash);
 my $pub_key = $pk-&gt;recovery_pub_rfc7518($signature, $message_hash, $recid);
</pre> <h3>shared_secret</h3>
<p>Returns the shared secret as a binary string (raw bytes).</p>

<pre>  # Alice having her priv key $pk and Bob's public key $pkb
  my $pk  = Crypt::PK::ECC-&gt;new($priv_key_filename);
  my $pkb = Crypt::PK::ECC-&gt;new($pub_key_filename);
  my $shared_secret = $pk-&gt;shared_secret($pkb);
  # Bob having his priv key $pk and Alice's public key $pka
  my $pk = Crypt::PK::ECC-&gt;new($priv_key_filename);
  my $pka = Crypt::PK::ECC-&gt;new($pub_key_filename);
  my $shared_secret = $pk-&gt;shared_secret($pka);  # same value as computed by Alice
</pre> <h3>is_private</h3>
<pre> my $rv = $pk-&gt;is_private;
 # 1 .. private key loaded
 # 0 .. public key loaded
 # undef .. no key loaded
</pre> <h3>size</h3>
<pre> my $size = $pk-&gt;size;
 # returns key size in bytes or undef if no key loaded
</pre> <h3>key2hash</h3>
<p>Returns a hashref with the key components, or &quot;undef&quot; if no key is loaded.</p>

<pre> my $hash = $pk-&gt;key2hash;
 # returns hash like this (or undef if no key loaded):
 {
   size           =&gt; 20, # integer: key (curve) size in bytes
   type           =&gt; 1,  # integer: 1 .. private, 0 .. public
   #curve parameters
   curve_A        =&gt; &quot;FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFC&quot;,
   curve_B        =&gt; &quot;1C97BEFC54BD7A8B65ACF89F81D4D4ADC565FA45&quot;,
   curve_bits     =&gt; 160,
   curve_bytes    =&gt; 20,
   curve_cofactor =&gt; 1,
   curve_Gx       =&gt; &quot;4A96B5688EF573284664698968C38BB913CBFC82&quot;,
   curve_Gy       =&gt; &quot;23A628553168947D59DCC912042351377AC5FB32&quot;,
   curve_name     =&gt; &quot;secp160r1&quot;,
   curve_order    =&gt; &quot;0100000000000000000001F4C8F927AED3CA752257&quot;,
   curve_prime    =&gt; &quot;FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFF&quot;,
   #private key
   k              =&gt; &quot;B0EE84A749FE95DF997E33B8F333E12101E824C3&quot;,
   #public key point coordinates
   pub_x          =&gt; &quot;5AE1ACE3ED0AEA9707CE5C0BCE014F6A2F15023A&quot;,
   pub_y          =&gt; &quot;895D57E992D0A15F88D6680B27B701F615FCDC0F&quot;,
 }
</pre> <h3>curve2hash</h3>
<p><i>Since: CryptX-0.024</i></p>

<pre> my $crv = $pk-&gt;curve2hash;
 # returns a hash that can be passed to: $pk-&gt;generate_key($crv)
 {
   A        =&gt; &quot;FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFC&quot;,
   B        =&gt; &quot;1C97BEFC54BD7A8B65ACF89F81D4D4ADC565FA45&quot;,
   cofactor =&gt; 1,
   Gx       =&gt; &quot;4A96B5688EF573284664698968C38BB913CBFC82&quot;,
   Gy       =&gt; &quot;23A628553168947D59DCC912042351377AC5FB32&quot;,
   order    =&gt; &quot;0100000000000000000001F4C8F927AED3CA752257&quot;,
   prime    =&gt; &quot;FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF7FFFFFFF&quot;,
 }
</pre> <h2>OpenSSL interoperability</h2>
<pre> ### let's have:
 # ECC private key in PEM format - eckey.priv.pem
 # ECC public key in PEM format  - eckey.pub.pem
 # data file to be signed - input.data
</pre> <h3>Sign by OpenSSL, verify by Crypt::PK::ECC</h3>
<p>Create signature (from commandline):</p>

<pre> openssl dgst -sha256 -sign eckey.priv.pem -out input.sha256-ec.sig input.data
</pre>
<p>Verify signature (Perl code):</p>

<pre> use Crypt::PK::ECC;
 use Crypt::Digest 'digest_file';
 use Crypt::Misc 'read_rawfile';
 my $pkec = Crypt::PK::ECC-&gt;new(&quot;eckey.pub.pem&quot;);
 my $signature = read_rawfile(&quot;input.sha256-ec.sig&quot;);
 my $valid = $pkec-&gt;verify_hash($signature, digest_file(&quot;SHA256&quot;, &quot;input.data&quot;));
 print $valid ? &quot;SUCCESS&quot; : &quot;FAILURE&quot;;
</pre> <h3>Sign by Crypt::PK::ECC, verify by OpenSSL</h3>
<p>Create signature (Perl code):</p>

<pre> use Crypt::PK::ECC;
 use Crypt::Digest 'digest_file';
 use Crypt::Misc 'write_rawfile';
 my $pkec = Crypt::PK::ECC-&gt;new(&quot;eckey.priv.pem&quot;);
 my $signature = $pkec-&gt;sign_hash(digest_file(&quot;SHA256&quot;, &quot;input.data&quot;));
 write_rawfile(&quot;input.sha256-ec.sig&quot;, $signature);
</pre>
<p>Verify signature (from commandline):</p>

<pre> openssl dgst -sha256 -verify eckey.pub.pem -signature input.sha256-ec.sig input.data
</pre> <h3>Keys generated by Crypt::PK::ECC</h3>
<p>Generate keys (Perl code):</p>

<pre> use Crypt::PK::ECC;
 use Crypt::Misc 'write_rawfile';
 my $pkec = Crypt::PK::ECC-&gt;new;
 $pkec-&gt;generate_key('secp160k1');
 write_rawfile(&quot;eckey.pub.der&quot;,  $pkec-&gt;export_key_der('public'));
 write_rawfile(&quot;eckey.priv.der&quot;, $pkec-&gt;export_key_der('private'));
 write_rawfile(&quot;eckey.pub.pem&quot;,  $pkec-&gt;export_key_pem('public'));
 write_rawfile(&quot;eckey.priv.pem&quot;, $pkec-&gt;export_key_pem('private'));
 write_rawfile(&quot;eckey-passwd.priv.pem&quot;, $pkec-&gt;export_key_pem('private', 'secret'));
</pre>
<p>Use keys by OpenSSL:</p>

<pre> openssl ec -in eckey.priv.der -text -inform der
 openssl ec -in eckey.priv.pem -text
 openssl ec -in eckey-passwd.priv.pem -text -inform pem -passin pass:secret
 openssl ec -in eckey.pub.der -pubin -text -inform der
 openssl ec -in eckey.pub.pem -pubin -text
</pre> <h3>Keys generated by OpenSSL</h3>
<p>Generate keys:</p>

<pre> openssl ecparam -param_enc explicit -name prime192v3 -genkey -out eckey.priv.pem
 openssl ec -param_enc explicit -in eckey.priv.pem -out eckey.pub.pem -pubout
 openssl ec -param_enc explicit -in eckey.priv.pem -out eckey.priv.der -outform der
 openssl ec -param_enc explicit -in eckey.priv.pem -out eckey.pub.der -outform der -pubout
 openssl ec -param_enc explicit -in eckey.priv.pem -out eckey.privc.der -outform der -conv_form compressed
 openssl ec -param_enc explicit -in eckey.priv.pem -out eckey.pubc.der -outform der -pubout -conv_form compressed
 openssl ec -param_enc explicit -in eckey.priv.pem -passout pass:secret -des3 -out eckey-passwd.priv.pem
</pre>
<p>Load keys (Perl code):</p>

<pre> use Crypt::PK::ECC;
 my $pkec = Crypt::PK::ECC-&gt;new;
 $pkec-&gt;import_key(&quot;eckey.pub.der&quot;);
 $pkec-&gt;import_key(&quot;eckey.pubc.der&quot;);
 $pkec-&gt;import_key(&quot;eckey.priv.der&quot;);
 $pkec-&gt;import_key(&quot;eckey.privc.der&quot;);
 $pkec-&gt;import_key(&quot;eckey.pub.pem&quot;);
 $pkec-&gt;import_key(&quot;eckey.priv.pem&quot;);
 $pkec-&gt;import_key(&quot;eckey-passwd.priv.pem&quot;, &quot;secret&quot;);
</pre> <h2>SEE ALSO</h2>
<ul> <li>&lt;https://en.wikipedia.org/wiki/Elliptic_curve_cryptography&gt;</li> <li>&lt;https://en.wikipedia.org/wiki/Elliptic_curve_Diffie%E2%80%93Hellman&gt;</li> <li>&lt;https://en.wikipedia.org/wiki/ECDSA&gt;</li>
</ul>
