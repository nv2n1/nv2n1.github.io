---
title: "Encode::TW(3)"
name: "encode-tw"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-tw/"
description: "Encode::TW – Taiwan-based Chinese Encodings"
---

<p>Encode::TW – Taiwan-based Chinese Encodings</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/; 
    $big5 = encode("big5", $utf8); # loads Encode::TW implicitly
    $utf8 = decode("big5", $big5); # ditto</code></pre><h2>DESCRIPTION</h2>
<p>This module implements tradition Chinese charset encodings as used in Taiwan and Hong Kong. Encodings supported are as follows.</p>

<pre>  Canonical   Alias             Description
  --------------------------------------------------------------------
  big5-eten   /\bbig-?5$/i      Big5 encoding (with ETen extensions)
          /\bbig5-?et(en)?$/i
          /\btca-?big5$/i
  big5-hkscs  /\bbig5-?hk(scs)?$/i
              /\bhk(scs)?-?big5$/i
                                Big5 + Cantonese characters in Hong Kong
  MacChineseTrad                Big5 + Apple Vendor Mappings
  cp950                         Code Page 950 
                                = Big5 + Microsoft vendor mappings
  --------------------------------------------------------------------
</pre>
<p>To find out how to use this module in detail, see Encode.</p> <h2>NOTES</h2>
<p>Due to size concerns, &quot;EUC-TW&quot; (Extended Unix Character), &quot;CCCII&quot; (Chinese Character Code for Information Interchange), &quot;BIG5PLUS&quot; (CMEX's Big5+) and &quot;BIG5EXT&quot; (CMEX's Big5e) are distributed separately on CPAN, under the name Encode::HanExtra. That module also contains extra China-based encodings.</p> <h2>BUGS</h2>
<p>Since the original &quot;big5&quot; encoding (1984) is not supported anywhere (glibc and DOS-based systems uses &quot;big5&quot; to mean &quot;big5-eten&quot;; Microsoft uses &quot;big5&quot; to mean &quot;cp950&quot;), a conscious decision was made to alias &quot;big5&quot; to &quot;big5-eten&quot;, which is the de facto superset of the original big5.</p>
<p>The &quot;CNS11643&quot; encoding files are not complete. For common &quot;CNS11643&quot; manipulation, please use &quot;EUC-TW&quot; in Encode::HanExtra, which contains planes 1-7.</p>
<p>The ASCII region (0x00-0x7f) is preserved for all encodings, even though this conflicts with mappings by the Unicode Consortium.</p> <h2>SEE ALSO</h2>
<p>Encode</p>
