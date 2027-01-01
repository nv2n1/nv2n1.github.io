---
title: "Crypt::Digest(3)"
name: "crypt-digest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-digest/"
description: "Crypt::Digest – Generic interface to hash/digest functions"
---

<p>Crypt::Digest – Generic interface to hash/digest functions</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Digest qw( digest_data digest_data_hex digest_data_b64 digest_data_b64u
                         digest_file digest_file_hex digest_file_b64 digest_file_b64u );
   my $data = 'data string';
   my $filename = 'filename.dat';
   open my $filehandle, '&lt;:raw', $filename or die "cannot open $filename: $!";
   # calculate digest from string/buffer
   my $digest_raw  = digest_data('SHA256', $data);
   my $digest_hex  = digest_data_hex('SHA256', $data);
   my $digest_b64  = digest_data_b64('SHA256', $data);
   my $digest_b64u = digest_data_b64u('SHA256', $data);
   # calculate digest from file
   my $file_digest_raw  = digest_file('SHA256', $filename);
   my $file_digest_hex  = digest_file_hex('SHA256', $filename);
   my $file_digest_b64  = digest_file_b64('SHA256', $filename);
   my $file_digest_b64u = digest_file_b64u('SHA256', $filename);
   # calculate digest from filehandle
   my $fh_digest_raw  = digest_file('SHA256', $filehandle);
   ### OO interface:
   use Crypt::Digest;
   my $d = Crypt::Digest-&gt;new('SHA1');
   $d-&gt;add('any data');
   $d-&gt;addfile('filename.dat');
   $d-&gt;addfile($filehandle);
   my $result_raw  = $d-&gt;digest;     # raw bytes
   my $result_hex  = $d-&gt;hexdigest;  # hexadecimal form
   my $result_b64  = $d-&gt;b64digest;  # Base64 form
   my $result_b64u = $d-&gt;b64udigest; # Base64 URL-safe form</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to various hash/digest algorithms.</p>
<p>All functions and methods return raw bytes unless the method name explicitly ends in &quot;_hex&quot;, &quot;_b64&quot;, or &quot;_b64u&quot;. Invalid algorithm names croak.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Digest qw( digest_data digest_data_hex digest_data_b64 digest_data_b64u
                        digest_file digest_file_hex digest_file_b64 digest_file_b64u );
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Digest ':all';
</pre> <h2>FUNCTIONS</h2>
<p>All functions take the algorithm name as the first argument. Supported values are:</p>

<pre> 'CHAES', 'MD2', 'MD4', 'MD5', 'RIPEMD128', 'RIPEMD160',
 'RIPEMD256', 'RIPEMD320', 'SHA1', 'SHA224', 'SHA256',
 'SHA384', 'SHA512', 'SHA512_224', 'SHA512_256', 'Tiger192', 'Whirlpool',
 'SHA3_224', 'SHA3_256', 'SHA3_384', 'SHA3_512',
 'Keccak224', 'Keccak256', 'Keccak384', 'Keccak512',
 'BLAKE2b_160', 'BLAKE2b_256', 'BLAKE2b_384', 'BLAKE2b_512',
 'BLAKE2s_128', 'BLAKE2s_160', 'BLAKE2s_224', 'BLAKE2s_256'
 (or any &lt;NAME&gt; for which there is a Crypt::Digest::&lt;NAME&gt; module)
</pre> <h3>digest_data</h3>
<p>Joins all arguments into a single string and returns the digest for the selected algorithm encoded as a binary string.</p>
<p>Data arguments are converted to byte strings using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning. The same rules apply to &quot;digest_data_hex&quot;, &quot;digest_data_b64&quot;, and &quot;digest_data_b64u&quot;.</p>

<pre> my $digest_raw = digest_data('SHA256', 'data string');
 #or
 my $digest_raw = digest_data('SHA256', 'any data', 'more data', 'even more data');
</pre> <h3>digest_data_hex</h3>
<p>Joins all arguments into a single string and returns the digest for the selected algorithm encoded as a hexadecimal string.</p>

<pre> my $digest_hex = digest_data_hex('SHA256', 'data string');
 #or
 my $digest_hex = digest_data_hex('SHA256', 'any data', 'more data', 'even more data');
</pre> <h3>digest_data_b64</h3>
<p>Joins all arguments into a single string and returns the digest for the selected algorithm encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $digest_b64 = digest_data_b64('SHA256', 'data string');
 #or
 my $digest_b64 = digest_data_b64('SHA256', 'any data', 'more data', 'even more data');
</pre> <h3>digest_data_b64u</h3>
<p>Joins all arguments into a single string and returns the digest for the selected algorithm encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $digest_b64url = digest_data_b64u('SHA256', 'data string');
 #or
 my $digest_b64url = digest_data_b64u('SHA256', 'any data', 'more data', 'even more data');
</pre> <h3>digest_file</h3>
<p>Reads a file given by a filename or filehandle and returns its digest encoded as a binary string.</p>

<pre> my $digest_raw = digest_file('SHA256', 'filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $digest_raw = digest_file('SHA256', $filehandle);
</pre> <h3>digest_file_hex</h3>
<p>Reads a file given by a filename or filehandle and returns its digest encoded as a hexadecimal string.</p>

<pre> my $digest_hex = digest_file_hex('SHA256', 'filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $digest_hex = digest_file_hex('SHA256', $filehandle);
</pre>
<p><b>Note:</b> The filehandle must be in binary mode before you pass it to addfile().</p> <h3>digest_file_b64</h3>
<p>Reads a file given by a filename or filehandle and returns its digest encoded as a Base64 string, <b>with</b> trailing '=' padding.</p>

<pre> my $digest_b64 = digest_file_b64('SHA256', 'filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $digest_b64 = digest_file_b64('SHA256', $filehandle);
</pre> <h3>digest_file_b64u</h3>
<p>Reads a file given by a filename or filehandle and returns its digest encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $digest_b64url = digest_file_b64u('SHA256', 'filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 my $digest_b64url = digest_file_b64u('SHA256', $filehandle);
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $d is an existing digest object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Digest-&gt;new('SHA256');
</pre> <h3>new</h3>
<p>Constructor, returns a reference to the digest object.</p>

<pre> my $d = Crypt::Digest-&gt;new($name);
 # $name could be: 'CHAES', 'MD2', 'MD4', 'MD5', 'RIPEMD128', 'RIPEMD160',
 #                 'RIPEMD256', 'RIPEMD320', 'SHA1', 'SHA224', 'SHA256', 'SHA384',
 #                 'SHA512', 'SHA512_224', 'SHA512_256', 'SHA3_224', 'SHA3_256',
 #                 'SHA3_384', 'SHA3_512', 'Keccak224', 'Keccak256', 'Keccak384',
 #                 'Keccak512', 'BLAKE2b_160', 'BLAKE2b_256', 'BLAKE2b_384',
 #                 'BLAKE2b_512', 'BLAKE2s_128', 'BLAKE2s_160', 'BLAKE2s_224',
 #                 'BLAKE2s_256', 'Tiger192', 'Whirlpool'
 #
 # or any &lt;FUNCNAME&gt; for which there is a Crypt::Digest::&lt;FUNCNAME&gt; module
</pre> <h3>clone</h3>
<p>Creates a copy of the digest object state and returns a reference to the copy.</p>

<pre> $d-&gt;clone();
</pre> <h3>reset</h3>
<p>Resets the digest object state and returns the digest object itself.</p>

<pre> $d-&gt;reset();
</pre> <h3>add</h3>
<p>Appends all arguments to the message. Returns the digest object itself.</p>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre> $d-&gt;add('any data');
 #or
 $d-&gt;add('any data', 'more data', 'even more data');
</pre>
<p>Note that all the following cases are equivalent:</p>

<pre> # case 1
 $d-&gt;add('aa', 'bb', 'cc');
 # case 2
 $d-&gt;add('aa');
 $d-&gt;add('bb');
 $d-&gt;add('cc');
 # case 3
 $d-&gt;add('aabbcc');
 # case 4
 $d-&gt;add('aa')-&gt;add('bb')-&gt;add('cc');
</pre> <h3>addfile</h3>
<p>Reads a file or filehandle and appends its content to the message. Returns the digest object itself.</p>

<pre> $d-&gt;addfile('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 $d-&gt;addfile($filehandle);
</pre>
<p><b>Note:</b> The filehandle must be in binary mode before you pass it to addfile().</p> <h3>hashsize</h3>
<p>Returns the length of calculated digest in bytes (e.g. 32 for SHA-256).</p>

<pre> $d-&gt;hashsize;
 #or
 Crypt::Digest-&gt;hashsize('SHA1');
 #or
 Crypt::Digest::hashsize('SHA1');
</pre> <h3>digest</h3>
<p>Returns the binary digest (raw bytes). The first call finalizes the digest object. Any later add(), addfile(), digest(), hexdigest(), b64digest(), or b64udigest() call will fail until you call reset().</p>

<pre> my $result_raw = $d-&gt;digest();
</pre> <h3>hexdigest</h3>
<p>Returns the digest encoded as a hexadecimal string. Like digest(), the first call finalizes the digest object.</p>

<pre> my $result_hex = $d-&gt;hexdigest();
</pre> <h3>b64digest</h3>
<p>Returns the digest encoded as a Base64 string with trailing &quot;=&quot; padding. <b>Note:</b> This padding style might differ from other &quot;Digest::*&quot; modules on CPAN. Like digest(), the first call finalizes the digest object.</p>

<pre> my $result_b64 = $d-&gt;b64digest();
</pre> <h3>b64udigest</h3>
<p>Returns the digest encoded as a Base64 URL-safe string (see RFC 4648 section 5). Like digest(), the first call finalizes the digest object.</p>

<pre> my $result_b64url = $d-&gt;b64udigest();
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX</li> <li>Crypt::Digest tries to be compatible with the Digest interface.</li> <li>Check subclasses like Crypt::Digest::SHA1, Crypt::Digest::MD5, ...</li>
</ul>
