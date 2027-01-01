---
title: "Crypt::Mac::XCBC(3)"
name: "crypt-mac-xcbc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-mac-xcbc/"
description: "Crypt::Mac::XCBC – Message authentication code XCBC (RFC 3566)"
---

<p>Crypt::Mac::XCBC – Message authentication code XCBC (RFC 3566)</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Mac::XCBC qw( xcbc xcbc_hex xcbc_b64 xcbc_b64u );
   # calculate MAC from string/buffer
   my $xcbc_raw  = xcbc($cipher_name, $key, 'data buffer');
   my $xcbc_hex  = xcbc_hex($cipher_name, $key, 'data buffer');
   my $xcbc_b64  = xcbc_b64($cipher_name, $key, 'data buffer');
   my $xcbc_b64u = xcbc_b64u($cipher_name, $key, 'data buffer');
   ### OO interface:
   use Crypt::Mac::XCBC;
   my $d = Crypt::Mac::XCBC-&gt;new($cipher_name, $key);
   $d-&gt;add('any data');
   my $result_hex = $d-&gt;hexmac;   # finalizes the object
   # for another output encoding use a fresh object (or clone before finalizing)
   my $result_b64u = Crypt::Mac::XCBC-&gt;new($cipher_name, $key)-&gt;add('any data')-&gt;b64umac;
   # or MAC a file instead
   my $file_result_raw = Crypt::Mac::XCBC-&gt;new($cipher_name, $key)-&gt;addfile('filename.dat')-&gt;mac;</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the XCBC message authentication code (MAC) algorithm.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Mac::XCBC qw( xcbc xcbc_hex xcbc_b64 xcbc_b64u );
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Mac::XCBC ':all';
</pre> <h2>FUNCTIONS</h2> <h3>xcbc</h3>
<p>Joins all arguments into a single string and returns its XCBC message authentication code encoded as a binary string.</p>
<p>Data arguments for the functional helpers are converted to byte strings using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning. The same rules apply to &quot;xcbc_hex&quot;, &quot;xcbc_b64&quot;, and &quot;xcbc_b64u&quot;.</p>

<pre> my $xcbc_raw = xcbc($cipher_name, $key, 'data buffer');
 #or
 my $xcbc_raw = xcbc($cipher_name, $key, 'any data', 'more data', 'even more data');
</pre> <h3>xcbc_hex</h3>
<p>Joins all arguments into a single string and returns its XCBC message authentication code encoded as a hexadecimal string.</p>

<pre> my $xcbc_hex = xcbc_hex($cipher_name, $key, 'data buffer');
 #or
 my $xcbc_hex = xcbc_hex($cipher_name, $key, 'any data', 'more data', 'even more data');
</pre> <h3>xcbc_b64</h3>
<p>Joins all arguments into a single string and returns its XCBC message authentication code encoded as a Base64 string.</p>

<pre> my $xcbc_b64 = xcbc_b64($cipher_name, $key, 'data buffer');
 #or
 my $xcbc_b64 = xcbc_b64($cipher_name, $key, 'any data', 'more data', 'even more data');
</pre> <h3>xcbc_b64u</h3>
<p>Joins all arguments into a single string and returns its XCBC message authentication code encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $xcbc_b64url = xcbc_b64u($cipher_name, $key, 'data buffer');
 #or
 my $xcbc_b64url = xcbc_b64u($cipher_name, $key, 'any data', 'more data', 'even more data');
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $d is an existing MAC object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Mac::XCBC-&gt;new($cipher_name, $key);
</pre> <h3>new</h3>
<pre> my $d = Crypt::Mac::XCBC-&gt;new($cipher_name, $key);
 # $cipher_name .. [string] one of 'AES', 'Camellia', 'Twofish', 'Serpent', etc.
 #                 any &lt;NAME&gt; for which there is a Crypt::Cipher::&lt;NAME&gt; module
 # $key .......... [binary string] key of valid length for the chosen cipher (e.g. 16/24/32 bytes for AES)
</pre> <h3>clone</h3>
<pre> $d-&gt;clone();
</pre> <h3>add</h3>
<p>Appends data to the message. Returns the object itself (for chaining). Croaks if the object has already been finalized by &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;.</p>
<p>Each argument is converted to bytes using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning.</p>

<pre> $d-&gt;add('any data');
 #or
 $d-&gt;add('any data', 'more data', 'even more data');
</pre> <h3>addfile</h3>
<p>Reads the file content and appends it to the message. Returns the object itself (for chaining). Croaks if the object has already been finalized by &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;.</p>

<pre> $d-&gt;addfile('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 $d-&gt;addfile($filehandle);
</pre> <h3>mac</h3>
<p>Returns the binary MAC (raw bytes) and finalizes the object. After the first call to &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;, later calls to &quot;add&quot;, &quot;addfile&quot;, or any MAC getter croak.</p>

<pre> my $result_raw = $d-&gt;mac();
</pre> <h3>hexmac</h3>
<p>Returns the MAC encoded as a lowercase hexadecimal string and finalizes the object. After the first call to &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;, later calls to &quot;add&quot;, &quot;addfile&quot;, or any MAC getter croak.</p>

<pre> my $result_hex = $d-&gt;hexmac();
</pre> <h3>b64mac</h3>
<p>Returns the MAC encoded as a Base64 string with trailing &quot;=&quot; padding and finalizes the object. After the first call to &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;, later calls to &quot;add&quot;, &quot;addfile&quot;, or any MAC getter croak.</p>

<pre> my $result_b64 = $d-&gt;b64mac();
</pre> <h3>b64umac</h3>
<p>Returns the MAC encoded as a Base64 URL-safe string (no trailing &quot;=&quot;) and finalizes the object. After the first call to &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;, later calls to &quot;add&quot;, &quot;addfile&quot;, or any MAC getter croak.</p>

<pre> my $result_b64url = $d-&gt;b64umac();
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX</li> <li>&lt;https://www.rfc-editor.org/rfc/rfc3566&gt;</li>
</ul>
