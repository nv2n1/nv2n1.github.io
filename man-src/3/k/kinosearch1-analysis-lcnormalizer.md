---
title: "KinoSearch1::Analysis::LCNormalizer(3)"
name: "kinosearch1-analysis-lcnormalizer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-lcnormalizer/"
description: "KinoSearch1::Analysis::LCNormalizer – convert input to lower case"
---

<p>KinoSearch1::Analysis::LCNormalizer – convert input to lower case</p> <h2>SYNOPSIS</h2>
<pre><code>    my $lc_normalizer = KinoSearch1::Analysis::LCNormalizer-&gt;new;
    my $polyanalyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        analyzers =&gt; [ $lc_normalizer, $tokenizer, $stemmer ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This class basically says lc($foo) in a longwinded way which KinoSearch1's Analysis apparatus can understand.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Construct a new LCNormalizer. Takes one labeled parameter, &quot;language&quot;, though it's a no-op for now.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
