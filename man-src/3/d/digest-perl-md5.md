---
title: "Digest::Perl::MD5(3)"
name: "digest-perl-md5"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-perl-md5/"
description: "Digest::MD5::Perl – Perl implementation of Ron Rivest's MD5 Algorithm"
---

<p>Digest::MD5::Perl – Perl implementation of Ron Rivest's MD5 Algorithm</p> <h2>DISCLAIMER</h2>
<p>This is <b>not</b> an interface (like &quot;Digest::MD5&quot;) but a Perl implementation of MD5. It is written in perl only and because of this it is slow but it works without C-Code. You should use &quot;Digest::MD5&quot; instead of this module if it is available. This module is only useful for</p>
<ul> <li>computers where you cannot install &quot;Digest::MD5&quot; (e.g. lack of a C-Compiler)</li> <li>hashing only small amounts of data (less than one million bytes). I use it to hash passwords.</li> <li>educational purposes</li>
</ul> <h2>SYNOPSIS</h2>
<pre><code> # Functional style
 use Digest::MD5  qw(md5 md5_hex md5_base64);
 $hash = md5 $data;
 $hash = md5_hex $data;
 $hash = md5_base64 $data;
    
 # OO style
 use Digest::MD5;
 $ctx = Digest::MD5-&gt;new;
 $ctx-&gt;add($data);
 $ctx-&gt;addfile(*FILE);
 $digest = $ctx-&gt;digest;
 $digest = $ctx-&gt;hexdigest;
 $digest = $ctx-&gt;b64digest;</code></pre><h2>DESCRIPTION</h2>
<p>This module has the same interface as the much faster &quot;Digest::MD5&quot;. So you can easily exchange them, e.g.</p>

<pre>        BEGIN {
          eval {
            require Digest::MD5;
            import Digest::MD5 'md5_hex'
          };
          if ($@) { # oops, no Digest::MD5
            require Digest::Perl::MD5;
            import Digest::Perl::MD5 'md5_hex'
          }             
        }
</pre>
<p>If the &quot;Digest::MD5&quot; module is available it is used and if not you take &quot;Digest::Perl::MD5&quot;.</p>
<p>You can also install the Perl part of Digest::MD5 together with Digest::Perl::MD5 and use Digest::MD5 as normal, it falls back to Digest::Perl::MD5 if it cannot load its object files.</p>
<p>For detailed documentation see the &quot;Digest::MD5&quot; module.</p> <h2>EXAMPLES</h2>
<p>The simplest way to use this library is to import the <b>md5_hex()</b> function (or one of its cousins):</p>

<pre>    use Digest::Perl::MD5 'md5_hex';
    print 'Digest is ', md5_hex('foobarbaz'), &quot;\n&quot;;
</pre>
<p>The above example would print out the message</p>

<pre>    Digest is 6df23dc03f9b54cc38a0fc1483df6e21
</pre>
<p>provided that the implementation is working correctly. The same checksum can also be calculated in OO style:</p>

<pre>    use Digest::MD5;
    
    $md5 = Digest::MD5-&gt;new;
    $md5-&gt;add('foo', 'bar');
    $md5-&gt;add('baz');
    $digest = $md5-&gt;hexdigest;
    
    print &quot;Digest is $digest\n&quot;;
</pre>
<p>The digest methods are destructive. That means you can only call them once and the $md5 object is reset after use. You can make a copy with clone:</p>

<pre>        $md5-&gt;clone-&gt;hexdigest
</pre> <h2>LIMITATIONS</h2>
<p>This implementation of the MD5 algorithm has some limitations:</p>
<ul> <li>It's slow, very slow. I've done my very best but Digest::MD5 is still about 100 times faster. You can only hash data up to one million bytes in an acceptable time. But it's very useful for hashing small amounts of data like passwords.</li> <li>You can only hash up to 2^32 bits = 512 MB on 32-bit archs. But you should use &quot;Digest::MD5&quot; for those amounts of data anyway.</li>
</ul> <h2>SEE ALSO</h2>
<p>Digest::MD5</p>
<p><b>md5</b>(1)</p>
<p>RFC 1321</p>
<p>tools/md5: a small BSD compatible md5 tool written in pure perl.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

<pre> Copyright 2000 Christian Lackas, Imperia Software Solutions
 Copyright 1998-1999 Gisle Aas.
 Copyright 1995-1996 Neil Winton.
 Copyright 1991-1992 RSA Data Security, Inc.
</pre>
<p>The MD5 algorithm is defined in RFC 1321. The basic C code implementing the algorithm is derived from that in the RFC and is covered by the following copyright:</p>
<dl> 
<dt>•</dt> 
<dd>Copyright (C) 1991-1992, RSA Data Security, Inc. Created 1991. All rights reserved. <p>License to copy and use this software is granted provided that it is identified as the &quot;RSA Data Security, Inc. MD5 Message-Digest Algorithm&quot; in all material mentioning or referencing this software or this function.</p> <p>License is also granted to make and use derivative works provided that such works are identified as &quot;derived from the RSA Data Security, Inc. MD5 Message-Digest Algorithm&quot; in all material mentioning or referencing the derived work.</p> <p>RSA Data Security, Inc. makes no representations concerning either the merchantability of this software or the suitability of this software for any particular purpose. It is provided &quot;as is&quot; without express or implied warranty of any kind.</p> <p>These notices must be retained in any copies of any part of this documentation and/or software.</p> </dd>
</dl>
<p>This copyright does not prohibit distribution of any version of Perl containing this extension under the terms of the GNU or Artistic licenses.</p> <h2>AUTHORS</h2>
<p>The original MD5 interface was written by Neil Winton (&lt;N.Winton (at) axion.bt.co.uk&gt;).</p>
<p>&quot;Digest::MD5&quot; was made by Gisle Aas &lt;gisle (at) aas.no&gt; (I took his Interface and part of the documentation).</p>
<p>Thanks to Guido Flohr for his 'use integer'-hint.</p>
<p>This release was made by Christian Lackas &lt;delta (at) lackas.net&gt;.</p>
