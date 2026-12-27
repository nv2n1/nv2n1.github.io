---
title: "MIME::Base64(3)"
name: "mime-base64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-base64/"
description: "MIME::Base64 – Encoding and decoding of base64 strings"
---

<p>MIME::Base64 – Encoding and decoding of base64 strings</p> <h2>SYNOPSIS</h2>
<pre><code> use MIME::Base64;
 $encoded = encode_base64('Aladdin:open sesame');
 $decoded = decode_base64($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to encode and decode strings into and from the base64 encoding specified in RFC 2045 - <i>MIME (Multipurpose Internet</i> <i>Mail Extensions)</i>. The base64 encoding is designed to represent arbitrary sequences of octets in a form that need not be humanly readable. A 65-character subset ([A-Za-z0-9+/=]) of US-ASCII is used, enabling 6 bits to be represented per printable character.</p>
<p>The following primary functions are provided:</p>
<dl> 
<dt>encode_base64( $bytes )</dt> 
 
<dt>encode_base64( $bytes, $eol );</dt> 
<dd>Encode data by calling the <b>encode_base64()</b> function. The first argument is the byte string to encode. The second argument is the line-ending sequence to use. It is optional and defaults to &quot;\n&quot;. The returned encoded string is broken into lines of no more than 76 characters each and it will end with $eol unless it is empty. Pass an empty string as second argument if you do not want the encoded string to be broken into lines. <p>The function will croak with &quot;Wide character in subroutine entry&quot; if $bytes contains characters with code above 255. The base64 encoding is only defined for single-byte characters. Use the Encode module to select the byte encoding you want.</p> </dd> 
<dt>decode_base64( $str )</dt> 
<dd>Decode a base64 string by calling the <b>decode_base64()</b> function. This function takes a single argument which is the string to decode and returns the decoded data. <p>Any character not part of the 65-character base64 subset is silently ignored. Characters occurring after a '=' padding character are never decoded.</p> </dd>
</dl>
<p>If you prefer not to import these routines into your namespace, you can call them as:</p>

<pre>    use MIME::Base64 ();
    $encoded = MIME::Base64::encode($decoded);
    $decoded = MIME::Base64::decode($encoded);
</pre>
<p>Additional functions not exported by default:</p>
<dl> 
<dt>encode_base64url( $bytes )</dt> 
 
<dt>decode_base64url( $str )</dt> 
<dd>Encode and decode according to the base64 scheme for &quot;URL applications&quot; [1]. This is a variant of the base64 encoding which does not use padding, does not break the string into multiple lines and use the characters &quot;-&quot; and &quot;_&quot; instead of &quot;+&quot; and &quot;/&quot; to avoid using reserved URL characters.</dd> 
<dt>encoded_base64_length( $bytes )</dt> 
 
<dt>encoded_base64_length( $bytes, $eol )</dt> 
<dd>Returns the length that the encoded string would have without actually encoding it. This will return the same value as &quot;length(encode_base64($bytes))&quot;, but should be more efficient.</dd> 
<dt>decoded_base64_length( $str )</dt> 
<dd>Returns the length that the decoded string would have without actually decoding it. This will return the same value as &quot;length(decode_base64($str))&quot;, but should be more efficient.</dd>
</dl> <h2>EXAMPLES</h2>
<p>If you want to encode a large file, you should encode it in chunks that are a multiple of 57 bytes. This ensures that the base64 lines line up and that you do not end up with padding in the middle. 57 bytes of data fills one complete base64 line (76 == 57*4/3):</p>

<pre>   use MIME::Base64 qw(encode_base64);
   open(FILE, &quot;/var/log/wtmp&quot;) or die &quot;$!&quot;;
   while (read(FILE, $buf, 60*57)) {
       print encode_base64($buf);
   }
</pre>
<p>or if you know you have enough memory</p>

<pre>   use MIME::Base64 qw(encode_base64);
   local($/) = undef;  # slurp
   print encode_base64(&lt;STDIN&gt;);
</pre>
<p>The same approach as a command line:</p>

<pre>   perl -MMIME::Base64 -0777 -ne 'print encode_base64($_)' &lt;file
</pre>
<p>Decoding does not need slurp mode if every line contains a multiple of four base64 chars:</p>

<pre>   perl -MMIME::Base64 -ne 'print decode_base64($_)' &lt;file
</pre>
<p>Perl v5.8 and better allow extended Unicode characters in strings. Such strings cannot be encoded directly, as the base64 encoding is only defined for single-byte characters. The solution is to use the Encode module to select the byte encoding you want. For example:</p>

<pre>    use MIME::Base64 qw(encode_base64);
    use Encode qw(encode);
    $encoded = encode_base64(encode(&quot;UTF-8&quot;, &quot;\x{FFFF}\n&quot;));
    print $encoded;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 1995-1999, 2001-2004, 2010 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Distantly based on LWP::Base64 written by Martijn Koster &lt;m.koster@nexor.co.uk&gt; and Joerg Reichelt &lt;j.reichelt@nexor.co.uk&gt; and code posted to comp.lang.perl &lt;3pd2lp$6gf@wsinti07.win.tue.nl&gt; by Hans Mulder &lt;hansm@wsinti07.win.tue.nl&gt;</p>
<p>The XS implementation uses code from metamail. Copyright 1991 Bell Communications Research, Inc. (Bellcore)</p> <h2>SEE ALSO</h2>
<p>MIME::QuotedPrint</p>
<p>[1] &lt;http://en.wikipedia.org/wiki/Base64#URL_applications&gt;</p>
