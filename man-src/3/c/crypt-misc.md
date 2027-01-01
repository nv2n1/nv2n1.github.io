---
title: "Crypt::Misc(3)"
name: "crypt-misc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-misc/"
description: "Crypt::Misc – miscellaneous functions related to (or used by) CryptX"
---

<p>Crypt::Misc – miscellaneous functions related to (or used by) CryptX</p> <h2>SYNOPSIS</h2>
<pre><code> use Crypt::Misc ':all';
 my $rawbytes = 'hello world';
 my $filename = 'sample.bin';
 my $pem_data = "-----BEGIN PUBLIC KEY-----\n...\n-----END PUBLIC KEY-----\n";
 my $str1 = 'same';
 my $str2 = 'same';
 # Base64 and Base64 URL-safe functions
 my $base64    = encode_b64($rawbytes);
 my $rawbytes2 = decode_b64($base64);
 my $base64url = encode_b64u($rawbytes);
 my $rawbytes3 = decode_b64u($base64url);
 # read/write file
 my $rawdata = read_rawfile($filename);
 write_rawfile($filename, $rawdata);
 # convert PEM/DER
 my $der_data = pem_to_der($pem_data);
 my $pem_data2 = der_to_pem($der_data, "PUBLIC KEY");
 # others
 die "mismatch" unless slow_eq($str1, $str2);</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a collection of helper functions related to CryptX, but it does not implement cryptography itself.</p>
<p>Most of them are also available in other Perl modules. If you already use CryptX, these helpers can reduce extra dependencies.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Misc qw(read_rawfile write_rawfile slow_eq);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Misc ':all';
</pre> <h2>FUNCTIONS</h2>
<p>All encoding functions (&quot;encode_b64&quot;, &quot;encode_b58b&quot;, etc.) accept a binary string and return an ASCII string. All decoding functions (&quot;decode_b64&quot;, &quot;decode_b58b&quot;, etc.) accept an ASCII string and return a binary string, or &quot;undef&quot; if the input is malformed.</p>
<p>An empty string is considered valid input and decodes to an empty string. &quot;undef&quot; is considered invalid input and results in &quot;undef&quot;. Non-empty input with no actual payload, such as whitespace-only or padding-only input, is also considered malformed and results in &quot;undef&quot;.</p>
<p>The Base64 decoders &quot;decode_b64&quot; and &quot;decode_b64u&quot; also accept otherwise valid payload with embedded whitespace. The other decoder families in this module do not; for them, embedded whitespace is treated as malformed input.</p> <h3>read_rawfile</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> $rawdata = read_rawfile($filename);
</pre>
<p>Reads file $filename into a scalar as binary data, without decoding or transformation.</p> <h3>write_rawfile</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> write_rawfile($filename, $rawdata);
</pre>
<p>Writes $rawdata to file $filename as binary data.</p> <h3>slow_eq</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> if (slow_eq($data1, $data2)) { ... }
</pre>
<p>Compares two strings in constant time to reduce timing side channels. Returns 1 if the strings are equal, 0 if they differ, or &quot;undef&quot; if either argument is &quot;undef&quot;.</p> <h3>pem_to_der</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre>  $der_data = pem_to_der($pem_data);
  #or
  $der_data = pem_to_der($pem_data, $password);
</pre>
<p>Converts PEM to DER. Also supports password-protected PEM data. Returns &quot;undef&quot; if $pem_data cannot be parsed (no valid PEM block found) or if the &quot;BEGIN&quot; / &quot;END&quot; labels do not match. Croaks if the PEM is encrypted but no $password is provided. If an encrypted PEM is supplied with the wrong password, decryption is expected to croak from the underlying cipher/padding layer.</p> <h3>der_to_pem</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre>  $pem_data = der_to_pem($der_data, $header_name);
  #or
  $pem_data = der_to_pem($der_data, $header_name, $password);
  #or
  $pem_data = der_to_pem($der_data, $header_name, $password, $cipher_name);
  # $header_name e.g. &quot;PUBLIC KEY&quot;, &quot;RSA PRIVATE KEY&quot; ...
  # $cipher_name e.g. &quot;DES-EDE3-CBC&quot;, &quot;AES-256-CBC&quot; (DEFAULT) ...
</pre>
<p>Converts DER to PEM. Returns an ASCII PEM string. Also supports password-protected PEM data. Any defined $password, including false-like values like '' or '0', enables PEM encryption.</p>
<p><b>Security note</b>: do not use ECB-based ciphers (e.g. &quot;AES-256-ECB&quot;) for PEM encryption - ECB encrypts each block independently, leaking plaintext structure. Use the default &quot;AES-256-CBC&quot; or another chaining mode (CBC, CFB, OFB).</p>
<p><b>Security note</b>: the traditional PEM encryption format uses a single-iteration MD5-based key derivation which is weak against brute-force. For new applications, prefer PKCS#8 encrypted keys (e.g. via &quot;export_key_pem&quot; in Crypt::PK::RSA) or an independent encryption layer.</p> <h3>random_v4uuid</h3>
<p><i>Since: CryptX-0.031</i></p>

<pre> my $uuid = random_v4uuid();
</pre>
<p>Returns a cryptographically strong version 4 random UUID: &quot;xxxxxxxx-xxxx-4xxx-Yxxx-xxxxxxxxxxxx&quot; where &quot;x&quot; is any hexadecimal digit and &quot;Y&quot; is one of 8, 9, A, B (1000, 1001, 1010, 1011) e.g. &quot;f47ac10b-58cc-4372-a567-0e02b2c3d479&quot;.</p> <h3>is_v4uuid</h3>
<p><i>Since: CryptX-0.031</i></p>

<pre>  if (is_v4uuid($uuid)) {
    ...
  }
</pre>
<p>Checks whether the given $uuid string matches version 4 UUID format with a relaxed variant policy. The variant nibble may be one of 0, 8, 9, &quot;A&quot;, or &quot;B&quot;. Returns 0 (mismatch) or 1 (match).</p> <h3>random_v7uuid</h3>
<p><i>Since: CryptX-0.088</i></p>

<pre> my $uuid = random_v7uuid();
</pre>
<p>Returns a cryptographically strong version 7 time-ordered UUID: &quot;xxxxxxxx-xxxx-7xxx-Yxxx-xxxxxxxxxxxx&quot; where the first 48 bits encode the current Unix time in milliseconds (making UUIDs sortable by generation time), followed by random bits. Ordering is therefore coarse at millisecond granularity only; UUIDs generated within the same millisecond are not guaranteed to be lexicographically monotonic. &quot;Y&quot; is one of 8, 9, A, B (RFC 9562 variant).</p> <h3>is_uuid</h3>
<p><i>Since: CryptX-0.088</i></p>

<pre>  if (is_uuid($uuid)) {
    ...
  }
</pre>
<p>Checks whether $uuid is a validly formatted UUID (any version) in the standard &quot;xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx&quot; form with a relaxed variant policy. The variant nibble may be one of 0, 8, 9, &quot;A&quot;, or &quot;B&quot;. Returns 1 (match) or 0 (mismatch). For a version-specific check see &quot;is_v4uuid&quot;.</p> <h3>increment_octets_le</h3>
<p><i>Since: CryptX-0.048</i></p>

<pre> $octets = increment_octets_le($octets);
</pre>
<p>Treats $octets as a little-endian big number and returns the incremented value.</p> <h3>increment_octets_be</h3>
<p><i>Since: CryptX-0.048</i></p>

<pre> $octets = increment_octets_be($octets);
</pre>
<p>Treats $octets as a big-endian big number and returns the incremented value.</p> <h3>encode_b64</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> $base64string = encode_b64($rawdata);
</pre>
<p>Encodes $rawdata as a Base64 string. No line endings are added.</p> <h3>decode_b64</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> $rawdata = decode_b64($base64string);
</pre>
<p>Decodes a Base64 string.</p> <h3>encode_b64u</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> $base64url_string = encode_b64u($rawdata);
</pre>
<p>Encodes $rawdata as a Base64 URL-safe string. No line endings are added.</p> <h3>decode_b64u</h3>
<p><i>Since: CryptX-0.029</i></p>

<pre> $rawdata = decode_b64u($base64url_string);
</pre>
<p>Decodes a Base64 URL-safe string.</p> <h3>encode_b32r</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b32r($rawdata);
</pre>
<p>Encode bytes into Base32 (rfc4648 alphabet) string, without &quot;=&quot; padding.</p> <h3>decode_b32r</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b32r($string);
</pre>
<p>Decode a Base32 (rfc4648 alphabet) string into bytes.</p> <h3>encode_b32b</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b32b($rawdata);
</pre>
<p>Encode bytes into Base32 (base32hex alphabet) string, without &quot;=&quot; padding.</p> <h3>decode_b32b</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b32b($string);
</pre>
<p>Decode a Base32 (base32hex alphabet) string into bytes.</p> <h3>encode_b32z</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b32z($rawdata);
</pre>
<p>Encode bytes into Base32 (zbase32 alphabet) string.</p> <h3>decode_b32z</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b32z($string);
</pre>
<p>Decode a Base32 (zbase32 alphabet) string into bytes.</p> <h3>encode_b32c</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b32c($rawdata);
</pre>
<p>Encode bytes into Base32 (crockford alphabet) string.</p> <h3>decode_b32c</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b32c($string);
</pre>
<p>Decode a Base32 (crockford alphabet) string into bytes.</p> <h3>encode_b58b</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b58b($rawdata);
</pre>
<p>Encode bytes into Base58 (Bitcoin alphabet) string.</p> <h3>decode_b58b</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b58b($string);
</pre>
<p>Decode a Base58 (Bitcoin alphabet) string into bytes.</p> <h3>encode_b58f</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b58f($rawdata);
</pre>
<p>Encode bytes into Base58 (Flickr alphabet) string.</p> <h3>decode_b58f</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b58f($string);
</pre>
<p>Decode a Base58 (Flickr alphabet) string into bytes.</p> <h3>encode_b58r</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b58r($rawdata);
</pre>
<p>Encode bytes into Base58 (Ripple alphabet) string.</p> <h3>decode_b58r</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b58r($string);
</pre>
<p>Decode a Base58 (Ripple alphabet) string into bytes.</p> <h3>encode_b58t</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b58t($rawdata);
</pre>
<p>Encode bytes into Base58 (Tipple alphabet) string.</p> <h3>decode_b58t</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b58t($string);
</pre>
<p>Decode a Base58 (Tipple alphabet) string into bytes.</p> <h3>encode_b58s</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $string = encode_b58s($rawdata);
</pre>
<p>Encode bytes into Base58 (Stellar alphabet) string.</p> <h3>decode_b58s</h3>
<p><i>Since: CryptX-0.049</i></p>

<pre> $rawdata = decode_b58s($string);
</pre>
<p>Decode a Base58 (Stellar alphabet) string into bytes.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>CryptX</dd>
</dl>
