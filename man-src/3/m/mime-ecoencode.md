---
title: "MIME::EcoEncode(3)"
name: "mime-ecoencode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-ecoencode/"
description: "MIME::EcoEncode – MIME Encoding (Economical)"
---

<p>MIME::EcoEncode – MIME Encoding (Economical)</p> <h2>SYNOPSIS</h2>
<pre><code> use MIME::EcoEncode;
 $encoded = mime_eco($str, 'UTF-8');        # encode utf8 string
 $encoded = mime_eco($str, 'UTF-8?B');      # ditto ("B" encoding)
 $encoded = mime_eco($str, 'UTF-8?Q');      # ditto ("Q" encoding)
 $encoded = mime_eco($str, 'UTF-8*XX');     # XX is RFC2231's language
 $encoded = mime_eco($str, 'UTF-8*XX?B');   # ditto ("B" encoding)
 $encoded = mime_eco($str, 'UTF-8*XX?Q');   # ditto ("Q" encoding)
 $encoded = mime_eco($str, 'GB2312');       # encode euc-cn string
 $encoded = mime_eco($str, 'EUC-KR');       # encode euc-kr string
 $encoded = mime_eco($str, 'Big5');         # encode big5 string
 $encoded = mime_eco($str, 'Shift_JIS');    # encode cp932 string
 $encoded = mime_eco($str, 'ISO-2022-JP');  # encode 7bit-jis string
 $encoded = mime_eco($str, $sbcs);          # $sbcs :
                                            #   single-byte charset
                                            #     (e.g. 'ISO-8859-1')
 $decoded = mime_deco($encoded);            # decode encoded string
                                            #   (for single charset)
 ($decoded, $charset, $language)            # return array
          = mime_deco($encoded);            #   (for single charset)
 use Encode;
 $decoded = mime_deco($encoded, \&amp;cb);      # cb is callback subroutine
                                            #   (for multiple charsets)
 # Example of callback subroutine
 sub cb {
   my ($encoded_word, $charset, $language, $decoded_word) = @_;
   encode_utf8(decode($charset, $decoded_word));
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements RFC 2047 Mime Header Encoding.</p> <h3>Options</h3>
<pre>  $encoded = mime_eco($str, $charset, $lf, $bpl, $mode, $lss);
               # $charset : 'UTF-8' / 'UTF-8?Q' / 'UTF-8*XX' /
               #            'GB2312' / 'EUC-KR' / 'Big5' /
               #            'Shift_JIS' / 'ISO-2022-JP' / ...
               #            (default: 'UTF-8')
               #              Note: &quot;B&quot; encoding is all defaults.
               #                    The others are all encoded as
               #                    single-byte string.
               # $lf      : line feed (default: &quot;\n&quot;)
               # $bpl     : bytes per line (default: 76)
               # $mode    : 0 : unstructured header (e.g. Subject)
               #            1 : structured header (e.g. To, Cc, From)
               #            2 : auto (Subject or Comments ? 0 : 1)
               #            (default: 2)
               # $lss     : length of security space (default: 25)
</pre> <h3>Examples</h3>
<p>Ex1 - normal (structured header)</p>

<pre>  use MIME::EcoEncode;
  my $str = &quot;From: Sakura &lt;sakura\@example.jp&gt; (\xe6\xa1\x9c)\n&quot;;
  print mime_eco($str);
</pre>
<p>Ex1's output:</p>

<pre>  From: Sakura &lt;sakura@example.jp&gt; (=?UTF-8?B?5qGc?=)
</pre>
<p>Ex2 - &quot;Q&quot; encoding + RFC2231's language</p>

<pre>  use MIME::EcoEncode;
  my $str = &quot;From: Sakura &lt;sakura\@example.jp&gt; (\xe6\xa1\x9c)\n&quot;;
  print mime_eco($str, 'UTF-8*ja-JP?Q');
</pre>
<p>Ex2's output:</p>

<pre>  From: Sakura &lt;sakura@example.jp&gt; (=?UTF-8*ja-JP?Q?=E6=A1=9C?=)
</pre>
<p>Ex3 - continuous spaces</p>

<pre>  use MIME::EcoEncode;
  my $str = &quot;From: Sakura  &lt;sakura\@example.jp&gt;    (\xe6\xa1\x9c)\n&quot;;
  print mime_eco($str);
</pre>
<p>Ex3's output:</p>

<pre>  From: Sakura  &lt;sakura@example.jp&gt;    (=?UTF-8?B?5qGc?=)
</pre>
<p>Ex4 - unstructured header (1)</p>

<pre>  use MIME::EcoEncode;
  my $str = &quot;Subject: Sakura (\xe6\xa1\x9c)\n&quot;;
  print mime_eco($str);
</pre>
<p>Ex4's output:</p>

<pre>  Subject: Sakura =?UTF-8?B?KOahnCk=?=
</pre>
<p>Ex5 - unstructured header (2)</p>

<pre>  use MIME::EcoEncode;
  my $str = &quot;Subject: \xe6\xa1\x9c  Sakura\n&quot;;
  print mime_eco($str);
</pre>
<p>Ex5's output:</p>

<pre>  Subject: =?UTF-8?B?5qGc?=  Sakura
</pre>
<p>Ex6 - 7bit-jis string</p>

<pre>  use Encode;
  use MIME::EcoEncode;
  my $str = &quot;Subject: \xe6\xa1\x9c  Sakura\n&quot;;
  print mime_eco(encode('7bit-jis', decode_utf8($str)), 'ISO-2022-JP');
</pre>
<p>Ex6's output:</p>

<pre>  Subject: =?ISO-2022-JP?B?GyRCOnkbKEI=?=  Sakura
</pre> <h2>SEE ALSO</h2>
<p>MIME::EcoEncode::Param, MIME::EcoEncode::Fold</p>
<p>For more information, please visit <i>http://www.nips.ac.jp/~murata/mimeeco/</i></p> <h2>AUTHOR</h2>
<p>MURATA Yasuhisa &lt;murata@nips.ac.jp&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011-2013 MURATA Yasuhisa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
