---
title: "Crypt::Digest::KangarooTwelve(3)"
name: "crypt-digest-kangarootwelve"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-digest-kangarootwelve/"
description: "Crypt::Digest::KangarooTwelve – XOF (extendable output) hash function KangarooTwelve"
---

<p>Crypt::Digest::KangarooTwelve – XOF (extendable output) hash function KangarooTwelve</p> <h2>SYNOPSIS</h2>
<pre><code>   use Crypt::Digest::KangarooTwelve;
   my $d = Crypt::Digest::KangarooTwelve-&gt;new(128); # 128-bit security
   $d-&gt;add('any data');
   $d-&gt;customization('optional context string');
   my $result = $d-&gt;done(32);                      # 32 bytes of output
   # or absorb input from a file instead
   my $file_d = Crypt::Digest::KangarooTwelve-&gt;new(128);
   $file_d-&gt;addfile('filename.dat');
   $file_d-&gt;customization('optional context string');
   my $file_result = $file_d-&gt;done(32);</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.089</i></p>
<p>Provides an interface to KangarooTwelve (K12) as defined in RFC 9861 &lt;https://www.rfc-editor.org/rfc/rfc9861&gt;.</p>
<p>KangarooTwelve is a fast cryptographic hash and XOF based on a reduced-round (12-round) Keccak-p permutation. It supports an optional <b>customization string</b> that binds the output to a specific context. done() can be called multiple times to stream arbitrary amounts of output.</p>
<p><b>Order of operations</b>: add() must be called before customization(); customization() must be called before done(). After the first done(), treat the object as being in output mode: do not call add() or customization() again on that state. Use reset() or a new object to start hashing a new message.</p> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $d is an existing KangarooTwelve object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Digest::KangarooTwelve-&gt;new(128);
</pre> <h3>new</h3>
<pre> my $d = Crypt::Digest::KangarooTwelve-&gt;new($num);
 # $num ... [integer] 128 or 256 (security level in bits)
</pre> <h3>clone</h3>
<pre> my $d2 = $d-&gt;clone;
</pre> <h3>reset</h3>
<pre> $d-&gt;reset;
</pre> <h3>add</h3>
<p>Appends data to the message. Returns the object itself (for chaining).</p>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre> $d-&gt;add('any data');
 #or
 $d-&gt;add('chunk1', 'chunk2', ...);
</pre> <h3>addfile</h3>
<p>Reads the file content and appends it to the message. Returns the object itself (for chaining).</p>

<pre> $d-&gt;addfile('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 $d-&gt;addfile($filehandle);
</pre> <h3>customization</h3>
<pre> $d-&gt;customization('context string');  # optional; call after add(), before done()
</pre>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p> <h3>done</h3>
<p>Returns $len bytes of output as a binary string. Can be called repeatedly to stream an unlimited amount of output from the same absorbed input. The $len argument is required and must be a positive integer. Single done() calls are limited to 1,000,000,000 bytes, but the recommended way to read large output is to call done() repeatedly in 10 MB chunks.</p>
<p>After the first done() call the object is in output mode. Calling add() or customization() in this state croaks; use reset() or create a new object to hash a different message.</p>

<pre> my $result_raw = $d-&gt;done($len);
 # can be called multiple times; $len is the number of output bytes to read
 # after the first done(), add() / customization() croak until you call reset()
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::Digest::SHAKE, Crypt::Digest::TurboSHAKE</li> <li>RFC 9861 &lt;https://www.rfc-editor.org/rfc/rfc9861&gt;</li>
</ul>
