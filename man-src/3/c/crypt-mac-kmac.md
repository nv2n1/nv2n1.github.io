---
title: "Crypt::Mac::KMAC(3)"
name: "crypt-mac-kmac"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-mac-kmac/"
description: "Crypt::Mac::KMAC – Message authentication code KMAC (NIST SP 800-185)"
---

<p>Crypt::Mac::KMAC – Message authentication code KMAC (NIST SP 800-185)</p> <h2>SYNOPSIS</h2>
<pre><code>   ### Functional interface:
   use Crypt::Mac::KMAC qw( kmac kmac_hex kmac_b64 kmac_b64u );
   # KMAC128 / KMAC256 - fixed-length output committed in advance
   my $mac_raw  = kmac('KMAC128', 32, $key, '', 'data buffer');
   my $mac_hex  = kmac_hex('KMAC256', 64, $key, $custom, 'data buffer');
   # KMACXOF128 / KMACXOF256 - extendable-output variant
   my $bytes    = kmac('KMACXOF128', 100, $key, '', 'data buffer');
   ### OO interface:
   use Crypt::Mac::KMAC;
   my $d = Crypt::Mac::KMAC-&gt;new('KMAC256', $key, $custom);
   $d-&gt;add('any data');
   my $result_hex = $d-&gt;hexmac(64);   # finalizes the object
   # XOF mode - same API, just a different variant
   my $d = Crypt::Mac::KMAC-&gt;new('KMACXOF128', $key);
   $d-&gt;add('any data');
   my $result_b64 = $d-&gt;b64mac(100);</code></pre><h2>DESCRIPTION</h2>
<p><i>Since: CryptX-0.090</i></p>
<p>Provides an interface to KMAC, the keyed message authentication code based on cSHAKE (NIST SP 800-185 section4). Four variants are exposed:</p>
<ul> <li>&quot;KMAC128&quot; / &quot;KMAC256&quot; - fixed-output KMAC. The requested output length &quot;L&quot; is encoded into the input, so re-running KMAC with a different output length produces an unrelated MAC, even with identical key, customization, and message.</li> <li>&quot;KMACXOF128&quot; / &quot;KMACXOF256&quot; - extendable-output KMAC (KMACXOF in SP 800-185). The encoded length is set to 0, so any prefix of the squeezed output is a valid KMAC of the same key/customization/message; you can request arbitrarily many bytes.</li>
</ul>
<p>The customization string &quot;S&quot; is optional and is used for domain separation. When unused it is encoded as an empty string.</p> <h2>EXPORT</h2>
<p>Nothing is exported by default.</p>
<p>You can export selected functions:</p>

<pre>  use Crypt::Mac::KMAC qw( kmac kmac_hex kmac_b64 kmac_b64u );
</pre>
<p>Or all of them at once:</p>

<pre>  use Crypt::Mac::KMAC ':all';
</pre> <h2>FUNCTIONS</h2> <h3>kmac</h3>
<p>Joins all data arguments into a single string and returns its KMAC encoded as a binary string.</p>

<pre> my $mac = kmac($variant, $size, $key, $cust, 'data buffer');
 #or
 my $mac = kmac($variant, $size, $key, $cust, 'data', 'more data', 'even more');
 # $variant .. [string] 'KMAC128', 'KMAC256', 'KMACXOF128' or 'KMACXOF256'
 # $size .... [integer] requested output length in bytes (&gt;0)
 # $key ..... [binary string] secret key (any length, including empty)
 # $cust .... [binary string] customization string (may be empty); undef is treated as empty
</pre> <h3>kmac_hex</h3>
<p>Like &quot;kmac&quot; but returns the MAC encoded as a lowercase hexadecimal string.</p>

<pre> my $mac_hex = kmac_hex($variant, $size, $key, $cust, 'data buffer');
</pre> <h3>kmac_b64</h3>
<p>Like &quot;kmac&quot; but returns the MAC encoded as a Base64 string.</p>

<pre> my $mac_b64 = kmac_b64($variant, $size, $key, $cust, 'data buffer');
</pre> <h3>kmac_b64u</h3>
<p>Like &quot;kmac&quot; but returns the MAC encoded as a Base64 URL-safe string (see RFC 4648 section 5).</p>

<pre> my $mac_b64u = kmac_b64u($variant, $size, $key, $cust, 'data buffer');
</pre> <h2>METHODS</h2>
<p>Unless noted otherwise, assume $d is an existing MAC object created via &quot;new&quot;, for example:</p>

<pre> my $d = Crypt::Mac::KMAC-&gt;new('KMAC256', $key, $cust);
</pre> <h3>new</h3>
<pre> my $d = Crypt::Mac::KMAC-&gt;new($variant, $key);
 #or
 my $d = Crypt::Mac::KMAC-&gt;new($variant, $key, $cust);
 # $variant .. [string] 'KMAC128', 'KMAC256', 'KMACXOF128' or 'KMACXOF256'
 # $key ..... [binary string] secret key (any length, including empty)
 # $cust .... [binary string] customization string (optional, defaults to empty)
</pre> <h3>clone</h3>
<pre> $d-&gt;clone();
</pre> <h3>add</h3>
<p>Appends data to the message. Returns the object itself (for chaining). Croaks if the object has already been finalized by &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;.</p>

<pre> $d-&gt;add('any data');
 #or
 $d-&gt;add('any data', 'more data', 'even more data');
</pre> <h3>addfile</h3>
<p>Reads the file content and appends it to the message. Returns the object itself (for chaining). Croaks if the object has already been finalized.</p>

<pre> $d-&gt;addfile('filename.dat');
 #or
 my $filehandle = ...; # existing binary-mode filehandle
 $d-&gt;addfile($filehandle);
</pre> <h3>mac</h3>
<p>Returns the binary MAC (raw bytes) and finalizes the object. After the first call to &quot;mac&quot;, &quot;hexmac&quot;, &quot;b64mac&quot;, or &quot;b64umac&quot;, later calls to &quot;add&quot;, &quot;addfile&quot;, or any MAC getter croak.</p>

<pre> my $result_raw = $d-&gt;mac($size);
 # $size .. [integer] requested output length in bytes (&gt;0)
</pre>
<p>For &quot;KMAC128&quot; / &quot;KMAC256&quot; the requested length is committed via right_encode into the cSHAKE input as defined in SP 800-185 section4.3.1; for &quot;KMACXOF128&quot; / &quot;KMACXOF256&quot; the encoded length is 0 and the same $size bytes are squeezed from the XOF (section4.3.2).</p> <h3>hexmac</h3>
<p>Like &quot;mac&quot; but returns the MAC encoded as a lowercase hexadecimal string.</p>

<pre> my $result_hex = $d-&gt;hexmac($size);
</pre> <h3>b64mac</h3>
<p>Like &quot;mac&quot; but returns the MAC encoded as a Base64 string with trailing &quot;=&quot; padding.</p>

<pre> my $result_b64 = $d-&gt;b64mac($size);
</pre> <h3>b64umac</h3>
<p>Like &quot;mac&quot; but returns the MAC encoded as a Base64 URL-safe string (no trailing &quot;=&quot;).</p>

<pre> my $result_b64url = $d-&gt;b64umac($size);
</pre> <h2>SEE ALSO</h2>
<ul> <li>CryptX</li> <li>&lt;https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-185.pdf&gt; - NIST SP 800-185 (KMAC, cSHAKE, TupleHash, ParallelHash)</li>
</ul>
