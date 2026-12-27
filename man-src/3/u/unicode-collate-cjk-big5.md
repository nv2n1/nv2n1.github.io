---
title: "Unicode::Collate::CJK::Big5(3)"
name: "unicode-collate-cjk-big5"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate-cjk-big5/"
description: "Unicode::Collate::CJK::Big5 – weighting CJK Unified Ideographs for Unicode::Collate"
---

<p>Unicode::Collate::CJK::Big5 – weighting CJK Unified Ideographs for Unicode::Collate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::Collate;
    use Unicode::Collate::CJK::Big5;
    my $collator = Unicode::Collate-&gt;new(
        overrideCJK =&gt; \&amp;Unicode::Collate::CJK::Big5::weightBig5
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Unicode::Collate::CJK::Big5&quot; provides weightBig5(), that is adequate for &quot;overrideCJK&quot; of &quot;Unicode::Collate&quot; and makes tailoring of CJK Unified Ideographs in the order of CLDR's big5han ordering.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CLDR - Unicode Common Locale Data Repository</dt> 
<dd>&lt;http://cldr.unicode.org/&gt;</dd> 
<dt>Unicode Locale Data Markup Language (LDML) - UTS #35</dt> 
<dd>&lt;http://www.unicode.org/reports/tr35/&gt;</dd> 
<dt>Unicode::Collate</dt> 
 
<dt>Unicode::Collate::Locale</dt> 

</dl>
