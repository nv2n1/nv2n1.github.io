---
title: "KinoSearch1::Analysis::Stemmer(3)"
name: "kinosearch1-analysis-stemmer"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-analysis-stemmer/"
description: "KinoSearch1::Analysis::Stemmer – reduce related words to a shared root"
---

<p>KinoSearch1::Analysis::Stemmer – reduce related words to a shared root</p> <h2>SYNOPSIS</h2>
<pre><code>    my $stemmer = KinoSearch1::Analysis::Stemmer-&gt;new( language =&gt; 'es' );
    
    my $polyanalyzer = KinoSearch1::Analysis::PolyAnalyzer-&gt;new(
        analyzers =&gt; [ $lc_normalizer, $tokenizer, $stemmer ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>Stemming reduces words to a root form. For instance, &quot;horse&quot;, &quot;horses&quot;, and &quot;horsing&quot; all become &quot;hors&quot; -- so that a search for 'horse' will also match documents containing 'horses' and 'horsing'.</p>
<p>This class is a wrapper around Lingua::Stem::Snowball, so it supports the same languages.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new stemmer. Takes a single named parameter, &quot;language&quot;, which must be an ISO two-letter code that Lingua::Stem::Snowball understands.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
