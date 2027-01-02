---
title: "MIME::EcoEncode::Param(3)"
name: "mime-ecoencode-param"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-ecoencode-param/"
description: "MIME::EcoEncode::Param – RFC 2231 Encode/Decode"
---

<p>MIME::EcoEncode::Param – RFC 2231 Encode/Decode</p> <h2>SYNOPSIS</h2>
<pre><code> use MIME::EcoEncode::Param;
 $encoded = mime_eco_param($str, 'UTF-8');       # encode utf8 string
 $encoded = mime_eco_param($str, "UTF-8'XX'");   # XX is language
 $encoded = mime_eco_param($str, 'UTF-8*XX?B');  # "B" encoding
 $encoded = mime_eco_param($str, 'UTF-8*XX?Q');  # "Q" encoding
 $encoded = mime_eco_param($str, 'GB2312');      # euc-cn string
 $encoded = mime_eco_param($str, 'EUC-KR');      # euc-kr string
 $encoded = mime_eco_param($str, 'Big5');        # big5 string
 $encoded = mime_eco_param($str, 'Shift_JIS');   # cp932 string
 $encoded = mime_eco_param($str, 'ISO-2022-JP'); # 7bit-jis string
 $encoded = mime_eco_param($str, $sbcs);         # $sbcs :
                                                 #   single-byte charset
                                                 #   (e.g. 'ISO-8859-1')
 $decoded = mime_deco_param($encoded);           # decode encoded string
 ($decoded, $param, $charset, $lang, $value)     # return array
          = mime_deco_param($encoded);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements RFC 2231 Mime Parameter Value Encoding.</p> <h3>Options</h3>
<pre>  $encoded = mime_eco_param($str, $charset, $lf, $bpl);
               # $charset : 'UTF-8' / &quot;UTF-8'XX'&quot; /
               #            'UTF-8*XX?B' / 'UTF-8*XX?Q' /
               #            'GB2312' / 'EUC-KR' / 'Big5' /
               #            'Shift_JIS' / 'ISO-2022-JP' / ...
               #            (default: 'UTF-8')
               #              Note: The others are all encoded as
               #                    single-byte string.
               # $lf      : line feed (default: &quot;\n&quot;)
               # $bpl     : bytes per line (default: 76)
  $decoded = mime_deco_param($encoded, $bq_on);
               # $bq_on   : 1 : ON decode &quot;B/Q&quot; encoding
               #            0 : OFF
               #            (default: 1)
</pre> <h3>Examples</h3>
<p>Ex1 - RFC 2231 encoding</p>

<pre>  use MIME::EcoEncode::Param;
  my $str = &quot; filename=\xe5\xaf\x8c\xe5\xa3\xab\xe5\xb1\xb1_2013.jpeg&quot;;
  print mime_eco_param($str, &quot;UTF-8'ja'&quot;, &quot;\n&quot;, 33), &quot;\n&quot;;
</pre>
<p>Ex1's output:</p>

<pre>   filename*0*=UTF-8'ja'%E5%AF%8C;
   filename*1*=%E5%A3%AB%E5%B1%B1_;
   filename*2=2013.jpeg
</pre>
<p>Ex2 - &quot;Q&quot; encoding (for Windows)</p>

<pre>  use MIME::EcoEncode::Param;
  my $str = &quot; name=\xe5\xaf\x8c\xe5\xa3\xab\xe5\xb1\xb1_2013.jpeg&quot;;
  print mime_eco_param($str, 'UTF-8?Q', &quot;\n&quot;, 33), &quot;\n&quot;;
</pre>
<p>Ex2's output:</p>

<pre>   name=&quot;=?UTF-8?Q?=E5=AF=8C=E5?=
   =?UTF-8?Q?=A3=AB=E5=B1=B1=5F20?=
   =?UTF-8?Q?13.jpeg?=&quot;
</pre>
<p>Ex3 - &quot;B&quot; encoding (for Windows)</p>

<pre>  use MIME::EcoEncode::Param;
  my $str = &quot; name=\xe5\xaf\x8c\xe5\xa3\xab\xe5\xb1\xb1_2013.jpeg&quot;;
  print mime_eco_param($str, 'UTF-8?B', &quot;\n&quot;, 33), &quot;\n&quot;;
</pre>
<p>Ex3's output:</p>

<pre>   name=&quot;=?UTF-8?B?5a+M5aOr5bGx?=
   =?UTF-8?B?XzIwMTMuanBlZw==?=&quot;
</pre> <h2>SEE ALSO</h2>
<p>MIME::EcoEncode</p> <h2>AUTHOR</h2>
<p>MURATA Yasuhisa &lt;murata@nips.ac.jp&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 MURATA Yasuhisa</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
