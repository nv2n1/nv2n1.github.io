---
title: "KinoSearch1::Analysis::PolyAnalyzer(3)"
name: "kinosearch1-analysis-polyanalyzer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-polyanalyzer/"
description: "KinoSearch1::Analysis::PolyAnalyzer – multiple analyzers in series"
---

<p>KinoSearch1::Analysis::PolyAnalyzer – multiple analyzers in series</p> <h2>SYNOPSIS</h2>
<pre><code>    my $analyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        language  =&gt; 'es',
    );
    
    # or...
    my $analyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        analyzers =&gt; [
            $lc_normalizer,
            $custom_tokenizer,
            $snowball_stemmer,
        ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>A PolyAnalyzer is a series of Analyzers -- objects which inherit from KinoSearch1::Analysis::Analyzer -- each of which will be called upon to &quot;analyze&quot; text in turn. You can either provide the Analyzers yourself, or you can specify a supported language, in which case a PolyAnalyzer consisting of an LCNormalizer, a Tokenizer, and a Stemmer will be generated for you.</p>
<p>Supported languages:</p>

<pre>    en =&gt; English,
    da =&gt; Danish,
    de =&gt; German,
    es =&gt; Spanish,
    fi =&gt; Finnish,
    fr =&gt; French,
    it =&gt; Italian,
    nl =&gt; Dutch,
    no =&gt; Norwegian,
    pt =&gt; Portuguese,
    ru =&gt; Russian,
    sv =&gt; Swedish,
</pre> <h2>CONSTRUCTOR</h2> <h3><b>new()</b></h3>
<pre>    my $analyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        language   =&gt; 'en',
    );
</pre>
<p>Construct a PolyAnalyzer object. If the parameter &quot;analyzers&quot; is specified, it will override &quot;language&quot; and no attempt will be made to generate a default set of Analyzers.</p>
<ul> <li><b>language</b> - Must be an ISO code from the list of supported languages.</li> <li><b>analyzers</b> - Must be an arrayref. Each element in the array must inherit from KinoSearch1::Analysis::Analyzer. The order of the analyzers matters. Don't put a Stemmer before a Tokenizer (can't stem whole documents or paragraphs -- just individual words), or a Stopalizer after a Stemmer (stemmed words, e.g. &quot;themselv&quot;, will not appear in a stoplist). In general, the sequence should be: normalize, tokenize, stopalize, stem.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
