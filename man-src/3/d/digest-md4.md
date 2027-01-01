---
title: "Digest::MD4(3)"
name: "digest-md4"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-md4/"
description: "Digest::MD4 – Perl interface to the MD4 Algorithm"
---

<p>Digest::MD4 – Perl interface to the MD4 Algorithm</p> <h2>SYNOPSIS</h2>
<pre><code> # Functional style
 use Digest::MD4 qw(md4 md4_hex md4_base64);
 $digest = md4($data);
 $digest = md4_hex($data);
 $digest = md4_base64($data);
 # OO style
 use Digest::MD4;
 $ctx = Digest::MD4-&gt;new;
 $ctx-&gt;add($data);
 $ctx-&gt;addfile(*FILE);
 $digest = $ctx-&gt;digest;
 $digest = $ctx-&gt;hexdigest;
 $digest = $ctx-&gt;b64digest;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Digest::MD4&quot; module allows you to use the RSA Data Security Inc. MD4 Message Digest algorithm from within Perl programs. The algorithm takes as input a message of arbitrary length and produces as output a 128-bit &quot;fingerprint&quot; or &quot;message digest&quot; of the input.</p>
<p>The &quot;Digest::MD4&quot; module provide a procedural interface for simple use, as well as an object oriented interface that can handle messages of arbitrary length and which can read files directly.</p> <h2>FUNCTIONS</h2>
<p>The following functions are provided by the &quot;Digest::MD4&quot; module. None of these functions are exported by default.</p>
<dl> 
<dt>md4($data,...)</dt> 
<dd>This function will concatenate all arguments, calculate the MD4 digest of this &quot;message&quot;, and return it in binary form. The returned string will be 16 bytes long. <p>The result of md4(&quot;a&quot;, &quot;b&quot;, &quot;c&quot;) will be exactly the same as the result of md4(&quot;abc&quot;).</p> </dd> 
<dt>md4_hex($data,...)</dt> 
<dd>Same as <b>md4()</b>, but will return the digest in hexadecimal form. The length of the returned string will be 32 and it will only contain characters from this set: '0'..'9' and 'a'..'f'.</dd> 
<dt>md4_base64($data,...)</dt> 
<dd>Same as <b>md4()</b>, but will return the digest as a base64 encoded string. The length of the returned string will be 22 and it will only contain characters from this set: 'A'..'Z', 'a'..'z', '0'..'9', '+' and '/'. <p>Note that the base64 encoded string returned is not padded to be a multiple of 4 bytes long. If you want interoperability with other base64 encoded md4 digests you might want to append the redundant string &quot;==&quot; to the result.</p> </dd>
</dl> <h2>METHODS</h2>
<p>The object oriented interface to &quot;Digest::MD4&quot; is described in this section. After a &quot;Digest::MD4&quot; object has been created, you will add data to it and finally ask for the digest in a suitable format. A single object can be used to calculate multiple digests.</p>
<p>The following methods are provided:</p>
<dl> 
<dt>$md4 = Digest::MD4-&gt;new</dt> 
<dd>The constructor returns a new &quot;Digest::MD4&quot; object which encapsulate the state of the MD4 message-digest algorithm. <p>If called as an instance method (i.e. $md4-&gt;new) it will just reset the state the object to the state of a newly created object. No new object is created in this case.</p> </dd> 
<dt>$md4-&gt;reset</dt> 
<dd>This is just an alias for $md4-&gt;new.</dd> 
<dt>$md4-&gt;clone</dt> 
<dd>This a copy of the $md4 object. It is useful when you do not want to destroy the digests state, but need an intermediate value of the digest, e.g. when calculating digests iteratively on a continuous data stream. Example:  <pre>    my $md4 = Digest::MD4-&gt;new;
    while (&lt;&gt;) {
        $md4-&gt;add($_);
        print &quot;Line $.: &quot;, $md4-&gt;clone-&gt;hexdigest, &quot;\n&quot;;
    }
    </pre> </dd> 
<dt>$md4-&gt;add($data,...)</dt> 
<dd>The $data provided as argument are appended to the message we calculate the digest for. The return value is the $md4 object itself. <p>All these lines will have the same effect on the state of the $md4 object:</p>  <pre>    $md4-&gt;add(&quot;a&quot;); $md4-&gt;add(&quot;b&quot;); $md4-&gt;add(&quot;c&quot;);
    $md4-&gt;add(&quot;a&quot;)-&gt;add(&quot;b&quot;)-&gt;add(&quot;c&quot;);
    $md4-&gt;add(&quot;a&quot;, &quot;b&quot;, &quot;c&quot;);
    $md4-&gt;add(&quot;abc&quot;);
    </pre> </dd> 
<dt>$md4-&gt;addfile($io_handle)</dt> 
<dd>The $io_handle will be read until EOF and its content appended to the message we calculate the digest for. The return value is the $md4 object itself. <p>The <b>addfile()</b> method will <b>croak()</b> if it fails reading data for some reason. If it croaks it is unpredictable what the state of the $md4 object will be in. The <b>addfile()</b> method might have been able to read the file partially before it failed. It is probably wise to discard or reset the $md4 object if this occurs.</p> <p>In most cases you want to make sure that the $io_handle is in &quot;binmode&quot; before you pass it as argument to the <b>addfile()</b> method.</p> </dd> 
<dt>$md4-&gt;digest</dt> 
<dd>Return the binary digest for the message. The returned string will be 16 bytes long. <p>Note that the &quot;digest&quot; operation is effectively a destructive, read-once operation. Once it has been performed, the &quot;Digest::MD4&quot; object is automatically &quot;reset&quot; and can be used to calculate another digest value. Call $md4-&gt;clone-&gt;digest if you want to calculate the digest without resetting the digest state.</p> </dd> 
<dt>$md4-&gt;hexdigest</dt> 
<dd>Same as $md4-&gt;digest, but will return the digest in hexadecimal form. The length of the returned string will be 32 and it will only contain characters from this set: '0'..'9' and 'a'..'f'.</dd> 
<dt>$md4-&gt;b64digest</dt> 
<dd>Same as $md4-&gt;digest, but will return the digest as a base64 encoded string. The length of the returned string will be 22 and it will only contain characters from this set: 'A'..'Z', 'a'..'z', '0'..'9', '+' and '/'. <p>The base64 encoded string returned is not padded to be a multiple of 4 bytes long. If you want interoperability with other base64 encoded md4 digests you might want to append the string &quot;==&quot; to the result.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The simplest way to use this library is to import the <b>md4_hex()</b> function (or one of its cousins):</p>

<pre>    use Digest::MD4 qw(md4_hex);
    print &quot;Digest is &quot;, md4_hex(&quot;foobarbaz&quot;), &quot;\n&quot;;
</pre>
<p>The above example would print out the message:</p>

<pre>    Digest is b2b2b528f632f554ae9cb2c02c904eeb
</pre>
<p>The same checksum can also be calculated in OO style:</p>

<pre>    use Digest::MD4;
    
    $md4 = Digest::MD4-&gt;new;
    $md4-&gt;add('foo', 'bar');
    $md4-&gt;add('baz');
    $digest = $md4-&gt;hexdigest;
    
    print &quot;Digest is $digest\n&quot;;
</pre>
<p>With OO style you can break the message arbitrary. This means that we are no longer limited to have space for the whole message in memory, i.e. we can handle messages of any size.</p>
<p>This is useful when calculating checksum for files:</p>

<pre>    use Digest::MD4;
    my $file = shift || &quot;/etc/passwd&quot;;
    open(FILE, $file) or die &quot;Can't open '$file': $!&quot;;
    binmode(FILE);
    $md4 = Digest::MD4-&gt;new;
    while (&lt;FILE&gt;) {
        $md4-&gt;add($_);
    }
    close(FILE);
    print $md4-&gt;b64digest, &quot; $file\n&quot;;
</pre>
<p>Or we can use the addfile method for more efficient reading of the file:</p>

<pre>    use Digest::MD4;
    my $file = shift || &quot;/etc/passwd&quot;;
    open(FILE, $file) or die &quot;Can't open '$file': $!&quot;;
    binmode(FILE);
    print Digest::MD4-&gt;new-&gt;addfile(*FILE)-&gt;hexdigest, &quot; $file\n&quot;;
</pre>
<p>Perl 5.8 support Unicode characters in strings. Since the MD4 algorithm is only defined for strings of bytes, it can not be used on strings that contains chars with ordinal number above 255. The MD4 functions and methods will croak if you try to feed them such input data:</p>

<pre>    use Digest::MD4 qw(md4_hex);
    my $str = &quot;abc\x{300}&quot;;
    print md4_hex($str), &quot;\n&quot;;  # croaks
    # Wide character in subroutine entry
</pre>
<p>What you can do is calculate the MD4 checksum of the UTF-8 representation of such strings. This is achieved by filtering the string through <b>encode_utf8()</b> function:</p>

<pre>    use Digest::MD4 qw(md4_hex);
    use Encode qw(encode_utf8);
    my $str = &quot;abc\x{300}&quot;;
    print md4_hex(encode_utf8($str)), &quot;\n&quot;;
    # fc2ef2836f9bc3f44ed6d7adee2f1533
</pre> <h2>SEE ALSO</h2>
<p>Digest, Digest::MD2, Digest::SHA1, Digest::HMAC</p>
<p><b>md4sum</b>(1)</p>
<p>RFC 1320</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

<pre> Copyright 1998-2003 Gisle Aas.
 Copyright 1995-1996 Neil Winton.
 Copyright 1991-1992 RSA Data Security, Inc.
</pre>
<p>The MD4 algorithm is defined in RFC 1320. This implementation is derived from the reference C code in RFC 1320 which is covered by the following copyright statement:</p>
<dl> 
<dt>•</dt> 
<dd>   <pre>   Copyright (C) 1990-2, RSA Data Security, Inc. All rights reserved.
   License to copy and use this software is granted provided that it
   is identified as the &quot;RSA Data Security, Inc. MD4 Message-Digest
   Algorithm&quot; in all material mentioning or referencing this software
   or this function.
   License is also granted to make and use derivative works provided
   that such works are identified as &quot;derived from the RSA Data
   Security, Inc. MD4 Message-Digest Algorithm&quot; in all material
   mentioning or referencing the derived work.
   RSA Data Security, Inc. makes no representations concerning either
   the merchantability of this software or the suitability of this
   software for any particular purpose. It is provided &quot;as is&quot;
   without express or implied warranty of any kind.
   These notices must be retained in any copies of any part of this
   documentation and/or software.
    </pre> </dd>
</dl>
<p>This copyright does not prohibit distribution of any version of Perl containing this extension under the terms of the GNU or Artistic licenses.</p> <h2>AUTHORS</h2>
<p>The original &quot;MD5&quot; interface was written by Neil Winton (&quot;N.Winton@axion.bt.co.uk&quot;).</p>
<p>The &quot;Digest::MD5&quot; module is written by Gisle Aas &lt;gisle@ActiveState.com&gt;.</p>
<p>The &quot;Digest::MD4&quot; module is derived from Digest::MD5 by Mike McCauley (mikem@airspayce.com)</p>
