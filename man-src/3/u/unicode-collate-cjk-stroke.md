---
title: "Unicode::Collate::CJK::Stroke(3)"
name: "unicode-collate-cjk-stroke"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate-cjk-stroke/"
description: "Unicode::Collate::CJK::Stroke – weighting CJK Unified Ideographs for Unicode::Collate"
---

<p>Unicode::Collate::CJK::Stroke – weighting CJK Unified Ideographs for Unicode::Collate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::Collate;
    use Unicode::Collate::CJK::Stroke;
    my $collator = Unicode::Collate-&gt;new(
        overrideCJK =&gt; \&amp;Unicode::Collate::CJK::Stroke::weightStroke
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Unicode::Collate::CJK::Stroke&quot; provides weightStroke(), that is adequate for &quot;overrideCJK&quot; of &quot;Unicode::Collate&quot; and makes tailoring of CJK Unified Ideographs in the order of CLDR's stroke ordering.</p> <h2>CAVEAT</h2>
<p>The stroke ordering includes some characters that are not CJK Unified Ideographs and can't utilize weightStroke() for collation. For them, use &quot;entry&quot; instead.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>CLDR - Unicode Common Locale Data Repository</dt> 
<dd>&lt;http://cldr.unicode.org/&gt;</dd> 
<dt>Unicode Locale Data Markup Language (LDML) - UTS #35</dt> 
<dd>&lt;http://www.unicode.org/reports/tr35/&gt;</dd> 
<dt>Unicode::Collate</dt> 
 
<dt>Unicode::Collate::Locale</dt> 

</dl>
