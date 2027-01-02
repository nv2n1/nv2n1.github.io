---
title: "Plucene::Analysis::Standard::StandardAnalyzer(3)"
name: "plucene-analysis-standard-standardanalyzer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-standard-standardanalyzer/"
description: "Plucene::Analysis::Standard::StandardAnalyzer – standard analyzer"
---

<p>Plucene::Analysis::Standard::StandardAnalyzer – standard analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>        my Plucene::Analysis::Stopfilter $sf = 
                Plucene::Analysis::Standard::StandardAnalyzer-&gt;tokenstream(@args);</code></pre><h2>DESCRIPTION</h2>
<p>The standard analyzer, built with a list of stop words.</p>
<p>This list of stop words are:</p>

<pre>        &quot;a&quot;,     &quot;and&quot;,  &quot;are&quot;,   &quot;as&quot;,    &quot;at&quot;,   &quot;be&quot;,   &quot;but&quot;,  &quot;by&quot;,
        &quot;for&quot;,   &quot;if&quot;,   &quot;in&quot;,    &quot;into&quot;,  &quot;is&quot;,   &quot;it&quot;,   &quot;no&quot;,   &quot;not&quot;,
        &quot;of&quot;,    &quot;on&quot;,   &quot;or&quot;,    &quot;s&quot;,     &quot;such&quot;, &quot;t&quot;,    &quot;that&quot;, &quot;the&quot;,
        &quot;their&quot;, &quot;then&quot;, &quot;there&quot;, &quot;these&quot;, &quot;they&quot;, &quot;this&quot;, &quot;to&quot;,   &quot;was&quot;,
        &quot;will&quot;,  &quot;with&quot;
</pre> <h2>METHODS</h2> <h3>tokenstream</h3>
<pre>        my Plucene::Analysis::Stopfilter $sf = 
                Plucene::Analysis::Standard::StandardAnalyzer-&gt;tokenstream(@args);
</pre>
