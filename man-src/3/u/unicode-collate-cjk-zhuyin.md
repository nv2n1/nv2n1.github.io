---
title: "Unicode::Collate::CJK::Zhuyin(3)"
name: "unicode-collate-cjk-zhuyin"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate-cjk-zhuyin/"
description: "Unicode::Collate::CJK::Zhuyin – weighting CJK Unified Ideographs for Unicode::Collate"
---

<p>Unicode::Collate::CJK::Zhuyin – weighting CJK Unified Ideographs for Unicode::Collate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::Collate;
    use Unicode::Collate::CJK::Zhuyin;
    my $collator = Unicode::Collate-&gt;new(
        overrideCJK =&gt; \&amp;Unicode::Collate::CJK::Zhuyin::weightZhuyin
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Unicode::Collate::CJK::Zhuyin&quot; provides weightZhuyin(), that is adequate for &quot;overrideCJK&quot; of &quot;Unicode::Collate&quot; and makes tailoring of CJK Unified Ideographs in the order of CLDR's zhuyin (bopomofo) ordering.</p> <h2>CAVEAT</h2>
<p>The zhuyin ordering includes some characters that are not CJK Unified Ideographs and can't utilize weightZhuyin() for collation. For them, use &quot;entry&quot; instead.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CLDR - Unicode Common Locale Data Repository</dt> 
<dd>&lt;http://cldr.unicode.org/&gt;</dd> 
<dt>Unicode Locale Data Markup Language (LDML) - UTS #35</dt> 
<dd>&lt;http://www.unicode.org/reports/tr35/&gt;</dd> 
<dt>Unicode::Collate</dt> 
 
<dt>Unicode::Collate::Locale</dt> 

</dl>
