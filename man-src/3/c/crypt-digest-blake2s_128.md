---
title: "Crypt::Digest::BLAKE2s_128(3)"
name: "crypt-digest-blake2s_128"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-digest-blake2s_128/"
description: "Crypt::Digest::BLAKE2s_128 – Hash function BLAKE2s [size: 128 bits]"
---

<p>Crypt::Digest::BLAKE2s_128 – Hash function BLAKE2s [size: 128 bits]</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Digest::BLAKE2s_128 qw( blake2s_128 blake2s_128_hex blake2s_128_b64 blake2s_128_b64u
                                blake2s_128_file blake2s_128_file_hex blake2s_128_file_b64 blake2s_128_file_b64u );
   # calculate digest from string/buffer
   my $data = 'data string';
   my $blake2s_128_raw  = blake2s_128($data);
   my $blake2s_128_hex  = blake2s_128_hex($data);
   my $blake2s_128_b64  = blake2s_128_b64($data);
   my $blake2s_128_b64u = blake2s_128_b64u($data);
   # or from file
   my $blake2s_128_file_raw  = blake2s_128_file('filename.dat');
   my $blake2s_128_file_hex  = blake2s_128_file_hex('filename.dat');
   my $blake2s_128_file_b64  = blake2s_128_file_b64('filename.dat');
   my $blake2s_128_file_b64u = blake2s_128_file_b64u('filename.dat');
   # or from filehandle
   my $filehandle = ...; # existing binary-mode filehandle
   my $blake2s_128_fh_raw  = blake2s_128_file($filehandle);
   my $blake2s_128_fh_hex  = blake2s_128_file_hex($filehandle);
   my $blake2s_128_fh_b64  = blake2s_128_file_b64($filehandle);
   my $blake2s_128_fh_b64u = blake2s_128_file_b64u($filehandle);
   ### OO interface:
   use Crypt::Digest::BLAKE2s_128;
   my $d = Crypt::Digest::BLAKE2s_128-&gt;new;
   $d-&gt;add('any data');
   my $result_raw  = $d-&gt;digest;     # raw bytes
   my $result_hex  = $d-&gt;hexdigest;  # hexadecimal form
   my $result_b64  = $d-&gt;b64digest;  # Base64 form
   my $result_b64u = $d-&gt;b64udigest; # Base64 URL-safe form
   # or hash a file instead
   my $file_result_raw = Crypt::Digest::BLAKE2s_128-&gt;new-&gt;addfile('filename.dat')-&gt;digest;</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.048</i></p>
<p>Provides an interface to the BLAKE2s_128 digest algorithm.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Digest::BLAKE2s_128 qw(blake2s_128 blake2s_128_hex blake2s_128_b64 blake2s_128_b64u
                                      blake2s_128_file blake2s_128_file_hex blake2s_128_file_b64 blake2s_128_file_b64u);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Digest::BLAKE2s_128 ':all';
</pre> <h2>FUNCTIONS</h2> <h3>blake2s_128</h3>
<p>Joins all arguments into a single string and returns its BLAKE2s_128 digest encoded as a binary string.</p>
<p>Data arguments for the functional helpers are converted to byte strings using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning. The same rules apply to &quot;blake2s_128_hex&quot;, &quot;blake2s_128_b64&quot;, and &quot;blake2s_128_b64u&quot;.</p>

<pre> my $blake2s_128_raw = blake2s_128('data string');
 #or
 my $blake2s_128_raw = blake2s_128('any data', 'more data', 'even more data');
</pre> <h3>blake2s_128_hex</h3>
<p>Joins all arguments into a single string and returns its BLAKE2s_128 digest encoded as a hexadecimal string.</p>

<pre> my $blake2s_128_hex = blake2s_128_hex('data string');
 #or
 my $blake2s_128_hex = blake2s_128_hex('any data', 'more data', 'even more data');
</pre> <h3>blake2s_128_b64</h3>
<p>Joins all arguments into a single string and returns its BLAKE2s_128 digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $blake2s_128_b64 = blake2s_128_b64('data string');
 #or
 my $blake2s_128_b64 = blake2s_128_b64('any data', 'more data', 'even more data');
</pre> <h3>blake2s_128_b64u</h3>
<p>Joins all arguments into a single string and returns its BLAKE2s_128 digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $blake2s_128_b64url = blake2s_128_b64u('data string');
 #or
 my $blake2s_128_b64url = blake2s_128_b64u('any data', 'more data', 'even more data');
</pre> <h3>blake2s_128_file</h3>
<p>Reads a file given by a filename or filehandle and returns its BLAKE2s_128 digest encoded as a binary string.</p>

<pre> my $blake2s_128_raw = blake2s_128_file('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $blake2s_128_raw = blake2s_128_file($filehandle);
</pre> <h3>blake2s_128_file_hex</h3>
<p>Reads a file given by a filename or filehandle and returns its BLAKE2s_128 digest encoded as a hexadecimal string.</p>

<pre> my $blake2s_128_hex = blake2s_128_file_hex('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $blake2s_128_hex = blake2s_128_file_hex($filehandle);
</pre>
<p><b>Note:</b> The filehandle must be in binary mode before you pass it to addfile().</p> <h3>blake2s_128_file_b64</h3>
<p>Reads a file given by a filename or filehandle and returns its BLAKE2s_128 digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $blake2s_128_b64 = blake2s_128_file_b64('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $blake2s_128_b64 = blake2s_128_file_b64($filehandle);
</pre> <h3>blake2s_128_file_b64u</h3>
<p>Reads a file given by a filename or filehandle and returns its BLAKE2s_128 digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $blake2s_128_b64url = blake2s_128_file_b64u('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $blake2s_128_b64url = blake2s_128_file_b64u($filehandle);
</pre> <h2>METHODS</h2>
<p>The OO interface provides the same set of functions as Crypt::Digest. Unless noted otherwise, assume $d is an existing digest object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Digest::BLAKE2s_128-&gt;new();
</pre> <h3>new</h3>
<pre> my $d = Crypt::Digest::BLAKE2s_128-&gt;new();
</pre> <h3>clone</h3>
<pre> $d-&gt;clone();
</pre> <h3>reset</h3>
<pre> $d-&gt;reset();
</pre> <h3>add</h3>
<p>Appends data to the message. Returns the object itself (for chaining).</p>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre> $d-&gt;add('any data');
 #or
 $d-&gt;add('any data', 'more data', 'even more data');
</pre> <h3>addfile</h3>
<p>Reads the file content and appends it to the message. Returns the object itself (for chaining).</p>

<pre> $d-&gt;addfile('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 $d-&gt;addfile($filehandle);
</pre> <h3>hashsize</h3>
<pre> $d-&gt;hashsize;
 #or
 Crypt::Digest::BLAKE2s_128-&gt;hashsize();
 #or
 Crypt::Digest::BLAKE2s_128::hashsize();
</pre> <h3>digest</h3>
<p>Returns the binary digest (raw bytes). The first call finalizes the digest object. Any later add(), addfile(), digest(), hexdigest(), b64digest(), or b64udigest() call will fail until you call reset().</p>

<pre> my $result_raw = $d-&gt;digest();
</pre> <h3>hexdigest</h3>
<p>Returns the digest encoded as a lowercase hexadecimal string. Like digest(), the first call finalizes the digest object.</p>

<pre> my $result_hex = $d-&gt;hexdigest();
</pre> <h3>b64digest</h3>
<p>Returns the digest encoded as a Base64 string with trailing &quot;=&quot; padding. Like digest(), the first call finalizes the digest object.</p>

<pre> my $result_b64 = $d-&gt;b64digest();
</pre> <h3>b64udigest</h3>
<p>Returns the digest encoded as a Base64 URL-safe string (no trailing &quot;=&quot;). Like digest(), the first call finalizes the digest object.</p>

<pre> my $result_b64url = $d-&gt;b64udigest();
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX, Crypt::Digest</li> <li>&lt;https://blake2.net/&gt;</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc7693&gt;</li>
</ul>
