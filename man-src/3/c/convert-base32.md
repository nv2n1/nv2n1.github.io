---
title: "Convert::Base32(3)"
name: "convert-base32"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-base32/"
description: "Convert::Base32 – Encoding and decoding of base32 strings"
---

<p>Convert::Base32 – Encoding and decoding of base32 strings</p> <h2>SYNOPSIS</h2>
<pre><code>  use Convert::Base32;
  $encoded = encode_base32("\x3a\x27\x0f\x93");
  $decoded = decode_base32($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions to convert string from / to Base32 encoding, specified in RACE internet-draft. The Base32 encoding is designed to encode non-ASCII characters in DNS-compatible host name parts.</p>
<p>See http://tools.ietf.org/html/draft-ietf-idn-race-03 for more details.</p> <h2>FUNCTIONS</h2>
<p>Following functions are provided; like &quot;MIME::Base64&quot;, they are in <b></b><b>@EXPORT</b><b></b> array. See Exporter for details.</p>
<dl> 
<dt>encode_base32($str)</dt> 
<dd>Encode data by calling the <b>encode_base32()</b> function. This function takes a string of bytes to encode and returns the encoded base32 string.</dd> 
<dt>decode_base32($str)</dt> 
<dd>Decode a base32 string by calling the <b>decode_base32()</b> function. This function takes a string to decode and returns the decoded string. <p>This function might throw the exceptions such as &quot;Data contains non-base32 characters&quot;, &quot;Length of data invalid&quot; and &quot;Padding bits at the end of output buffer are not all zero&quot;.</p> <p>decode_base32 differs from the specification in that upper case letters are treated as their lower case equivalent rather than producing an error.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Eric Brine &lt;ikegami@adaelis.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>http://www.ietf.org/internet-drafts/draft-ietf-idn-race-03.txt, MIME::Base64, Convert::RACE.</p>
