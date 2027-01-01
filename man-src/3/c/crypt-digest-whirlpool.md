---
title: "Crypt::Digest::Whirlpool(3)"
name: "crypt-digest-whirlpool"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-digest-whirlpool/"
description: "Crypt::Digest::Whirlpool – Hash function Whirlpool [size: 512 bits]"
---

<p>Crypt::Digest::Whirlpool – Hash function Whirlpool [size: 512 bits]</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Digest::Whirlpool qw( whirlpool whirlpool_hex whirlpool_b64 whirlpool_b64u
                                whirlpool_file whirlpool_file_hex whirlpool_file_b64 whirlpool_file_b64u );
   # calculate digest from string/buffer
   my $data = 'data string';
   my $whirlpool_raw  = whirlpool($data);
   my $whirlpool_hex  = whirlpool_hex($data);
   my $whirlpool_b64  = whirlpool_b64($data);
   my $whirlpool_b64u = whirlpool_b64u($data);
   # or from file
   my $whirlpool_file_raw  = whirlpool_file('filename.dat');
   my $whirlpool_file_hex  = whirlpool_file_hex('filename.dat');
   my $whirlpool_file_b64  = whirlpool_file_b64('filename.dat');
   my $whirlpool_file_b64u = whirlpool_file_b64u('filename.dat');
   # or from filehandle
   my $filehandle = ...; # existing binary-mode filehandle
   my $whirlpool_fh_raw  = whirlpool_file($filehandle);
   my $whirlpool_fh_hex  = whirlpool_file_hex($filehandle);
   my $whirlpool_fh_b64  = whirlpool_file_b64($filehandle);
   my $whirlpool_fh_b64u = whirlpool_file_b64u($filehandle);
   ### OO interface:
   use Crypt::Digest::Whirlpool;
   my $d = Crypt::Digest::Whirlpool-&gt;new;
   $d-&gt;add('any data');
   my $result_raw  = $d-&gt;digest;     # raw bytes
   my $result_hex  = $d-&gt;hexdigest;  # hexadecimal form
   my $result_b64  = $d-&gt;b64digest;  # Base64 form
   my $result_b64u = $d-&gt;b64udigest; # Base64 URL-safe form
   # or hash a file instead
   my $file_result_raw = Crypt::Digest::Whirlpool-&gt;new-&gt;addfile('filename.dat')-&gt;digest;</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the Whirlpool digest algorithm.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Digest::Whirlpool qw(whirlpool whirlpool_hex whirlpool_b64 whirlpool_b64u
                                      whirlpool_file whirlpool_file_hex whirlpool_file_b64 whirlpool_file_b64u);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Digest::Whirlpool ':all';
</pre> <h2>FUNCTIONS</h2> <h3>whirlpool</h3>
<p>Joins all arguments into a single string and returns its Whirlpool digest encoded as a binary string.</p>
<p>Data arguments for the functional helpers are converted to byte strings using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning. The same rules apply to &quot;whirlpool_hex&quot;, &quot;whirlpool_b64&quot;, and &quot;whirlpool_b64u&quot;.</p>

<pre> my $whirlpool_raw = whirlpool('data string');
 #or
 my $whirlpool_raw = whirlpool('any data', 'more data', 'even more data');
</pre> <h3>whirlpool_hex</h3>
<p>Joins all arguments into a single string and returns its Whirlpool digest encoded as a hexadecimal string.</p>

<pre> my $whirlpool_hex = whirlpool_hex('data string');
 #or
 my $whirlpool_hex = whirlpool_hex('any data', 'more data', 'even more data');
</pre> <h3>whirlpool_b64</h3>
<p>Joins all arguments into a single string and returns its Whirlpool digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $whirlpool_b64 = whirlpool_b64('data string');
 #or
 my $whirlpool_b64 = whirlpool_b64('any data', 'more data', 'even more data');
</pre> <h3>whirlpool_b64u</h3>
<p>Joins all arguments into a single string and returns its Whirlpool digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $whirlpool_b64url = whirlpool_b64u('data string');
 #or
 my $whirlpool_b64url = whirlpool_b64u('any data', 'more data', 'even more data');
</pre> <h3>whirlpool_file</h3>
<p>Reads a file given by a filename or filehandle and returns its Whirlpool digest encoded as a binary string.</p>

<pre> my $whirlpool_raw = whirlpool_file('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $whirlpool_raw = whirlpool_file($filehandle);
</pre> <h3>whirlpool_file_hex</h3>
<p>Reads a file given by a filename or filehandle and returns its Whirlpool digest encoded as a hexadecimal string.</p>

<pre> my $whirlpool_hex = whirlpool_file_hex('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $whirlpool_hex = whirlpool_file_hex($filehandle);
</pre>
<p><b>Note:</b> The filehandle must be in binary mode before you pass it to addfile().</p> <h3>whirlpool_file_b64</h3>
<p>Reads a file given by a filename or filehandle and returns its Whirlpool digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $whirlpool_b64 = whirlpool_file_b64('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $whirlpool_b64 = whirlpool_file_b64($filehandle);
</pre> <h3>whirlpool_file_b64u</h3>
<p>Reads a file given by a filename or filehandle and returns its Whirlpool digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $whirlpool_b64url = whirlpool_file_b64u('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $whirlpool_b64url = whirlpool_file_b64u($filehandle);
</pre> <h2>METHODS</h2>
<p>The OO interface provides the same set of functions as Crypt::Digest. Unless noted otherwise, assume $d is an existing digest object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Digest::Whirlpool-&gt;new();
</pre> <h3>new</h3>
<pre> my $d = Crypt::Digest::Whirlpool-&gt;new();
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
 Crypt::Digest::Whirlpool-&gt;hashsize();
 #or
 Crypt::Digest::Whirlpool::hashsize();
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
<ul> <li>CryptX, Crypt::Digest</li> <li>&lt;https://en.wikipedia.org/wiki/Whirlpool_(cryptography)&gt;</li>
</ul>
