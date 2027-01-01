---
title: "IM::EncDec(3)"
name: "im-encdec"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-encdec/"
description: "IM::EncDec – MIME header encoder/decoder"
---

<p>IM::EncDec – MIME header encoder/decoder</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::EncDec;
 $mime_header_encoded_string =
     mime_encode_string(string, iso7bit, iso8bit);
 $string =
    mime_decode_string(mime_header_encoded_string);
 $B_encoded_string = b_encode_string(string);
 $string = b_decode_string(B_encoded_string);
 $Q_encoded_string = q_encode_string(string);
 $string = q_decode_string(Q_encoded_string);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::EncDec</i> module is encoder/decoder for MIME header.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> $_ = &quot;JAPANESE (Kazuhiko Yamamoto)&quot;;
 mime_encode_string($_, 'iso-2022-jp', 'iso-8859-1');
     =&gt; =?iso-2022-jp?B?GyRCOzNLXE9CSScbKEI=?=
         (Kazuhiko Yamamoto)
 s/\n[\t ]+//g;
 print mime_decode_string($_), &quot;\n&quot;;
     =&gt; &quot;JAPANESE (Kazuhiko Yamamoto)&quot;
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
