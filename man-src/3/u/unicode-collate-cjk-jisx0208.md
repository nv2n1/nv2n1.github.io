---
title: "Unicode::Collate::CJK::JISX0208(3)"
name: "unicode-collate-cjk-jisx0208"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate-cjk-jisx0208/"
description: "Unicode::Collate::CJK::JISX0208 – weighting JIS KANJI for Unicode::Collate"
---

<p>Unicode::Collate::CJK::JISX0208 – weighting JIS KANJI for Unicode::Collate</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::Collate;
    use Unicode::Collate::CJK::JISX0208;
    my $collator = Unicode::Collate-&gt;new(
        overrideCJK =&gt; \&amp;Unicode::Collate::CJK::JISX0208::weightJISX0208
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Unicode::Collate::CJK::JISX0208&quot; provides weightJISX0208(), that is adequate for &quot;overrideCJK&quot; of &quot;Unicode::Collate&quot; and makes tailoring of 6355 kanji (CJK Unified Ideographs) in the JIS X 0208 order.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Unicode::Collate</dt> 
 
<dt>Unicode::Collate::Locale</dt> 

</dl>
