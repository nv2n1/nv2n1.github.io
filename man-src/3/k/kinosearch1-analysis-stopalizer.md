---
title: "KinoSearch1::Analysis::Stopalizer(3)"
name: "kinosearch1-analysis-stopalizer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-stopalizer/"
description: "KinoSearch1::Analysis::Stopalizer – suppress a \"stoplist\" of common words"
---

<p>KinoSearch1::Analysis::Stopalizer – suppress a &quot;stoplist&quot; of common words</p> <h2>SYNOPSIS</h2>
<pre><code>    my $stopalizer = KinoSearch1::Analysis::Stopalizer-&gt;new(
        language =&gt; 'fr',
    );
    my $polyanalyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        analyzers =&gt; [ $lc_normalizer, $tokenizer, $stopalizer, $stemmer ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;stoplist&quot; is collection of &quot;stopwords&quot;: words which are common enough to be of little value when determining search results. For example, so many documents in English contain &quot;the&quot;, &quot;if&quot;, and &quot;maybe&quot; that it may improve both performance and relevance to block them.</p>

<pre>    # before
    @token_texts = ('i', 'am', 'the', 'walrus');
    
    # after
    @token_texts = ('',  '',   '',    'walrus');
</pre> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>    my $stopalizer = KinoSearch1::Analysis::Stopalizer-&gt;new(
        language =&gt; 'de',
    );
    
    # or...
    my $stopalizer = KinoSearch1::Analysis::Stopalizer-&gt;new(
        stoplist =&gt; \%stoplist,
    );
</pre>
<p><b>new()</b> takes two possible parameters, &quot;language&quot; and &quot;stoplist&quot;. If &quot;stoplist&quot; is supplied, it will be used, overriding the behavior indicated by the value of &quot;language&quot;.</p>
<ul> <li><b>stoplist</b> - must be a hashref, with stopwords as the keys of the hash and values set to 1.</li> <li><b>language</b> - must be the ISO code for a language. Loads a default stoplist supplied by Lingua::StopWords.</li>
</ul> <h2>SEE ALSO</h2>
<p>Lingua::StopWords</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
