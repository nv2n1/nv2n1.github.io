---
title: "MIME::EcoEncode::Fold(3)"
name: "mime-ecoencode-fold"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-ecoencode-fold/"
description: "MIME::EcoEncode::Fold – folding multi-byte string"
---

<p>MIME::EcoEncode::Fold – folding multi-byte string</p> <h2>SYNOPSIS</h2>
<pre><code> use MIME::EcoEncode::Fold;
 $folded = mime_eco_fold($str, 'UTF-8');        # fold utf8 string
 $folded = mime_eco_fold($str, 'GB2312');       # fold euc-cn string
 $folded = mime_eco_fold($str, 'EUC-KR');       # fold euc-kr string
 $folded = mime_eco_fold($str, 'Big5');         # fold big5 string
 $folded = mime_eco_fold($str, 'Shift_JIS');    # fold cp932 string
 $folded = mime_eco_fold($str, 'ISO-2022-JP');  # fold 7bit-jis string
 $folded = mime_eco_fold($str, $sbcs);          # $sbcs :
                                                #   single-byte charset
                                                #   (e.g. 'ISO-8859-1')</code></pre><h2>DESCRIPTION</h2>
<p>This is a module for folding multi-byte string.</p>
<p>When the line of the e-mail text is long, SMTP server may insert line feed code and the multi-byte string might break. This module was written in order to prevent it.</p> <h3>Options</h3>
<pre>  $folded = mime_eco_fold($str, $charset, $lf, $bpl);
               # $charset : 'UTF-8' / 'GB2312' / 'EUC-KR' / 'Big5' /
               #            'Shift_JIS' / 'ISO-2022-JP' / ...
               #            (default: 'UTF-8')
               #              Note: The others are all folded as
               #                    single-byte string.
               # $lf      : line feed (default: &quot;\n &quot;)
               # $bpl     : bytes per line (default: 990)
               #              Note: 990 is postfix's default.
</pre> <h3>Examples</h3>
<p>Ex1</p>

<pre>  use MIME::EcoEncode::Fold;
  my $str =&lt;&lt;&quot;END&quot;;
  This document specifies an Internet standards track protocol for the
  Internet community, and requests discussion and suggestions for
  improvements.
  END
  print mime_eco_fold($str, 'UTF-8', undef, 50);
</pre>
<p>Ex1's output:</p>

<pre>  This document specifies an Internet standards trac
   k protocol for the
  Internet community, and requests discussion and su
   ggestions for
  improvements.
</pre> <h2>SEE ALSO</h2>
<p>MIME::EcoEncode</p> <h2>AUTHOR</h2>
<p>MURATA Yasuhisa &lt;murata@nips.ac.jp&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2013 MURATA Yasuhisa</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
