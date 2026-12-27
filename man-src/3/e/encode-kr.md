---
title: "Encode::KR(3)"
name: "encode-kr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-kr/"
description: "Encode::KR – Korean Encodings"
---

<p>Encode::KR – Korean Encodings</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/; 
    $euc_kr = encode("euc-kr", $utf8);   # loads Encode::KR implicitly
    $utf8   = decode("euc-kr", $euc_kr); # ditto</code></pre><h2>DESCRIPTION</h2>
<p>This module implements Korean charset encodings. Encodings supported are as follows.</p>

<pre>  Canonical   Alias             Description
  --------------------------------------------------------------------
  euc-kr      /\beuc.*kr$/i     EUC (Extended Unix Character)
          /\bkr.*euc$/i
  ksc5601-raw                   Korean standard code set (as is)
  cp949       /(?:x-)?uhc$/i
              /(?:x-)?windows-949$/i
              /\bks_c_5601-1987$/i
                                Code Page 949 (EUC-KR + 8,822 
                                (additional Hangul syllables)
  MacKorean                     EUC-KR + Apple Vendor Mappings
  johab       JOHAB             A supplementary encoding defined in 
                                             Annex 3 of KS X 1001:1998
  iso-2022-kr                   iso-2022-kr                  [RFC1557]
  --------------------------------------------------------------------
</pre>
<p>To find how to use this module in detail, see Encode.</p> <h2>BUGS</h2>
<p>When you see &quot;charset=ks_c_5601-1987&quot; on mails and web pages, they really mean &quot;cp949&quot; encodings. To fix that, the following aliases are set;</p>

<pre>  qr/(?:x-)?uhc$/i         =&gt; '&quot;cp949&quot;'
  qr/(?:x-)?windows-949$/i =&gt; '&quot;cp949&quot;'
  qr/ks_c_5601-1987$/i     =&gt; '&quot;cp949&quot;'
</pre>
<p>The ASCII region (0x00-0x7f) is preserved for all encodings, even though this conflicts with mappings by the Unicode Consortium.</p> <h2>SEE ALSO</h2>
<p>Encode</p>
