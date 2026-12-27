---
title: "Digest(3)"
name: "digest"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest/"
description: "Digest – Modules that calculate message digests"
---

<p>Digest – Modules that calculate message digests</p> <h2>SYNOPSIS</h2>
<pre><code>  $md5  = Digest-&gt;new("MD5");
  $sha1 = Digest-&gt;new("SHA-1");
  $sha256 = Digest-&gt;new("SHA-256");
  $sha384 = Digest-&gt;new("SHA-384");
  $sha512 = Digest-&gt;new("SHA-512");
  $hmac = Digest-&gt;HMAC_MD5($key);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Digest::&quot; modules calculate digests, also called &quot;fingerprints&quot; or &quot;hashes&quot;, of some data, called a message. The digest is (usually) some small/fixed size string. The actual size of the digest depend of the algorithm used. The message is simply a sequence of arbitrary bytes or bits.</p>
<p>An important property of the digest algorithms is that the digest is <i>likely</i> to change if the message change in some way. Another property is that digest functions are one-way functions, that is it should be <i>hard</i> to find a message that correspond to some given digest. Algorithms differ in how &quot;likely&quot; and how &quot;hard&quot;, as well as how efficient they are to compute.</p>
<p>Note that the properties of the algorithms change over time, as the algorithms are analyzed and machines grow faster. If your application for instance depends on it being &quot;impossible&quot; to generate the same digest for a different message it is wise to make it easy to plug in stronger algorithms as the one used grow weaker. Using the interface documented here should make it easy to change algorithms later.</p>
<p>All &quot;Digest::&quot; modules provide the same programming interface. A functional interface for simple use, as well as an object oriented interface that can handle messages of arbitrary length and which can read files directly.</p>
<p>The digest can be delivered in three formats:</p>
<dl> 
<dt><i>binary</i></dt> 
<dd>This is the most compact form, but it is not well suited for printing or embedding in places that can't handle arbitrary data.</dd> 
<dt><i>hex</i></dt> 
<dd>A twice as long string of lowercase hexadecimal digits.</dd> 
<dt><i>base64</i></dt> 
<dd>A string of portable printable characters. This is the base64 encoded representation of the digest with any trailing padding removed. The string will be about 30% longer than the binary version. MIME::Base64 tells you more about this encoding.</dd>
</dl>
<p>The functional interface is simply importable functions with the same name as the algorithm. The functions take the message as argument and return the digest. Example:</p>

<pre>  use Digest::MD5 qw(md5);
  $digest = md5($message);
</pre>
<p>There are also versions of the functions with &quot;_hex&quot; or &quot;_base64&quot; appended to the name, which returns the digest in the indicated form.</p> <h2>OO INTERFACE</h2>
<p>The following methods are available for all &quot;Digest::&quot; modules:</p>
<dl> 
<dt>$ctx = Digest-&gt;XXX($arg,...)</dt> 
 
<dt>$ctx = Digest-&gt;new(XXX =&gt; $arg,...)</dt> 
 
<dt>$ctx = Digest::XXX-&gt;new($arg,...)</dt> 
<dd>The constructor returns some object that encapsulate the state of the message-digest algorithm. You can add data to the object and finally ask for the digest. The &quot;XXX&quot; should of course be replaced by the proper name of the digest algorithm you want to use. <p>The two first forms are simply syntactic sugar which automatically load the right module on first use. The second form allow you to use algorithm names which contains letters which are not legal perl identifiers, e.g. &quot;SHA-1&quot;. If no implementation for the given algorithm can be found, then an exception is raised.</p> <p>To know what arguments (if any) the constructor takes (the &quot;$args,...&quot; above) consult the docs for the specific digest implementation.</p> <p>If <b>new()</b> is called as an instance method (i.e. $ctx-&gt;new) it will just reset the state the object to the state of a newly created object. No new object is created in this case, and the return value is the reference to the object (i.e. $ctx).</p> </dd> 
<dt>$other_ctx = $ctx-&gt;clone</dt> 
<dd>The clone method creates a copy of the digest state object and returns a reference to the copy.</dd> 
<dt>$ctx-&gt;reset</dt> 
<dd>This is just an alias for $ctx-&gt;new.</dd> 
<dt>$ctx-&gt;add( $data )</dt> 
 
<dt>$ctx-&gt;add( $chunk1, $chunk2, ... )</dt> 
<dd>The string value of the $data provided as argument is appended to the message we calculate the digest for. The return value is the $ctx object itself. <p>If more arguments are provided then they are all appended to the message, thus all these lines will have the same effect on the state of the $ctx object:</p>  <pre>  $ctx-&gt;add(&quot;a&quot;); $ctx-&gt;add(&quot;b&quot;); $ctx-&gt;add(&quot;c&quot;);
  $ctx-&gt;add(&quot;a&quot;)-&gt;add(&quot;b&quot;)-&gt;add(&quot;c&quot;);
  $ctx-&gt;add(&quot;a&quot;, &quot;b&quot;, &quot;c&quot;);
  $ctx-&gt;add(&quot;abc&quot;);
    </pre> <p>Most algorithms are only defined for strings of bytes and this method might therefore croak if the provided arguments contain chars with ordinal number above 255.</p> </dd> 
<dt>$ctx-&gt;addfile( $io_handle )</dt> 
<dd>The $io_handle is read until EOF and the content is appended to the message we calculate the digest for. The return value is the $ctx object itself. <p>The <b>addfile()</b> method will <b>croak()</b> if it fails reading data for some reason. If it croaks it is unpredictable what the state of the $ctx object will be in. The <b>addfile()</b> method might have been able to read the file partially before it failed. It is probably wise to discard or reset the $ctx object if this occurs.</p> <p>In most cases you want to make sure that the $io_handle is in &quot;binmode&quot; before you pass it as argument to the <b>addfile()</b> method.</p> </dd> 
<dt>$ctx-&gt;add_bits( $data, $nbits )</dt> 
 
<dt>$ctx-&gt;add_bits( $bitstring )</dt> 
<dd>The <b>add_bits()</b> method is an alternative to <b>add()</b> that allow partial bytes to be appended to the message. Most users can just ignore this method since typical applications involve only whole-byte data. <p>The two argument form of <b>add_bits()</b> will add the first $nbits bits from $data. For the last potentially partial byte only the high order &quot;$nbits % 8&quot; bits are used. If $nbits is greater than &quot;length($data) * 8&quot;, then this method would do the same as &quot;$ctx-&gt;add($data)&quot;.</p> <p>The one argument form of <b>add_bits()</b> takes a $bitstring of &quot;1&quot; and &quot;0&quot; chars as argument. It's a shorthand for &quot;$ctx-&gt;add_bits(pack(&quot;B*&quot;, $bitstring), length($bitstring))&quot;.</p> <p>The return value is the $ctx object itself.</p> <p>This example shows two calls that should have the same effect:</p>  <pre>   $ctx-&gt;add_bits(&quot;111100001010&quot;);
   $ctx-&gt;add_bits(&quot;\xF0\xA0&quot;, 12);
    </pre> <p>Most digest algorithms are byte based and for these it is not possible to add bits that are not a multiple of 8, and the <b>add_bits()</b> method will croak if you try.</p> </dd> 
<dt>$ctx-&gt;digest</dt> 
<dd>Return the binary digest for the message. <p>Note that the &quot;digest&quot; operation is effectively a destructive, read-once operation. Once it has been performed, the $ctx object is automatically &quot;reset&quot; and can be used to calculate another digest value. Call $ctx-&gt;clone-&gt;digest if you want to calculate the digest without resetting the digest state.</p> </dd> 
<dt>$ctx-&gt;hexdigest</dt> 
<dd>Same as $ctx-&gt;digest, but will return the digest in hexadecimal form.</dd> 
<dt>$ctx-&gt;b64digest</dt> 
<dd>Same as $ctx-&gt;digest, but will return the digest as a base64 encoded string without padding.</dd> 
<dt>$ctx-&gt;base64_padded_digest</dt> 
<dd>Same as $ctx-&gt;digest, but will return the digest as a base64 encoded string.</dd>
</dl> <h2>Digest speed</h2>
<p>This table should give some indication on the relative speed of different algorithms. It is sorted by throughput based on a benchmark done with of some implementations of this API:</p>

<pre> Algorithm      Size    Implementation                  MB/s
 MD4            128     Digest::MD4 v1.3               165.0
 MD5            128     Digest::MD5 v2.33               98.8
 SHA-256        256     Digest::SHA2 v1.1.0             66.7
 SHA-1          160     Digest::SHA v4.3.1              58.9
 SHA-1          160     Digest::SHA1 v2.10              48.8
 SHA-256        256     Digest::SHA v4.3.1              41.3
 Haval-256      256     Digest::Haval256 v1.0.4         39.8
 SHA-384        384     Digest::SHA2 v1.1.0             19.6
 SHA-512        512     Digest::SHA2 v1.1.0             19.3
 SHA-384        384     Digest::SHA v4.3.1              19.2
 SHA-512        512     Digest::SHA v4.3.1              19.2
 Whirlpool      512     Digest::Whirlpool v1.0.2        13.0
 MD2            128     Digest::MD2 v2.03                9.5
 Adler-32        32     Digest::Adler32 v0.03            1.3
 CRC-16          16     Digest::CRC v0.05                1.1
 CRC-32          32     Digest::CRC v0.05                1.1
 MD5            128     Digest::Perl::MD5 v1.5           1.0
 CRC-CCITT       16     Digest::CRC v0.05                0.8
</pre>
<p>These numbers was achieved Apr 2004 with ActivePerl-5.8.3 running under Linux on a P4 2.8 GHz CPU. The last 5 entries differ by being pure perl implementations of the algorithms, which explains why they are so slow.</p> <h2>SEE ALSO</h2>
<p>Digest::Adler32, Digest::CRC, Digest::Haval256, Digest::HMAC, Digest::MD2, Digest::MD4, Digest::MD5, Digest::SHA, Digest::SHA1, Digest::SHA2, Digest::Whirlpool</p>
<p>New digest implementations should consider subclassing from Digest::base.</p>
<p>MIME::Base64</p>
<p>http://en.wikipedia.org/wiki/Cryptographic_hash_function</p> <h2>AUTHOR</h2>
<p>Gisle Aas &lt;gisle@aas.no&gt;</p>
<p>The &quot;Digest::&quot; interface is based on the interface originally developed by Neil Winton for his &quot;MD5&quot; module.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

<pre>    Copyright 1998-2006 Gisle Aas.
    Copyright 1995,1996 Neil Winton.
</pre>
