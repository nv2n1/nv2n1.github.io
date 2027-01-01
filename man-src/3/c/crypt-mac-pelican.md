---
title: "Crypt::Mac::Pelican(3)"
name: "crypt-mac-pelican"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-mac-pelican/"
description: "Crypt::Mac::Pelican – Message authentication code Pelican (AES based MAC)"
---

<p>Crypt::Mac::Pelican – Message authentication code Pelican (AES based MAC)</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Mac::Pelican qw( pelican pelican_hex pelican_b64 pelican_b64u );
   # calculate MAC from string/buffer
   my $pelican_raw  = pelican($key, 'data buffer');
   my $pelican_hex  = pelican_hex($key, 'data buffer');
   my $pelican_b64  = pelican_b64($key, 'data buffer');
   my $pelican_b64u = pelican_b64u($key, 'data buffer');
   ### OO interface:
   use Crypt::Mac::Pelican;
   my $d = Crypt::Mac::Pelican-&gt;new($key);
   $d-&gt;add('any data');
   my $result_hex = $d-&gt;hexmac;   # finalizes the object
   # for another output encoding use a fresh object (or clone before finalizing)
   my $result_b64u = Crypt::Mac::Pelican-&gt;new($key)-&gt;add('any data')-&gt;b64umac;
   # or MAC a file instead
   my $file_result_raw = Crypt::Mac::Pelican-&gt;new($key)-&gt;addfile('filename.dat')-&gt;mac;</code></pre><h2>DESCRIPTION</h2>
<p>Provides an interface to the Pelican message authentication code (MAC) algorithm.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Mac::Pelican qw( pelican pelican_hex pelican_b64 pelican_b64u );
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Mac::Pelican ':all';
</pre> <h2>FUNCTIONS</h2> <h3>pelican</h3>
<p>Joins all arguments into a single string and returns its Pelican message authentication code encoded as a binary string.</p>
<p>Data arguments for the functional helpers are converted to byte strings using Perl's usual scalar stringification. Defined scalars, including numbers and string-overloaded objects, are accepted. &quot;undef&quot; is treated as an empty string and may emit Perl's usual &quot;uninitialized value&quot; warning. The same rules apply to &quot;pelican_hex&quot;, &quot;pelican_b64&quot;, and &quot;pelican_b64u&quot;.</p>

<pre> my $pelican_raw = pelican($key, 'data buffer');
 #or
 my $pelican_raw = pelican($key, 'any data', 'more data', 'even more data');
</pre> <h3>pelican_hex</h3>
<p>Joins all arguments into a single string and returns its Pelican message authentication code encoded as a hexadecimal string.</p>

<pre> my $pelican_hex = pelican_hex($key, 'data buffer');
 #or
 my $pelican_hex = pelican_hex($key, 'any data', 'more data', 'even more data');
</pre> <h3>pelican_b64</h3>
<p>Joins all arguments into a single string and returns its Pelican message authentication code encoded as a Base64 string.</p>

<pre> my $pelican_b64 = pelican_b64($key, 'data buffer');
 #or
 my $pelican_b64 = pelican_b64($key, 'any data', 'more data', 'even more data');
</pre> <h3>pelican_b64u</h3>
<p>Joins all arguments into a single string and returns its Pelican message authentication code encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $pelican_b64url = pelican_b64u($key, 'data buffer');
 #or
 my $pelican_b64url = pelican_b64u($key, 'any data', 'more data', 'even more data');
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $d is an existing MAC object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Mac::Pelican-&gt;new($key);
</pre> <h3>new</h3>
<pre> my $d = Crypt::Mac::Pelican-&gt;new($key);
 # $key .. [binary string] exactly 16 bytes (AES-128 key; Pelican is AES-based)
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
<ul> <li>CryptX</li> <li>&lt;https://eprint.iacr.org/2005/088.pdf&gt;</li>
</ul>
