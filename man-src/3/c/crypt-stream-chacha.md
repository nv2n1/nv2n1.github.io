---
title: "Crypt::Stream::ChaCha(3)"
name: "crypt-stream-chacha"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-stream-chacha/"
description: "Crypt::Stream::ChaCha – Stream cipher ChaCha"
---

<p>Crypt::Stream::ChaCha – Stream cipher ChaCha</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Stream::ChaCha;
   # encrypt
   my $key = "12345678901234567890123456789012";  # 32 bytes
   my $nonce  = "123456789012";                      # 12 bytes
   my $enc_stream = Crypt::Stream::ChaCha-&gt;new($key, $nonce);
   my $ct = $enc_stream-&gt;crypt("plain message");
   # decrypt
   my $dec_stream = Crypt::Stream::ChaCha-&gt;new($key, $nonce);
   my $pt = $dec_stream-&gt;crypt($ct);</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the ChaCha stream cipher.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $stream is an existing stream object created via &quot;new&quot;, for example:</p>

<pre> my $stream = Crypt::Stream::ChaCha-&gt;new($key, $nonce);
</pre> <h3>new</h3>
<pre> my $stream = Crypt::Stream::ChaCha-&gt;new($key, $nonce);
 #or
 my $stream = Crypt::Stream::ChaCha-&gt;new($key, $nonce, $counter, $rounds);
 # $key     .. [binary string] 32 or 16 bytes
 # $nonce   .. [binary string] 8 or 12 bytes
 # $counter .. [integer] initial counter value (DEFAULT: 0)
 #             for 12-byte nonces the counter must be &lt;= 0xFFFFFFFF
 # $rounds  .. [integer] rounds (DEFAULT: 20)
</pre> <h3>crypt</h3>
<p>Encrypts or decrypts data. The output has the same length as the input. Returns a binary string (raw bytes).</p>
<p>The input is converted using Perl's usual scalar stringification. Passing &quot;undef&quot; is treated as an empty string with the usual warning, and numeric scalars are stringified before processing.</p>

<pre> my $ciphertext = $stream-&gt;crypt($plaintext);
 #or
 my $plaintext = $stream-&gt;crypt($ciphertext);
</pre> <h3>keystream</h3>
<p>Returns $length bytes of raw keystream as a binary string.</p>
<p>The length is taken using Perl's usual numeric coercion. Values that coerce to an oversized unsigned length are rejected as too large.</p>

<pre> my $random_key = $stream-&gt;keystream($length);
</pre> <h3>clone</h3>
<p>Returns a copy of the stream cipher object in its current state.</p>

<pre> my $stream2 = $stream-&gt;clone();
</pre> <h2>SEE ALSO</h2>
<ul> <li>Crypt::Stream::XChaCha, Crypt::Stream::RC4, Crypt::Stream::Sober128, Crypt::Stream::Salsa20, Crypt::Stream::Sosemanuk</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc7539&gt;</li>
</ul>
