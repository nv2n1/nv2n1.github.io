---
title: "Crypt::PRNG(3)"
name: "crypt-prng"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-prng/"
description: "Crypt::PRNG – Cryptographically secure random number generator"
---

<p>Crypt::PRNG – Cryptographically secure random number generator</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::PRNG qw(random_bytes random_bytes_hex random_bytes_b64 random_bytes_b64u
                      random_string random_string_from rand irand);
   my $octets = random_bytes(45);
   my $hex_string = random_bytes_hex(45);
   my $base64_string = random_bytes_b64(45);
   my $base64url_string = random_bytes_b64u(45);
   my $alphanumeric_string = random_string(30);
   my $string = random_string_from('ACGT', 64);
   my $floating_point_number_0_to_1 = rand;
   my $floating_point_number_0_to_88 = rand(88);
   my $unsigned_32bit_int = irand;
   ### OO interface:
   use Crypt::PRNG;
   my $prng = Crypt::PRNG-&gt;new;  # defaults to ChaCha20
   my $rc4_prng = Crypt::PRNG-&gt;new("RC4");
   my $seeded_prng = Crypt::PRNG-&gt;new("RC4", "some data used for seeding PRNG");
   my $octets = $prng-&gt;bytes(45);
   my $hex_string = $prng-&gt;bytes_hex(45);
   my $base64_string = $prng-&gt;bytes_b64(45);
   my $base64url_string = $prng-&gt;bytes_b64u(45);
   my $alphanumeric_string = $prng-&gt;string(30);
   my $string = $prng-&gt;string_from('ACGT', 64);
   my $floating_point_number_0_to_1 = $prng-&gt;double;
   my $floating_point_number_0_to_88 = $prng-&gt;double(88);
   my $unsigned_32bit_int = $prng-&gt;int32;</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to several pseudo-random number generators (thread-safe and fork-safe). The default algorithm is ChaCha20.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::PRNG qw(random_bytes random_string);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::PRNG ':all';
</pre> <h2>FUNCTIONS</h2>
<p>For all &quot;random_bytes*&quot; functions and the corresponding &quot;bytes*&quot; methods, $length must not be greater than 1000000000.</p> <h3>random_bytes</h3>
<pre>   my $octets = random_bytes($length);
   # $length .. [integer] number of random bytes to generate
</pre>
<p>Returns $length random octets as a binary string.</p> <h3>random_bytes_hex</h3>
<pre>   my $hex_string = random_bytes_hex($length);
   # $length .. [integer] number of random bytes (output string will be 2x longer)
</pre>
<p>Returns $length random octets encoded as a lowercase hexadecimal string.</p> <h3>random_bytes_b64</h3>
<pre>   my $base64_string = random_bytes_b64($length);
   # $length .. [integer] number of random bytes to encode
</pre>
<p>Returns $length random octets encoded as a Base64 string.</p> <h3>random_bytes_b64u</h3>
<pre>   my $base64url_string = random_bytes_b64u($length);
   # $length .. [integer] number of random bytes to encode
</pre>
<p>Returns $length random octets encoded as a Base64 URL-safe string (RFC 4648 section 5).</p> <h3>random_string_from</h3>
<pre>   my $string = random_string_from($range, $length);
   # $range  .. [string] alphabet of allowed characters
   # $length .. [integer] optional, number of characters (DEFAULT: 20)
   #e.g.
   my $dna_string = random_string_from(&quot;ABCD&quot;, 10);
</pre>
<p>Returns a random string of $length characters chosen from $range. The alphabet must contain between 1 and 65536 characters; longer alphabets return &quot;undef&quot;.</p> <h3>random_string</h3>
<pre>   my $alphanumeric_string = random_string($length);
   # $length .. [integer] optional, number of characters (DEFAULT: 20)
   #or
   my $default_alphanumeric_string = random_string;  # default length = 20
</pre>
<p>Like &quot;random_string_from&quot;, but $range is fixed to 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'.</p> <h3>rand</h3>
<pre>   my $n = rand;
   #or
   my $limited_n = rand($limit);
   # $limit .. [number] optional, upper bound (exclusive)
</pre>
<p>Returns a random floating-point number in the range &quot;[0,1)&quot; if called without an argument, or &quot;[0,$limit)&quot; if $limit is given. If $limit is 0, this behaves as if no limit was given and returns a value in &quot;[0,1)&quot;, matching Perl's built-in &quot;rand&quot;.</p> <h3>irand</h3>
<pre>   my $i = irand;
</pre>
<p>Returns a random unsigned 32-bit integer in the range &quot;0 .. 0xFFFFFFFF&quot;.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $prng is an existing PRNG object created via &quot;new&quot;, for example:</p>

<pre>   my $prng = Crypt::PRNG-&gt;new;
</pre> <h3>new</h3>
<pre>   my $prng = Crypt::PRNG-&gt;new;  # defaults to ChaCha20
   #or
   my $prng = Crypt::PRNG-&gt;new($alg);
   #or
   my $prng = Crypt::PRNG-&gt;new($alg, $seed);
   # $alg  ... [string] algorithm name: 'ChaCha20' (DEFAULT), 'Fortuna', 'RC4' (legacy; compatibility only), 'Sober128' or 'Yarrow'
   # $seed ... [binary string] optional, initial entropy for seeding the PRNG
</pre>
<p>If $seed is not given, the PRNG is automatically seeded with 40 bytes obtained via libtomcrypt's rng_get_bytes() platform RNG logic.</p>
<p>If $seed is specified it must be non-empty for all algorithms. RC4 is provided for legacy compatibility only, is not recommended for new designs, and requires a seed of at least 5 bytes.</p> <h3>add_entropy</h3>
<pre>  my $prng = Crypt::PRNG-&gt;new;
  $prng-&gt;add_entropy($random_data);
  #or
  $prng-&gt;add_entropy();
</pre>
<p>If called without parameter it uses 40 bytes obtained via libtomcrypt's rng_get_bytes() platform RNG logic.</p>
<p><b>Note:</b> You probably do not need this function. The module seeds itself on initialization and reseeds after fork and thread creation.</p> <h3>bytes</h3>
<pre>   my $octets = $prng-&gt;bytes($length);
</pre>
<p>See random_bytes</p> <h3>bytes_hex</h3>
<pre>   my $hex_string = $prng-&gt;bytes_hex($length);
</pre>
<p>See random_bytes_hex</p> <h3>bytes_b64</h3>
<pre>   my $base64_string = $prng-&gt;bytes_b64($length);
</pre>
<p>See random_bytes_b64</p> <h3>bytes_b64u</h3>
<pre>   my $base64url_string = $prng-&gt;bytes_b64u($length);
</pre>
<p>See random_bytes_b64u</p> <h3>string</h3>
<pre>   my $alphanumeric_string = $prng-&gt;string($length);
   #or
   my $default_alphanumeric_string = $prng-&gt;string;  # default length = 20
</pre>
<p>See random_string</p> <h3>string_from</h3>
<pre>   my $string = $prng-&gt;string_from($range, $length);  # default length = 20
</pre>
<p>See random_string_from</p> <h3>double</h3>
<pre>   my $n = $prng-&gt;double;
   #or
   my $limited_n = $prng-&gt;double($limit);
</pre>
<p>See rand</p> <h3>int32</h3>
<pre>   my $i = $prng-&gt;int32;
</pre>
<p>See irand</p> <h2>SEE ALSO</h2>
<p>Crypt::PRNG::ChaCha20, Crypt::PRNG::Fortuna, Crypt::PRNG::RC4, Crypt::PRNG::Sober128, Crypt::PRNG::Yarrow</p>
<p>For generating random UUIDs see &quot;random_v4uuid&quot; in Crypt::Misc and &quot;random_v7uuid&quot; in Crypt::Misc.</p>
