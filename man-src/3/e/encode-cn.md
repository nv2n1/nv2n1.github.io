---
title: "Encode::CN(3)"
name: "encode-cn"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-cn/"
description: "Encode::CN – China-based Chinese Encodings"
---

<p>Encode::CN – China-based Chinese Encodings</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode qw/encode decode/; 
    $euc_cn = encode("euc-cn", $utf8);   # loads Encode::CN implicitly
    $utf8   = decode("euc-cn", $euc_cn); # ditto</code></pre><h2>DESCRIPTION</h2>
<p>This module implements China-based Chinese charset encodings. Encodings supported are as follows.</p>

<pre>  Canonical   Alias             Description
  --------------------------------------------------------------------
  euc-cn      /\beuc.*cn$/i     EUC (Extended Unix Character)
          /\bcn.*euc$/i
              /\bGB[-_ ]?2312(?:\D.*$|$)/i (see below)
  gb2312-raw                    The raw (low-bit) GB2312 character map
  gb12345-raw                   Traditional chinese counterpart to 
                GB2312 (raw)
  iso-ir-165                    GB2312 + GB6345 + GB8565 + additions
  MacChineseSimp                GB2312 + Apple Additions
  cp936                         Code Page 936, also known as GBK 
                (Extended GuoBiao)
  hz                            7-bit escaped GB2312 encoding
  --------------------------------------------------------------------
</pre>
<p>To find how to use this module in detail, see Encode.</p> <h2>NOTES</h2>
<p>Due to size concerns, &quot;GB 18030&quot; (an extension to &quot;GBK&quot;) is distributed separately on CPAN, under the name Encode::HanExtra. That module also contains extra Taiwan-based encodings.</p> <h2>BUGS</h2>
<p>When you see &quot;charset=gb2312&quot; on mails and web pages, they really mean &quot;euc-cn&quot; encodings. To fix that, &quot;gb2312&quot; is aliased to &quot;euc-cn&quot;. Use &quot;gb2312-raw&quot; when you really mean it.</p>
<p>The ASCII region (0x00-0x7f) is preserved for all encodings, even though this conflicts with mappings by the Unicode Consortium.</p> <h2>SEE ALSO</h2>
<p>Encode</p>
