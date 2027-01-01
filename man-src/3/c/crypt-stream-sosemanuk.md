---
title: "Crypt::Stream::Sosemanuk(3)"
name: "crypt-stream-sosemanuk"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-stream-sosemanuk/"
description: "Crypt::Stream::Sosemanuk – Stream cipher Sosemanuk"
---

<p>Crypt::Stream::Sosemanuk – Stream cipher Sosemanuk</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Stream::Sosemanuk;
   # encrypt
   my $key = "1234567890123456";
   my $iv  = "123456789012";
   my $enc_stream = Crypt::Stream::Sosemanuk-&gt;new($key, $iv);
   my $ct = $enc_stream-&gt;crypt("plain message");
   # decrypt
   my $dec_stream = Crypt::Stream::Sosemanuk-&gt;new($key, $iv);
   my $pt = $dec_stream-&gt;crypt($ct);</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the Sosemanuk stream cipher.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $stream is an existing stream object created via &quot;new&quot;, for example:</p>

<pre> my $stream = Crypt::Stream::Sosemanuk-&gt;new($key, $iv);
</pre> <h3>new</h3>
<pre> my $stream = Crypt::Stream::Sosemanuk-&gt;new($key, $iv);
 # $key .. [binary string] keylen must be multiple of 4 bytes
 # $iv  .. [binary string] ivlen must be multiple of 4 bytes (OPTIONAL - simply omit to skip IV setup)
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
<ul> <li>Crypt::Stream::RC4, Crypt::Stream::ChaCha, Crypt::Stream::Salsa20, Crypt::Stream::Sober128</li> <li>&lt;https://en.wikipedia.org/wiki/SOSEMANUK&gt;</li>
</ul>
