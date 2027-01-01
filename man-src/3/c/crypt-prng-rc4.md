---
title: "Crypt::PRNG::RC4(3)"
name: "crypt-prng-rc4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-prng-rc4/"
description: "Crypt::PRNG::RC4 – Legacy RC4-based PRNG wrapper"
---

<p>Crypt::PRNG::RC4 – Legacy RC4-based PRNG wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::PRNG::RC4 qw(random_bytes random_bytes_hex random_bytes_b64 random_bytes_b64u random_string random_string_from rand irand);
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
   use Crypt::PRNG::RC4;
   my $prng = Crypt::PRNG::RC4-&gt;new;
   my $seeded_prng = Crypt::PRNG::RC4-&gt;new("some data used for seeding PRNG");
   my $octets = $prng-&gt;bytes(45);
   my $hex_string = $prng-&gt;bytes_hex(45);
   my $base64_string = $prng-&gt;bytes_b64(45);
   my $base64url_string = $prng-&gt;bytes_b64u(45);
   my $alphanumeric_string = $prng-&gt;string(30);
   my $string = $prng-&gt;string_from('ACGT', 64);
   my $floating_point_number_0_to_1 = $prng-&gt;double;
   my $floating_point_number_0_to_88 = $prng-&gt;double(88);
   my $unsigned_32bit_int = $prng-&gt;int32;</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the RC4-based pseudo-random number generator.</p>
<p>This is a thin wrapper around Crypt::PRNG with the algorithm fixed to RC4. All functions and methods accept the same arguments and return the same values as the corresponding Crypt::PRNG entries.</p>
<p>RC4 is provided for compatibility with legacy code only and is not recommended for new designs.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::PRNG::RC4 qw(random_bytes random_string);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::PRNG::RC4 ':all';
</pre> <h2>FUNCTIONS</h2>
<p>All functions below behave exactly like the corresponding Crypt::PRNG functions, but use a hidden &quot;Crypt::PRNG::RC4&quot; object internally.</p> <h3>random_bytes</h3>
<p>See &quot;random_bytes&quot; in Crypt::PRNG.</p> <h3>random_bytes_hex</h3>
<p>See &quot;random_bytes_hex&quot; in Crypt::PRNG.</p> <h3>random_bytes_b64</h3>
<p>See &quot;random_bytes_b64&quot; in Crypt::PRNG.</p> <h3>random_bytes_b64u</h3>
<p>See &quot;random_bytes_b64u&quot; in Crypt::PRNG.</p> <h3>random_string</h3>
<p>See &quot;random_string&quot; in Crypt::PRNG.</p> <h3>random_string_from</h3>
<p>See &quot;random_string_from&quot; in Crypt::PRNG.</p> <h3>rand</h3>
<p>See &quot;rand&quot; in Crypt::PRNG.</p> <h3>irand</h3>
<p>See &quot;irand&quot; in Crypt::PRNG.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $prng is an existing &quot;Crypt::PRNG::RC4&quot; object created via &quot;new&quot;.</p> <h3>new</h3>
<pre> my $prng = Crypt::PRNG::RC4-&gt;new;
 my $seeded_prng = Crypt::PRNG::RC4-&gt;new($seed);
</pre>
<p>Creates a PRNG object using the RC4 algorithm. If $seed is omitted, the object is automatically seeded by the underlying Crypt::PRNG logic. If $seed is provided it must be at least 5 bytes long; empty or shorter seeds fail during initialization.</p> <h3>bytes</h3>
<p>See &quot;bytes&quot; in Crypt::PRNG.</p> <h3>bytes_hex</h3>
<p>See &quot;bytes_hex&quot; in Crypt::PRNG.</p> <h3>bytes_b64</h3>
<p>See &quot;bytes_b64&quot; in Crypt::PRNG.</p> <h3>bytes_b64u</h3>
<p>See &quot;bytes_b64u&quot; in Crypt::PRNG.</p> <h3>string</h3>
<p>See &quot;string&quot; in Crypt::PRNG.</p> <h3>string_from</h3>
<p>See &quot;string_from&quot; in Crypt::PRNG.</p> <h3>double</h3>
<p>See &quot;double&quot; in Crypt::PRNG.</p> <h3>int32</h3>
<p>See &quot;int32&quot; in Crypt::PRNG.</p> <h2>SEE ALSO</h2>
<ul> <li>Crypt::PRNG</li> <li>&lt;https://en.wikipedia.org/wiki/RC4_cipher&gt;</li>
</ul>
