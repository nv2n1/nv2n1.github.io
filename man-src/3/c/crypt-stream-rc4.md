---
title: "Crypt::Stream::RC4(3)"
name: "crypt-stream-rc4"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-stream-rc4/"
description: "Crypt::Stream::RC4 – Stream cipher RC4"
---

<p>Crypt::Stream::RC4 – Stream cipher RC4</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Stream::RC4;
   # encrypt
   my $key = "1234567890123456";
   my $enc_stream = Crypt::Stream::RC4-&gt;new($key);
   my $ct = $enc_stream-&gt;crypt("plain message");
   # decrypt
   my $dec_stream = Crypt::Stream::RC4-&gt;new($key);
   my $pt = $dec_stream-&gt;crypt($ct);</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the RC4 stream cipher.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $stream is an existing stream object created via &quot;new&quot;, for example:</p>

<pre> my $stream = Crypt::Stream::RC4-&gt;new($key);
</pre> <h3>new</h3>
<pre> my $stream = Crypt::Stream::RC4-&gt;new($key);
 # $key .. [binary string] length 5-256 bytes (40 - 2048 bits)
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
<ul> <li>Crypt::Stream::ChaCha, Crypt::Stream::Sober128, Crypt::Stream::Salsa20, Crypt::Stream::Sosemanuk</li> <li>&lt;https://en.wikipedia.org/wiki/RC4_cipher&gt;</li>
</ul>
