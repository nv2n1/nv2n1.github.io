---
title: "Plucene::Analysis::WhitespaceAnalyzer(3)"
name: "plucene-analysis-whitespaceanalyzer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-whitespaceanalyzer/"
description: "Plucene::Analysis::WhitespaceAnalyzer – white space analyzer"
---

<p>Plucene::Analysis::WhitespaceAnalyzer – white space analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Analysis::Analyzer
        my Plucene::Analysis::WhitespaceTokenizer $wt 
                = Plucene::Analysis::WhitespaceAnalyzer-&gt;new(@args);</code></pre><h2>DESCRIPTION</h2>
<p>This is an Analyzer that uses WhitespaceTokenizer.</p> <h2>METHODS</h2> <h3>tokenstream</h3>
<pre>        my Plucene::Analysis::WhitespaceTokenizer $wt 
                = Plucene::Analysis::WhitespaceAnalyzer-&gt;new(@args);
</pre>
<p>Creates a TokenStream which tokenizes all the text in the provided Reader.</p>
