---
title: "Plucene::Analysis::SimpleAnalyzer(3)"
name: "plucene-analysis-simpleanalyzer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-simpleanalyzer/"
description: "Plucene::Analysis::SimpleAnalyzer – The simple analyzer"
---

<p>Plucene::Analysis::SimpleAnalyzer – The simple analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Analysis::Analyzer
        my Plucene::Analysis::LowerCaseTokenizer $an 
                = Plucene::Analysis::SimpleAnalyzer-&gt;new(@args);</code></pre><h2>DESCRIPTION</h2>
<p>This is an Analyzer that filters LetterTokenizer with LowerCaseFilter.</p> <h2>METHODS</h2> <h3>tokenstream</h3>
<pre>        my Plucene::Analysis::LowerCaseTokenizer $an 
                = Plucene::Analysis::SimpleAnalyzer-&gt;new(@args);
</pre>
<p>This creates a TokenStream which tokenizes all the text in the provided Reader.</p>
