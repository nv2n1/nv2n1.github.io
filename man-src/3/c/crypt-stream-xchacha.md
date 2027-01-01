---
title: "Crypt::Stream::XChaCha(3)"
name: "crypt-stream-xchacha"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-stream-xchacha/"
description: "Crypt::Stream::XChaCha – Stream cipher XChaCha20"
---

<p>Crypt::Stream::XChaCha – Stream cipher XChaCha20</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Stream::XChaCha;
   # encrypt
   my $key    = "12345678901234567890123456789012";  # 32 bytes
   my $nonce  = "123456789012345678901234";          # 24 bytes
   my $enc_stream = Crypt::Stream::XChaCha-&gt;new($key, $nonce);
   my $ct = $enc_stream-&gt;crypt("plain message");
   # decrypt
   my $dec_stream = Crypt::Stream::XChaCha-&gt;new($key, $nonce);
   my $pt = $dec_stream-&gt;crypt($ct);</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.089</i></p>
<p>Provides an interface to the XChaCha20 stream cipher, an extended-nonce variant of ChaCha20 using a 192-bit (24-byte) nonce.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $stream is an existing stream object created via &quot;new&quot;, for example:</p>

<pre> my $stream = Crypt::Stream::XChaCha-&gt;new($key, $nonce);
</pre> <h3>new</h3>
<pre> my $stream = Crypt::Stream::XChaCha-&gt;new($key, $nonce);
 #or
 my $stream = Crypt::Stream::XChaCha-&gt;new($key, $nonce, $rounds);
 # $key    .. [binary string] 32 bytes
 # $nonce  .. [binary string] 24 bytes
 # $rounds .. [integer] optional, rounds (DEFAULT: 20)
</pre> <h3>crypt</h3>
<p>Encrypts or decrypts data. The output has the same length as the input. Returns a binary string (raw bytes).</p>
<p>The input is converted using Perl's usual scalar stringification. Passing &quot;undef&quot; is treated as an empty string with the usual warning, and numeric scalars are stringified before processing.</p>

<pre> my $ciphertext = $stream-&gt;crypt($plaintext);
 #or
 my $plaintext = $stream-&gt;crypt($ciphertext);
</pre> <h3>keystream</h3>
<p>Returns $length bytes of raw keystream as a binary string.</p>
<p>The length is taken using Perl's usual numeric coercion. Values that coerce to an oversized unsigned length are rejected as too large.</p>

<pre> my $random_bytes = $stream-&gt;keystream($length);
</pre> <h3>clone</h3>
<p>Returns a copy of the stream cipher object in its current state.</p>

<pre> my $stream2 = $stream-&gt;clone;
</pre> <h2>SEE ALSO</h2>
<ul> <li>Crypt::Stream::ChaCha, Crypt::Stream::XSalsa20</li> <li>&lt;https://datatracker.ietf.org/doc/html/draft-irtf-cfrg-xchacha&gt;</li>
</ul>
