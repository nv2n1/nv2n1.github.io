---
title: "Crypt::Digest::CHAES(3)"
name: "crypt-digest-chaes"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-digest-chaes/"
description: "Crypt::Digest::CHAES – Hash function - CipherHash based on AES [size: 128 bits]"
---

<p>Crypt::Digest::CHAES – Hash function - CipherHash based on AES [size: 128 bits]</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Digest::CHAES qw( chaes chaes_hex chaes_b64 chaes_b64u
                                chaes_file chaes_file_hex chaes_file_b64 chaes_file_b64u );
   # calculate digest from string/buffer
   my $data = 'data string';
   my $chaes_raw  = chaes($data);
   my $chaes_hex  = chaes_hex($data);
   my $chaes_b64  = chaes_b64($data);
   my $chaes_b64u = chaes_b64u($data);
   # or from file
   my $chaes_file_raw  = chaes_file('filename.dat');
   my $chaes_file_hex  = chaes_file_hex('filename.dat');
   my $chaes_file_b64  = chaes_file_b64('filename.dat');
   my $chaes_file_b64u = chaes_file_b64u('filename.dat');
   # or from filehandle
   my $filehandle = ...; # existing binary-mode filehandle
   my $chaes_fh_raw  = chaes_file($filehandle);
   my $chaes_fh_hex  = chaes_file_hex($filehandle);
   my $chaes_fh_b64  = chaes_file_b64($filehandle);
   my $chaes_fh_b64u = chaes_file_b64u($filehandle);
   ### OO interface:
   use Crypt::Digest::CHAES;
   my $d = Crypt::Digest::CHAES-&gt;new;
   $d-&gt;add('any data');
   my $result_raw  = $d-&gt;digest;     # raw bytes
   my $result_hex  = $d-&gt;hexdigest;  # hexadecimal form
   my $result_b64  = $d-&gt;b64digest;  # Base64 form
   my $result_b64u = $d-&gt;b64udigest; # Base64 URL-safe form
   # or hash a file instead
   my $file_result_raw = Crypt::Digest::CHAES-&gt;new-&gt;addfile('filename.dat')-&gt;digest;</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the CHAES digest algorithm.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Digest::CHAES qw(chaes chaes_hex chaes_b64 chaes_b64u
                                      chaes_file chaes_file_hex chaes_file_b64 chaes_file_b64u);
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Digest::CHAES ':all';
</pre> <h2>FUNCTIONS</h2> <h3>chaes</h3>
<p>Joins all arguments into a single string and returns its CHAES digest encoded as a binary string.</p>
<p>Data arguments for the functional helpers are converted to byte strings using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning. The same rules apply to &quot;chaes_hex&quot;, &quot;chaes_b64&quot;, and &quot;chaes_b64u&quot;.</p>

<pre> my $chaes_raw = chaes('data string');
 #or
 my $chaes_raw = chaes('any data', 'more data', 'even more data');
</pre> <h3>chaes_hex</h3>
<p>Joins all arguments into a single string and returns its CHAES digest encoded as a hexadecimal string.</p>

<pre> my $chaes_hex = chaes_hex('data string');
 #or
 my $chaes_hex = chaes_hex('any data', 'more data', 'even more data');
</pre> <h3>chaes_b64</h3>
<p>Joins all arguments into a single string and returns its CHAES digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $chaes_b64 = chaes_b64('data string');
 #or
 my $chaes_b64 = chaes_b64('any data', 'more data', 'even more data');
</pre> <h3>chaes_b64u</h3>
<p>Joins all arguments into a single string and returns its CHAES digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $chaes_b64url = chaes_b64u('data string');
 #or
 my $chaes_b64url = chaes_b64u('any data', 'more data', 'even more data');
</pre> <h3>chaes_file</h3>
<p>Reads a file given by a filename or filehandle and returns its CHAES digest encoded as a binary string.</p>

<pre> my $chaes_raw = chaes_file('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $chaes_raw = chaes_file($filehandle);
</pre> <h3>chaes_file_hex</h3>
<p>Reads a file given by a filename or filehandle and returns its CHAES digest encoded as a hexadecimal string.</p>

<pre> my $chaes_hex = chaes_file_hex('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $chaes_hex = chaes_file_hex($filehandle);
</pre>
<p><b>Note:</b> The filehandle must be in binary mode before you pass it to addfile().</p> <h3>chaes_file_b64</h3>
<p>Reads a file given by a filename or filehandle and returns its CHAES digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $chaes_b64 = chaes_file_b64('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $chaes_b64 = chaes_file_b64($filehandle);
</pre> <h3>chaes_file_b64u</h3>
<p>Reads a file given by a filename or filehandle and returns its CHAES digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $chaes_b64url = chaes_file_b64u('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $chaes_b64url = chaes_file_b64u($filehandle);
</pre> <h2>METHODS</h2>
<p>The OO interface provides the same set of functions as Crypt::Digest. Unless noted otherwise, assume $d is an existing digest object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Digest::CHAES-&gt;new();
</pre> <h3>new</h3>
<pre> my $d = Crypt::Digest::CHAES-&gt;new();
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
 Crypt::Digest::CHAES-&gt;hashsize();
 #or
 Crypt::Digest::CHAES::hashsize();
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
<ul> <li>CryptX, Crypt::Digest</li> <li>&lt;https://en.wikipedia.org/wiki/Cryptographic_hash_function#Hash_functions_based_on_block_ciphers&gt;</li>
</ul>
