---
title: "Plucene::Analysis::StopAnalyzer(3)"
name: "plucene-analysis-stopanalyzer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-stopanalyzer/"
description: "Plucene::Analysis::StopAnalyzer – the stop-word analyzer"
---

<p>Plucene::Analysis::StopAnalyzer – the stop-word analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>        my Plucene::Analysis::StopFilter $sf 
                = Plucene::Analysis::StopAnalyzer-&gt;new(@args);</code></pre><h2>DESCRIPTION</h2>
<p>Filters LetterTokenizer with LowerCaseFilter and StopFilter.</p> <h2>METHODS</h2> <h3>tokenstream</h3>
<pre>        my Plucene::Analysis::StopFilter $sf 
                = Plucene::Analysis::StopAnalyzer-&gt;new(@args);
</pre>
<p>Filters LowerCaseTokenizer with StopFilter.</p>
