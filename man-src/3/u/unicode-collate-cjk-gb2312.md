---
title: "Unicode::Collate::CJK::GB2312(3)"
name: "unicode-collate-cjk-gb2312"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate-cjk-gb2312/"
description: "Unicode::Collate::CJK::GB2312 – weighting CJK Unified Ideographs for Unicode::Collate"
---

<p>Unicode::Collate::CJK::GB2312 – weighting CJK Unified Ideographs for Unicode::Collate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::Collate;
    use Unicode::Collate::CJK::GB2312;
    my $collator = Unicode::Collate-&gt;new(
        overrideCJK =&gt; \&amp;Unicode::Collate::CJK::GB2312::weightGB2312
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Unicode::Collate::CJK::GB2312&quot; provides weightGB2312(), that is adequate for &quot;overrideCJK&quot; of &quot;Unicode::Collate&quot; and makes tailoring of CJK Unified Ideographs in the order of CLDR's gb2312han ordering.</p> <h2>CAVEAT</h2>
<p>The gb2312han ordering includes 5 code points in private use area (E2D8..E2DC), that can't utilize weightGB2312() for collation. For them, use &quot;entry&quot; instead.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CLDR - Unicode Common Locale Data Repository</dt> 
<dd>&lt;http://cldr.unicode.org/&gt;</dd> 
<dt>Unicode Locale Data Markup Language (LDML) - UTS #35</dt> 
<dd>&lt;http://www.unicode.org/reports/tr35/&gt;</dd> 
<dt>Unicode::Collate</dt> 
 
<dt>Unicode::Collate::Locale</dt> 

</dl>
