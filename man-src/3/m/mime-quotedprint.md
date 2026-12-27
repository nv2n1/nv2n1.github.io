---
title: "MIME::QuotedPrint(3)"
name: "mime-quotedprint"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-quotedprint/"
description: "MIME::QuotedPrint – Encoding and decoding of quoted-printable strings"
---

<p>MIME::QuotedPrint – Encoding and decoding of quoted-printable strings</p> <h2>SYNOPSIS</h2>
<pre><code> use MIME::QuotedPrint;
 $encoded = encode_qp($decoded);
 $decoded = decode_qp($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to encode and decode strings into and from the quoted-printable encoding specified in RFC 2045 - <i>MIME (Multipurpose</i> <i>Internet Mail Extensions)</i>. The quoted-printable encoding is intended to represent data that largely consists of bytes that correspond to printable characters in the ASCII character set. Each non-printable character (as defined by English Americans) is represented by a triplet consisting of the character &quot;=&quot; followed by two hexadecimal digits.</p>
<p>The following functions are provided:</p>
<dl> 
<dt>encode_qp( $str)</dt> 
 
<dt>encode_qp( $str, $eol)</dt> 
 
<dt>encode_qp( $str, $eol, $binmode )</dt> 
<dd>This function returns an encoded version of the string ($str) given as argument. <p>The second argument ($eol) is the line-ending sequence to use. It is optional and defaults to &quot;\n&quot;. Every occurrence of &quot;\n&quot; is replaced with this string, and it is also used for additional &quot;soft line breaks&quot; to ensure that no line end up longer than 76 characters. Pass it as &quot;\015\012&quot; to produce data suitable for external consumption. The string &quot;\r\n&quot; produces the same result on many platforms, but not all.</p> <p>The third argument ($binmode) will select binary mode if passed as a TRUE value. In binary mode &quot;\n&quot; will be encoded in the same way as any other non-printable character. This ensures that a decoder will end up with exactly the same string whatever line ending sequence it uses. In general it is preferable to use the base64 encoding for binary data; see MIME::Base64.</p> <p>An $eol of &quot;&quot; (the empty string) is special. In this case, no &quot;soft line breaks&quot; are introduced and binary mode is effectively enabled so that any &quot;\n&quot; in the original data is encoded as well.</p> </dd> 
<dt>decode_qp( $str )</dt> 
<dd>This function returns the plain text version of the string given as argument. The lines of the result are &quot;\n&quot; terminated, even if the $str argument contains &quot;\r\n&quot; terminated lines.</dd>
</dl>
<p>If you prefer not to import these routines into your namespace, you can call them as:</p>

<pre>  use MIME::QuotedPrint ();
  $encoded = MIME::QuotedPrint::encode($decoded);
  $decoded = MIME::QuotedPrint::decode($encoded);
</pre>
<p>Perl v5.8 and better allow extended Unicode characters in strings. Such strings cannot be encoded directly, as the quoted-printable encoding is only defined for single-byte characters. The solution is to use the Encode module to select the byte encoding you want. For example:</p>

<pre>    use MIME::QuotedPrint qw(encode_qp);
    use Encode qw(encode);
    $encoded = encode_qp(encode(&quot;UTF-8&quot;, &quot;\x{FFFF}\n&quot;));
    print $encoded;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 1995-1997,2002-2004 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>MIME::Base64</p>
